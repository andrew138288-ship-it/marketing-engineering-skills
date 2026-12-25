# Marketing Engineering Skills

[中文](README.md) · [Skill instructions](skills/marketing-engineering/SKILL.md) · [Workflow catalog](skills/marketing-engineering/references/workflows.md) · [Adapter contract](skills/marketing-engineering/references/adapters.md)

**v0.6.0 · Offline campaign rehearsal with Python and SQLite**

Check a campaign before spending money. The skill guides an AI host through 20 marketing workflows. A deterministic Python runtime checks the supplied evidence, brief, channel constraints and performance figures. It records which tasks can proceed, which need more input and which require human review.

## Try it locally

Use Python 3 with SQLite support. Python 3.11 or later is recommended. No API keys or third-party packages are required.

```bash
git clone https://github.com/andrew138288-ship-it/marketing-engineering-skills.git
cd marketing-engineering-skills/skills/marketing-engineering
python demo.py
python -m unittest discover -s tests -v
```

The [example](skills/marketing-engineering/demo.py) uses a temporary database. With a $100 target, $300 spent, zero registrations and a closed conversion window, expect **recommend_pause** pending review. The missing Postiz binding should return **connector_missing**. Synthetic revenue of $900 on $300 of spend yields **ROAS 3.0**. No advertisement is changed.

## Use with a host

Load the repository root in a host that recognizes [.codex-plugin/plugin.json](.codex-plugin/plugin.json), or copy the complete skill folder into your host's skill directory. Preserve its relative paths. Running the Python modules requires an execution environment.

> Review campaign spring-01 using my interview notes and ad export. List supported claims, draft three channel variants and flag missing evidence and decisions that require approval. Do not publish.

Research checks that evidence is present. Strategy validates audience, angle, proof and offer. Content, search, outbound and retention depend on strategy. Ads depends on content. Analytics depends on research. These eight roles use fixed rules. The host supplies reasoning and content generation.

## Integration notes

- Brain stores versioned records with sources. Only approved versions appear in literal keyword search. Event IDs are unique within each project. Campaign and currency determine reporting scope.
- Analytics divides supplied margin by cost. The ledger divides revenue by cost. Zero cost yields a null ratio. Missing revenue events can look like zero revenue. Check completeness before interpreting results.
- Automation captures the current knowledge versions and metrics. Repeating the same request replays the snapshot. Use a fresh campaign ID and corresponding events for a new revision.
- Ten named adapter contracts accept trusted host callbacks. Integrated runs use mock bindings only. Mock results do not establish evidence. No vendor clients, model, scheduler or publishing service are bundled.

## Verification and limits

The original 58 local tests covered rules, orchestration, adapters, storage and dry runs. Some Python versions warn about unclosed test connections. Live integrations remain untested. Use sequential execution and keep database files private. The host must authenticate reviewers, restrict callbacks and protect stored inputs.

Versions 0.1–0.6 added workflow instructions, decisions, orchestration, adapter contracts, storage and integrated rehearsal. Future work includes growth analysis, anomaly detection and authorized integration tests.

Workflow design draws on portions of Greg Isenberg’s *How to Become a Marketing Engineer*. Original page images are excluded.
