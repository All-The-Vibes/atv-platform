# Prototype Catalog

The **Prototype Catalog** is the structured registry of problems and ideas curated from ATV community channels. Each entry represents a real problem that can be prototyped.

## Directory Structure

```
prototype-catalog/
├── catalog/           # YAML files — one per problem/idea
├── schemas/           # JSON Schema for validation
└── scripts/           # Automation scripts
```

## How It Works

### Browse Problems
Look through the `catalog/` directory. Each `.yaml` file describes a problem with its context, source, and current status.

### Pick a Problem to Prototype
1. Find an entry with `status: open`
2. Create a branch: `git checkout -b prototype/<entry-id>`
3. Build your prototype with AI assistance
4. Submit a PR linking to the catalog entry

### Add a New Problem/Idea
1. Create a new `.yaml` file in `catalog/` following the schema
2. Use the entry ID as the filename (e.g., `my-problem.yaml`)
3. Validate: `python prototype-catalog/scripts/validate_catalog.py`
4. Submit a PR for community review

### Validate Entries
```bash
pip install pyyaml jsonschema
python prototype-catalog/scripts/validate_catalog.py
```

## Schema

See [`schemas/catalog-entry.schema.json`](schemas/catalog-entry.schema.json) for the full schema definition.

### Required Fields
- `id` — Unique identifier (lowercase, hyphens)
- `title` — Short descriptive title
- `type` — `problem`, `idea`, or `enhancement`
- `status` — `open`, `in-progress`, `prototyped`, or `archived`
- `description` — Detailed description
- `source` — Where this was discovered (channel, author, date)
- `tags` — Categories and technology tags
- `created_at` / `updated_at` — Timestamps

## Current Catalog

| Entry | Type | Status | Source |
|-------|------|--------|--------|
| [Idea to Prototype Generator](catalog/idea-to-prototype-generator.yaml) | problem | open | Issue #1 |
| [Natural Language Compiler](catalog/natural-language-compiler.yaml) | problem | open | Issue #2 |
| [Consumer MCP App Harness](catalog/consumer-mcp-app-harness.yaml) | idea | open | Issue #3 |
| [ADO Flow](catalog/ado-flow.yaml) | problem | open | Issue #4 |

## Related Documentation

- [Prototype Marketplace Plan](../docs/prototype-marketplace-plan.md) — Full inner loop / outer loop system design
