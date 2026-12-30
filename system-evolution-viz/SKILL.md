---
name: system-evolution-viz
description: Build a standalone interactive HTML page showing how a repository evolved over commits and time. Use when asked to visualize git history, showcase how a codebase grew, build an architecture timeline, or update an existing evolution page.
---

# System Evolution Visualization

Generate a single-file interactive **System Evolution Observatory** from committed `HEAD` git history, visually verified in a browser before handoff or deploy.

## Build a new page

### 1. Inventory the repository read-only

Read exclusively through git commands (`log`, `ls-tree`, `cat-file --batch`, `show`, `diff -M`) so the target working tree stays untouched. Write scripts and outputs to a separate scratch or output folder unless asked to commit them inside the repo.

Identify:

- Total commits, merge count, active date range, and cadence (`git log --reverse`).
- Architectural boundaries: apps, services, packages, top-level domain folders, infra, and docs. Group leaf files into these nodes on fixed concentric rings.
- Major folder-reorganization commits (`git log --diff-filter=R` / `git diff --name-status -M <rev>^ <rev>`). Mapping renames retroactively gives every module its true birth date and import trail.
- Primary languages (for real import parsing) and generated/lock/binary paths to exclude from LOC.
- Narrative artifacts: ADRs, RFCs, spikes, phase plans, DB migrations, and merge branch names.

Done when every planned node, chapter commit, import parser, excluded path pattern, and any retroactive rename commit is named.

### 2. Extract `data.json`

Read [references/data-extraction.md](references/data-extraction.md) before writing the extractor. It defines the `data.json` schema, rename mapping, import parsing vs. declared links, real-newline LOC buckets, time-binned velocity slots, interval-packed swimlanes, and chapter evidence deltas.

Done when:

- Every chapter predicate matches an actual commit (extractor fails fast on misses) and owns an exact snapshot.
- Headline totals, step charts, and detailed lists agree on migration/artifact counts, sorted monotonically by `commit_idx`.
- Automated scans find only sanitized repository metadata (free of emails, tokens, keys, and local machine paths like `/Users/...` or `/home/...`).

### 3. Bundle the standalone page

Run the bundled builder with [assets/observatory-template.html](assets/observatory-template.html):

```bash
python3 scripts/build_html.py --data data.json --template assets/observatory-template.html --out site/index.html
```

Populate `title`, `subtitle`, `ring_labels`, `layer_colors`, `node.desc`, `reorg_note`, and `chapters` in `data.json` to match the target repository. Read [references/ui-and-pitfalls.md](references/ui-and-pitfalls.md) only when modifying template layout, canvas animation, or modal behavior.

Done when `site/index.html` builds cleanly and its inline `<script>` passes `node --check`.

### 4. Verify in a browser

Inspect `site/index.html` at desktop (~1280×800) and mobile (~390×844):

- Initial `HEAD` view: legible, separated node and ring labels, single-row legend, full river date axis inside the viewport, zero horizontal scroll on mobile.
- Playback: click **Play Guided Story Tour**, stop it, then press **Play / Replay**. Confirm commits advance, nodes fade cleanly, and the camera stays centered.
- Views & modal: inspect Chapter 1, an early mid-build chapter, **Branches** (clean arcs, hover tooltips, browsable chip grid), **Compare** (header matches `A -> B`), and the **`? Guide`** modal (all cards fit at 1280×800).
- Console & static hygiene: zero console errors, zero external font/CDN URLs, zero root-absolute asset paths, zero `localStorage`.

Done when every view above is verified and any client-sensitive fields (commit subjects, branch handles, table names, doc titles) are flagged to the user before public or unlisted sharing.

## Update an existing page

When asked to update an existing visualization after new commits:

1. Check commits, new apps/packages, migrations, ADRs, and merges since the previous `HEAD`.
2. Update node/chapter mappings in the extractor, re-run extraction, and rebuild with `scripts/build_html.py`.
3. Re-run step 4 checks for any newly added nodes or chapters, then redeploy to the existing slug when updating a hosted page.

Done when the rebuilt page reflects the new `HEAD` commit count, totals, and chapters cleanly.
