---
name: marketing-engineering
description: Build evidence-grounded marketing workflows across research, content, search, advertising, outbound and retention. Use for marketing engineering and growth system design.
---
# Marketing Engineering v0.6.0
Read references/workflows.md before executing. Ask for project, goal, authorized sources, budget and available channels only when missing. Read the six marketing-brain files if available; mark missing facts unknown. Never invent evidence. Produce a campaign brief with unique ID, audience, customer evidence, angle, proof, offer, channel, metric, owner and approval status. Run research before production; validate organic signals before recommending paid expansion. Record source, date, sample size and attribution limitations. Read-only actions may run within authorization; external sends, publication, spending and policy changes require approval. Return deliverables, evidence, blockers and next decision. Do not claim external execution without tool receipts.

## Runtime
Use runtime/engine.py for local decision checks and SQLite audit/idempotency. Seven task categories route to the existing 20 workflow definitions; the runtime does not execute all 20 workflows. Input/output envelope schemas are in schemas/. Run `python -m unittest discover -s tests -v` from package root. External execution is disabled; approval_required is a recommendation state, not an authorization. Retry helper is for read-only operations, not sends. Use a persistent SQLite path for cross-process audit. No real connectors are bundled. Missing source pages 13–14 remain unresolved.

## Workflow coordinator
Use `runtime/orchestrator.py` for eight deterministic agent roles and dependency checks. It returns decisions, not generated content or live research. Each role shares project and campaign identifiers; missing inputs block dependent tasks. Approval-required decisions never execute. Campaign revisions require a new ID. SQLite replay is intended for sequential local use, not concurrent distributed workers. No live connector or LLM is bundled. The strategy brief is caller-supplied and proof is not independently verified.

## Adapter layer
Use runtime/adapters.py to register explicitly authorized host handlers for ten named capabilities. Mock is default; never treat simulated output as evidence. Live mode requires a host-provided handler and receipt, not bundled API credentials. Receipt is a caller assertion, not independently verified. Only read/draft operations are supported; host must enforce actual read-only behavior. The registry is standalone; orchestrator does not automatically invoke it. No automatic retries of external operations. See references/adapters.md.

## Marketing Brain and data center
Use runtime/brain.py for project-scoped, source-labelled knowledge versions. New records are drafts; only explicitly approved versions enter context. Search is literal substring matching, not semantic RAG. Host must authenticate project membership and approvers; the local boolean is not authentication. Event ledger deduplicates IDs and reports caller-assigned campaign revenue/cost by currency; no causal or multi-touch attribution. No automatic orchestrator integration, encryption or production access controls. Never treat a source label as verified evidence.

## Integrated dry-run automation
Use runtime/automation.py with a persistent local SQLite file and AdapterRegistry. Approved project context is supplied to selected mock adapters after coordinator readiness checks. Campaign reports and knowledge version IDs are recorded in the run snapshot. Same request replays the snapshot; use a new campaign revision for refreshed data. Mock outputs are not evidence and do not feed downstream decisions automatically. Host must authorize handlers and project access. No live execution, scheduler, crash-safe external delivery or independent AI model is included. Sequential use only; a crash before snapshot commit can repeat mock calls.
