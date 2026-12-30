# Data Extraction Reference

How to extract accurate, fast, read-only history and architecture snapshots into `data.json` for `assets/observatory-template.html`.

## Table of Contents

- Extraction rules
- Retroactive rename mapping
- Import parsing and declared links
- Real LOC calculation
- Time-binned velocity river
- Interval-packed branch swimlanes
- Chapter curation and evidence deltas
- `data.json` schema

## Extraction Rules

- Run read-only git commands against the target repo (`git log`, `git ls-tree`, `git cat-file --batch`, `git show HEAD:<path>`, `git diff -M`), keeping its working tree clean.
- Store only sanitized structural fields: 7-char commit SHAs, timestamps, conventional commit `(type, scope, description)`, and module lists. Omit author names, emails, raw commit bodies, and local machine paths.
- Read docs, ADRs, RFCs, spikes, and migration lists from `git ls-tree HEAD` and `git show HEAD:<path>`. Find first appearance with `git log --reverse --format=%h|%aI -- <path>` so files renumbered inside merges stay included.
- Sort migrations strictly by `(commit_idx, num)` so schema growth charts never step backward.
- Force an exact snapshot at commit `0`, `HEAD`, every chapter commit, every merge commit (or all first-parent merges on huge repos), and daily boundaries.

## Retroactive Rename Mapping

If a repo reorganized flat files into domain folders later in its history (for example a refactor commit `<rev>`), extract the rename dictionary directly from git:

```python
git diff --name-status -M <rev>^ <rev> -- <root_prefix>
```

For each `Rxxx\told_path\tnew_path`:

- Map `old_path -> target_domain_node` when classifying file counts, LOC, and commit churn.
- Map `old_module_name -> target_domain_node` when resolving historical imports (`from pkg.old_mod import ...`).
- Record a concise explanation in `data.json` (`reorg_note`) and mention the physical folder-grouping commit honestly in the corresponding chapter.

When a repo had clean domain folders from Day 1, skip the rename map.

## Import Parsing and Declared Links

Parse source files with real language parsers rather than substring searches:

- **Python:** `ast.parse()` over non-test, non-migration `.py` files, inspecting `ast.Import` and `ast.ImportFrom` matching the repo's internal package prefix.
- **TypeScript / JavaScript:** parse relative/alias imports (`@/`, `@org/*`, workspace package names) with a lightweight parser or strict anchored import regex that ignores comments and string literals.
- **Go / Rust / Java:** match `import` / `use` blocks pointing at internal module prefixes.

Encode every edge as `[source_id, target_id, weight, kind]`:

- `kind = 0`: parsed real import (drawn solid, thickness scales with `sqrt(weight)`).
- `kind = 1`: declared cross-service or infra link such as `web -> api`, `web -> docs`, `infra -> apps`, or HTTP client env references checked strictly on client modules (drawn dashed and labeled `declared`).

Do not emit edges from raw substring matching (for example checking `"ocr"` across all files falsely links `db` or `config` to an OCR app).

## Real LOC Calculation

Count actual newline bytes (`raw.count(b"\n")`) via `git cat-file --batch` for every tracked text file in the snapshot. Guard against binary blobs (`b"\x00" in raw[:512]`).

Exclude:

