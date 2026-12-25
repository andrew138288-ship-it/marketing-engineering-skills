# Skill Library — Usage Guide

This repository contains reusable, locally verifiable AI skills. Each package is self-contained and includes a `SKILL.md`, machine-readable rules, a validator, a sample input, and a test report.

## Included skill packages

| Skill | Purpose | Package |
|---|---|---|
| Mental Models & Decision Intelligence v1.0.0 | Evidence-based decisions, model selection, risk review and post-decision learning | `mental-models-decision-v1.0.0.zip` |
| Ecommerce Product Intelligence v1.0.0 | Blue-ocean product research, sourcing, unit economics, testing, channel and inventory decisions | `ecommerce-product-intelligence-v1.0.0.zip` |
| Viral Content Engineering v0.1.0 | Evidence-led topic discovery, hooks, platform adaptation and controlled content experiments | `viral-content-engineering-v0.1.0.zip` |
| Marketing Engineering v0.6.0 | Marketing operations and engineering workflows | `skills/marketing-engineering/` |

## Quick start

1. Download the ZIP package from this repository's `skill-packages/` directory.
2. Unzip it into your local skills workspace.
3. Read the package's `SKILL.md` before execution.
4. Install the folder with your agent's supported skills loader, or reference the `SKILL.md` directly in your agent workspace.
5. Run the included validator against the example input before using real business data.\n6. To validate every committed archive locally, run `python scripts/verify_skill_archives.py` from the repository root. This checks the manifest, ZIP CRCs, required files and bundled unit tests.

These packages are plain files. They do not install themselves into ChatGPT or Codex automatically.

## Skill-specific usage

### 1. Mental Models & Decision Intelligence

Use when comparing strategic options, architecture choices, investments of time or resources, or high-impact decisions.

Prompt template:

> Use mental-models-decision. Goal: [goal]. Constraints: [constraints]. Options: [A/B/C and do nothing]. Reversibility and maximum acceptable loss: [details]. Separate facts, assumptions and inferences; select at least two complementary models; cite evidence and counter-evidence; produce a recommendation, risks and a validation plan.

Validation:

```bash
cd mental-models-decision
python verify.py example.json
python -m unittest -v
```

### 2. Ecommerce Product Intelligence

Use when researching products, long-tail demand, suppliers, differentiation, listing creative, test budgets, channel economics, inventory and seasonal timing.

Prompt template:

> Use ecommerce-product-intelligence. Market: [country]. Platform: [platform]. Category: [category]. Currency: [currency]. Period: [period]. Budget: [budget]. Target contribution profit: [target]. Find and rank opportunities using dated evidence, competitor review pain points, supplier checks, IP/compliance screening and full unit economics. Distinguish observed data from assumptions; do not invent sales or supplier facts.

Validation:

```bash
cd ecommerce-product-intelligence
python verify.py example.json
python -m unittest -v
```

Important: the original visual source omitted page 6. Rules E26–E30 are intentionally marked as missing; the package does not fabricate them. Numerical tactics shown in the source images are treated as hypotheses, not universal thresholds.

### 3. Viral Content Engineering

Use when generating content ideas, hooks, platform adaptations and controlled experiments.

Prompt template:

> Use viral-content-engineering. Product: [product]. Audience: [audience]. Platform: [platform]. Goal: [goal]. Evidence and sources: [evidence]. Brand voice: [voice]. Baseline: [baseline]. Generate evidence-backed ideas and five distinct hooks, adapt the master content without changing facts, then design an experiment with metrics, denominator, observation window, minimum sample, control and stop rules.

Validation:

```bash
cd viral-content-engineering
python verify.py experiment.json
python -m unittest -v
```

## Evidence and safety rules

- Label unknown information as unknown; never fill gaps with invented facts.
- Record source URL or file location, collection date, metric definition and counter-evidence.
- Search volume is not sales. CTR alone does not establish commercial success.
- Validate contribution profit after procurement, packaging, logistics, duties, platform/payment fees, expected returns and acquisition costs.
- Check intellectual property, product safety, platform policy and destination-market rules before launch.
- Validators check structure and configured thresholds only. They do not prove source authenticity, statistical significance, legal compliance or business success.
- Purchasing, ad spend, listing, pricing, publishing, outreach and account changes require explicit human approval.

## Repository layout

```text
skill-sources/                 # Editable, version-controlled source for all three skills
  mental-models-decision/
  ecommerce-product-intelligence/
  viral-content-engineering/
skill-packages/                # Reproducible distributable ZIPs + manifest
scripts/
  build_skill_archives.py
  verify_skill_archives.py
.github/workflows/
  validate-skill-packages.yml
docs/
  USAGE.md
```

To rebuild the distributable ZIPs from source, run `python scripts/build_skill_archives.py`. Then run `python scripts/verify_skill_archives.py` to validate the manifest, ZIP CRCs, required files and bundled tests.

## Repository-wide validation\n\nThe GitHub Actions workflow `.github/workflows/validate-skill-packages.yml` runs when skill packages or their validator change, and can also be started manually from the Actions tab. It executes `scripts/verify_skill_archives.py` against every archive listed in `skill-packages/manifest.json`. A green workflow run is required before treating a package release as verified.\n\n## Versioning

Keep each skill's version in its package name and its own `SKILL.md`. Record source coverage, missing source material, validation output and known limitations when releasing a new version.
