"""Save the original PNG from an OpenMarket chart_screenshot MCP response."""

from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_HEADER = b"\x00\x00\x00\rIHDR"
MAX_ENCODED_BYTES = 16 * 1024 * 1024
MAX_RESPONSE_BYTES = MAX_ENCODED_BYTES + 64 * 1024


def screenshot_png(response: object) -> bytes:
    if not isinstance(response, dict) or response.get("error") is not None:
        raise ValueError("Expected a successful MCP tool result")

    result = response.get("result", response)
    if not isinstance(result, dict) or result.get("isError") is True:
        raise ValueError("The MCP screenshot call failed")

    content = result.get("content")
    if not isinstance(content, list):
        raise ValueError("The MCP result has no image content")

    images = [block for block in content if isinstance(block, dict) and block.get("type") == "image"]
    if len(images) != 1 or images[0].get("mimeType") != "image/png":
        raise ValueError("Expected one native PNG in the MCP result")

    encoded = images[0].get("data")
    if not isinstance(encoded, str) or len(encoded) > MAX_ENCODED_BYTES:
        raise ValueError("The PNG data is missing or oversized")

    try:
        png = base64.b64decode(encoded, validate=True)
    except ValueError as error:
        raise ValueError("The MCP PNG data is not valid base64") from error

    if len(png) < 33 or not png.startswith(PNG_SIGNATURE + PNG_HEADER):
        raise ValueError("The decoded data is not a PNG image")
    return png


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("response", help="MCP tool result JSON file, or - for stdin")
    parser.add_argument("--output", type=Path, required=True, help="New PNG file to create")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png":
        parser.error("--output must be a .png file")

    try:
        if args.response == "-":
            raw = sys.stdin.buffer.read(MAX_RESPONSE_BYTES + 1)
        else:
            with Path(args.response).open("rb") as source:
                raw = source.read(MAX_RESPONSE_BYTES + 1)
        if len(raw) > MAX_RESPONSE_BYTES:
            raise ValueError("The screenshot tool response is oversized")
        png = screenshot_png(json.loads(raw))
        output = args.output.open("xb")
        try:
            with output:
                output.write(png)
        except OSError:
            args.output.unlink(missing_ok=True)
            raise
    except (OSError, ValueError) as error:
        parser.exit(1, f"Screenshot export failed: {error}\n")

    print(f"Saved {len(png)} bytes to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
