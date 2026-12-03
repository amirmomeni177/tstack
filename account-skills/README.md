# Account skills for the Claude apps

`/tstack:*` commands run only in Claude Code. `tstack-journal` brings the same journaling to the Claude phone, desktop and web apps as an account skill. It works from a setup screenshot and a short note, and needs no broker connection.

## Build

```
python account-skills/build.py
```

This writes `dist/tstack-journal.zip`, with the playbook and `scripts/whatif.py` copied in from the plugin.

## Install

1. On claude.ai in a browser: Settings → Capabilities, turn on code execution, then Skills → Upload skill, and pick `tstack-journal.zip`.
2. Connect Notion under Settings → Connectors. OpenMarket and a read-only market-data connector are optional.
3. In any Claude app, send a trade screenshot and a short note, for example "journal this: long NQ, stop under the sweep, took 2R".

The first time, the skill looks for the journal databases and offers to create them. The structure is in [journal-schema.md](tstack-journal/references/journal-schema.md).

## Limits

- Prices read from a screenshot are labeled `screenshot`. R is exact only when the original stop and the exit are known.
- An exact what-if needs bars of the traded instrument. From a screenshot alone it gives an estimate and says so.
- Uploading the screenshot into Notion depends on the Notion connector. When it cannot, the trader drops the image on the record in the Notion app.
