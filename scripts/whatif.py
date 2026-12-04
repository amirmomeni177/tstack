"""Replay a closed trade on its candles under alternative stops, targets and rules.

    python scripts/whatif.py input.json [--output result.json]

The input holds the trade, its bars and optional scenarios:

    {
      "trade": {"side": "long", "entry_time": "2026-12-01T14:31:00Z",
                "entry_price": "21000", "stop": "20980",
                "exit_time": "2026-12-01T15:02:00Z", "exit_price": "21025"},
      "bar_minutes": 1,
      "bars": [{"t": "2026-12-01T14:31:00Z", "o": "21000", "h": "21004",
                "l": "20996", "c": "21002"}, ...],
      "scenarios": [{"name": "2R target", "target_r": "2"}, ...]
    }

Prices are decimal text or numbers. Bar times are bar open times in UTC.
Set bar_minutes to the known interval to detect missing bars even in uniformly
spaced samples. Without it, the smallest spacing is used (one minute for a single bar).
Without "scenarios" a default set runs. Every result is in R of the trade's
original risk, |entry_price - stop|, so scenarios compare in one unit.

A bar does not say whether its high or low came first. When one bar reaches
both the stop and the target, the stop is taken and the result is flagged
"ambiguous". Hits inside the entry bar are flagged too, because part of that
bar printed before the entry.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation

SIDES = {"long": 1, "short": -1}


class InputError(ValueError):
    """The input cannot describe a replayable trade."""


@dataclass(frozen=True)
class Bar:
    t: datetime
    o: Decimal
    h: Decimal
    l: Decimal
    c: Decimal


@dataclass(frozen=True)
class Trade:
    direction: int
    entry_time: datetime
    entry: Decimal
    stop: Decimal
    exit_time: datetime | None
    exit_price: Decimal | None

    @property
    def risk(self) -> Decimal:
        return abs(self.entry - self.stop)

    def price_at_r(self, r: Decimal) -> Decimal:
        return self.entry + self.direction * r * self.risk

    def r_of(self, price: Decimal) -> Decimal:
        return self.direction * (price - self.entry) / self.risk


@dataclass(frozen=True)
class Scenario:
    name: str
    stop: Decimal
    target: Decimal | None
    breakeven_at: Decimal | None
    max_hold: timedelta | None


def number(value, field: str) -> Decimal:
    try:
        result = Decimal(str(value))
    except InvalidOperation:
        raise InputError(f"{field} is not a number: {value!r}") from None
    if not result.is_finite():
        raise InputError(f"{field} is not finite: {value!r}")
    return result


def moment(value, field: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        raise InputError(f"{field} is not an ISO time: {value!r}") from None
    if parsed.tzinfo is None:
        raise InputError(f"{field} needs a timezone, such as Z: {value!r}")
    return parsed.astimezone(timezone.utc)


def stamp(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")


def text(value: Decimal) -> str:
    out = format(value.normalize(), "f")
    return "0" if out == "-0" else out


def parse_trade(raw: dict) -> Trade:
    side = raw.get("side")
    if side not in SIDES:
        raise InputError(f"trade.side must be long or short, got {side!r}")
    trade = Trade(
        direction=SIDES[side],
        entry_time=moment(raw.get("entry_time"), "trade.entry_time"),
        entry=number(raw.get("entry_price"), "trade.entry_price"),
        stop=number(raw.get("stop"), "trade.stop"),
        exit_time=moment(raw["exit_time"], "trade.exit_time") if raw.get("exit_time") else None,
        exit_price=number(raw["exit_price"], "trade.exit_price") if raw.get("exit_price") is not None else None,
    )
    if trade.risk == 0 or trade.r_of(trade.stop) >= 0:
        raise InputError("trade.stop must sit on the losing side of trade.entry_price")
    return trade


def parse_bars(raw: list) -> list[Bar]:
    bars = []
    for i, item in enumerate(raw):
        bar = Bar(moment(item.get("t"), f"bars[{i}].t"),
                  *(number(item.get(k), f"bars[{i}].{k}") for k in "ohlc"))
        if not (bar.l <= min(bar.o, bar.c) and bar.h >= max(bar.o, bar.c)):
            raise InputError(f"bars[{i}] has a high or low that does not contain its open and close")
        bars.append(bar)
    bars.sort(key=lambda b: b.t)
    for a, b in zip(bars, bars[1:]):
        if a.t == b.t:
            raise InputError(f"two bars share the time {stamp(a.t)}")
    return bars


def parse_scenario(raw: dict, trade: Trade) -> Scenario:
    name = raw.get("name") or "unnamed"
    if "stop" in raw and "stop_r" in raw:
        raise InputError(f"scenario {name!r} gives both stop and stop_r")
    if "target" in raw and "target_r" in raw:
        raise InputError(f"scenario {name!r} gives both target and target_r")
    if "stop" in raw:
        stop = number(raw["stop"], f"{name}.stop")
    elif "stop_r" in raw:
        stop = trade.price_at_r(-number(raw["stop_r"], f"{name}.stop_r"))
    else:
        stop = trade.stop
    if trade.r_of(stop) >= 0:
        raise InputError(f"scenario {name!r} puts its stop at or beyond the entry")
    target = None
    if "target" in raw:
        target = number(raw["target"], f"{name}.target")
    elif "target_r" in raw:
        target = trade.price_at_r(number(raw["target_r"], f"{name}.target_r"))
    if target is not None and trade.r_of(target) <= 0:
        raise InputError(f"scenario {name!r} puts its target at or behind the entry")
    breakeven = number(raw["breakeven_at_r"], f"{name}.breakeven_at_r") if "breakeven_at_r" in raw else None
    if breakeven is not None and breakeven <= 0:
        raise InputError(f"scenario {name!r} needs a positive breakeven_at_r")
    hold = None
    if "max_hold_minutes" in raw:
        minutes = number(raw["max_hold_minutes"], f"{name}.max_hold_minutes")
        if minutes <= 0:
            raise InputError(f"scenario {name!r} needs a positive max_hold_minutes")
        hold = timedelta(minutes=float(minutes))
    return Scenario(name, stop, target, breakeven, hold)


def default_scenarios(trade: Trade) -> list[dict]:
    return [
        {"name": "original stop, no target"},
        {"name": "stop 0.5x risk", "stop_r": "0.5"},
        {"name": "stop 1.5x risk", "stop_r": "1.5"},
        {"name": "target 1R", "target_r": "1"},
        {"name": "target 2R", "target_r": "2"},
        {"name": "target 3R", "target_r": "3"},
        {"name": "breakeven at 1R, target 3R", "breakeven_at_r": "1", "target_r": "3"},
    ]


def replay(trade: Trade, scenario: Scenario, live: list[Bar]) -> dict:
    """Walk the bars from the entry bar forward and report the first exit."""
    d = trade.direction
    stop = scenario.stop
    flags: list[str] = []
    best = worst = trade.entry
    armed_breakeven = False
    exit_reason = exit_price = exit_time = None

    for bar in live:
        if scenario.max_hold is not None and bar.t >= trade.entry_time + scenario.max_hold:
            exit_reason, exit_price, exit_time = "time", bar.o, bar.t
            break
        in_entry_bar = bar.t <= trade.entry_time
        favorable, adverse = (bar.h, bar.l) if d == 1 else (bar.l, bar.h)
        stop_hit = d * (adverse - stop) <= 0
        target_hit = scenario.target is not None and d * (favorable - scenario.target) >= 0

        if stop_hit or target_hit:
            if stop_hit and target_hit:
                flags.append("ambiguous: stop and target in one bar, stop taken")
            if in_entry_bar:
                flags.append("hit inside the entry bar, order of prints unknown")
            if stop_hit:
                gapped = d * (bar.o - stop) < 0 and not in_entry_bar
                exit_reason = "breakeven" if armed_breakeven and stop == trade.entry else "stop"
                exit_price = bar.o if gapped else stop
                if gapped:
                    flags.append("gapped through the stop, filled at the bar open")
            else:
                exit_reason, exit_price = "target", scenario.target
            exit_time = bar.t
            if d * (exit_price - worst) < 0:
                worst = exit_price
            if d * (exit_price - best) > 0:
                best = exit_price
            break

        if d * (favorable - best) > 0:
            best = favorable
        if d * (adverse - worst) < 0:
            worst = adverse
        if (scenario.breakeven_at is not None and not armed_breakeven
                and trade.r_of(best) >= scenario.breakeven_at):
            armed_breakeven = True
            if d * (trade.entry - stop) > 0:
                stop = trade.entry

    if exit_reason is None:
        exit_reason, exit_price, exit_time = "open", live[-1].c, live[-1].t
        flags.append("data ended before an exit, valued at the last close")

    return {
        "name": scenario.name,
        "stop": text(scenario.stop),
        "target": text(scenario.target) if scenario.target is not None else None,
        "breakeven_at_r": text(scenario.breakeven_at) if scenario.breakeven_at is not None else None,
        "exit_reason": exit_reason,
        "exit_time": stamp(exit_time),
        "exit_price": text(exit_price),
        "r": text(round(trade.r_of(exit_price), 2)),
        "mfe_r": text(round(trade.r_of(best), 2)),
        "mae_r": text(round(trade.r_of(worst), 2)),
        "flags": flags,
    }


def run(payload: dict) -> dict:
    if not isinstance(payload, dict) or "trade" not in payload or "bars" not in payload:
        raise InputError("input needs trade and bars")
    trade = parse_trade(payload["trade"])
    bars = parse_bars(payload["bars"])
    if "bar_minutes" in payload:
        minutes = number(payload["bar_minutes"], "bar_minutes")
        try:
            span = timedelta(minutes=float(minutes))
        except OverflowError:
            raise InputError("bar_minutes is too large") from None
        if span <= timedelta(0):
            raise InputError("bar_minutes must be positive")
    else:
        span = min((b.t - a.t for a, b in zip(bars, bars[1:])), default=timedelta(minutes=1))
    live = [bar for bar in bars if bar.t + span > trade.entry_time]
    if not live or live[0].t > trade.entry_time:
        raise InputError("no bars cover the entry time")
    for earlier, later in zip(live, live[1:]):
        if later.t - earlier.t != span:
            raise InputError(f"bar interval is inconsistent after {stamp(earlier.t)}")
    raw_scenarios = payload.get("scenarios") or default_scenarios(trade)
    results = [replay(trade, parse_scenario(raw, trade), live) for raw in raw_scenarios]
    actual = None
    if trade.exit_price is not None:
        actual = {"exit_time": stamp(trade.exit_time) if trade.exit_time else None,
                  "exit_price": text(trade.exit_price),
                  "r": text(round(trade.r_of(trade.exit_price), 2))}
    return {
        "risk": text(trade.risk),
        "actual": actual,
        "bars": {"count": len(bars), "first": stamp(bars[0].t), "last": stamp(bars[-1].t)} if bars else None,
        "scenarios": results,
        "note": "Gross R before fees and slippage. Bars cannot show intrabar order; see flags.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", help="JSON file with trade, bars and optional scenarios, or - for stdin")
    parser.add_argument("--output", help="write the JSON result here instead of stdout")
    args = parser.parse_args(argv)
    try:
        source = sys.stdin if args.input == "-" else open(args.input, encoding="utf-8")
        with source:
            result = run(json.load(source))
    except (InputError, json.JSONDecodeError, OSError) as error:
        print(f"whatif: {error}", file=sys.stderr)
        return 2
    out = json.dumps(result, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(out + "\n")
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