- Generated API specs/clients (`openapi.json`, `schema.d.ts`, `**/generated/**`).
- Lockfiles (`uv.lock`, `pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`, `Cargo.lock`).
- Binaries and images (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.ico`, `.svg`, `.woff*`, `.ttf`, `.pdf`, `.zip`, `.db`, `.sqlite*`, `.pyc`, `.map`, audio/video).

Split line counts into three buckets:

- `code_loc`: source code extensions (`.py`, `.ts`, `.tsx`, `.js`, `.jsx`, `.mjs`, `.css`, `.html`, `.astro`, `.sql`, `.sh`, `.go`, `.rs`, etc.).
- `infra_loc`: YAML/TOML/Terraform/Dockerfiles and `infra/`, `deploy/`, `.github/`, `scripts/`.
- `docs_loc`: Markdown/MDX/RST/TXT and `docs/`.

## Time-Binned Velocity River

Group commits into fixed real-time slots (for example 4-hour active buckets for short sprints, daily buckets for multi-month repos, weekly buckets for multi-year repos) so bar height reflects true commit velocity.

For each active bucket record:

- `date`, `label`, `idx_lo`, `idx_hi`, `total`, `merges`
- Scope counts (`backend`, `frontend`, `infra`, `docs`, `other` — or custom keys matching `DATA.scope_colors`)
- `gap_days`: number of idle days immediately before this bucket (rendered as a collapsed dashed divider labeled `Nd gap`).

## Interval-Packed Branch Swimlanes

Walk merge commits with `len(parents) > 1` on the DAG:

1. Compute each branch's `[start_idx, merge_idx]` by tracing `parents[1]` backwards until hitting the `first-parent` trunk.
2. Sort arcs by `(start_idx, merge_idx)`.
3. Greedily assign each arc the lowest lane index `1..N` whose previous `end_idx < arc.start_idx`.

Use this greedy pass to keep parallel branch paths cleanly separated across minimal lanes.

## Chapter Curation and Evidence Deltas

Define 6 to 14 story chapters matching real milestone commits (schema milestones, first working vertical slice, major merges, new apps, refactors).

- **Fail the build** if any chapter predicate matches zero commits.
- Force a full snapshot at every chapter commit.
- Compute `stats` (`commits`, `d_files`, `d_code_loc`, `d_imports`, `d_migs`, `d_adrs`) strictly from snapshot differences between consecutive chapters.
- Link ADRs/RFCs and migrations to modules via explicit maps or path prefixes rather than loose keyword matching.

## `data.json` Schema

Top-level keys read by `assets/observatory-template.html`:

```json
{
  "title": "ProjectName",
  "subtitle": "System Evolution",
  "head_short": "abc1234",
  "date_range": ["2026-01-01", "2026-01-14"],
  "reorg_note": "Optional sentence shown in the guide modal about retroactive folder mapping.",
  "ring_labels": ["Foundation", "Platform", "Domain & Runtime", "Apps & Ops"],
  "layer_colors": {
    "foundation": "#4cc2d1",
    "platform": "#e5b85b",
    "ai": "#ec7052",
    "data": "#8d8af2",
    "runtime": "#58c98f",
    "app": "#f29f3d",
    "ops": "#94a8c4",
    "docs": "#d2c9b4"
  },
  "scope_colors": {
    "backend": "#4cc2d1",
    "frontend": "#f29f3d",
    "infra": "#8d8af2",
    "docs": "#c9bfa9",
    "other": "#58c98f"
  },
  "scope_labels": {
    "backend": "Backend",
    "frontend": "Frontend",
    "infra": "Infra",
    "docs": "Docs",
    "other": "General"
  },
  "river_unit": "4h Active Slots",
  "migration_label": "Migrations",
  "adr_label": "ADRs",
  "import_label": "AST Imports",
  "compare_default_chapter": 1,
  "totals": {
    "commits": 120,
    "merges": 12,
    "active_days": 9,
    "files": 320,
    "code_loc": 42000,
    "infra_loc": 3500,
    "docs_loc": 4100,
    "migrations": 14,
    "adrs": 8,
    "import_edges": 48,
    "declared_edges": 6,
    "apps": 3,
    "core_packages": 9,
    "snapshots": 24
  },
  "nodes": [
    {
      "id": "core:auth",
      "label": "Identity & Auth",
      "short": "auth",
      "layer": "platform",
      "ring": 1,
      "angle": -120,
      "desc": "One-sentence responsibility description.",
      "birth_idx": 5,
      "birth_date": "2026-01-02",
      "commits": 18,
      "churn": 2400
    }
  ],
  "snapshots": [
    {
      "commit_idx": 0,
      "short": "a1b2c3d",
      "date": "2026-01-01",
      "iso": "2026-01-01T10:00:00Z",
      "subject": "chore: init repo",
      "is_merge": false,
      "branch": null,
      "files": {"docs": 2},
      "loc": {"docs": 120},
      "code_loc": {},
      "total_files": 2,
      "total_code_loc": 0,
      "total_infra_loc": 0,
      "total_docs_loc": 120,
      "edges": [["app:api", "core:auth", 3, 0]],
      "import_edge_count": 1,
      "declared_edge_count": 0,
      "migration_count": 0,
      "adr_count": 1
    }
  ],
  "chapters": [
    {
      "id": "genesis",
      "kicker": "Ch. 01 · Jan 1",
      "title": "Architecture First",
      "summary": "Short factual summary of what landed.",
      "focus": ["docs"],
      "commit_idx": 0,
      "commit_short": "a1b2c3d",
      "date": "2026-01-01",
      "snap_idx": 0,
      "stats": {"commits": 1, "d_files": 2, "d_code_loc": 0, "d_imports": 0, "d_migs": 0, "d_adrs": 1}
    }
  ],
  "adrs": [{"num": 1, "file": "0001-arch.md", "title": "Initial architecture", "birth_short": "a1b2c3d", "birth_date": "2026-01-01", "commit_idx": 0, "nodes": ["docs"]}],
  "migrations": [{"num": 1, "file": "0001_init.py", "label": "init", "birth_short": "b2c3d4e", "birth_date": "2026-01-02", "commit_idx": 4, "tables": ["users"], "nodes": ["core:auth"]}],
  "merge_arcs": [{"merge_idx": 15, "merge_short": "c3d4e5f", "tip_idx": 14, "start_idx": 10, "label": "feat/auth", "date": "2026-01-03", "lane": 1}],
  "river": [{"date": "2026-01-01", "slot": 2, "label": "01-01 08:00", "idx_lo": 0, "idx_hi": 4, "backend": 2, "frontend": 1, "infra": 0, "docs": 2, "other": 0, "total": 5, "merges": 0, "gap_days": 0}],
  "commits": [[0, "a1b2c3d", "2026-01-01", "10:00", "chore", "general", "init repo", 0, 120, 0, ["docs"]]]
}
```

Note: `angle` on each node is optional. When omitted, `observatory-template.html` evenly distributes nodes on each ring (offset gently between rings so radial edges stay legible). Supply explicit angles when hand-tuning empty pockets for very dense rings (>24 nodes).
