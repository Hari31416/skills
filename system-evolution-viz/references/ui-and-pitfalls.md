# UI Design & Battle-Tested Pitfalls

Every layout, animation, accessibility, and browser pitfall caught while building and reviewing the reference observatory, already fixed in `assets/observatory-template.html`. Consult this before customizing the template.

## Known Pitfalls Already Prevented

1. **`requestAnimationFrame` `dt = 0` freeze:**
   Calling `kickLoop()` re-entrantly from `syncUI()` inside `frame()` resets `lastTime = 0`, freezing `dt = 0` and stalling playback permanently. Always guard re-entrant calls with an `inFrame` flag (`needsAnotherFrame = true`) and only reset `lastTime = 0` when restarting an idle loop.
2. **Camera stuck off-center after guided tour:**
   Zooming hard onto a single focus node (such as `docs` in Chapter 1) shoves the entire graph off-screen. Guard `frameNodes()` to stay centered when `ids.length < 2`, clamp zoom (`<= 1.18 * fitScale`) and pan, and call `fitCamera(false)` when stopping a tour, pressing Play/Replay, switching to Compare, or jumping manually to a chapter.
3. **River date axis clipped below the viewport:**
   Keep `.console` at `min-height: 0; overflow: hidden` and `#river` at `position: absolute; inset: 0` inside `.river-svg-wrap`.
4. **Edge chapter diamonds clipping at `x = 0` / `x = width`:**
   Reserve horizontal padding (`RIVER_PAD_X = 10`) inside the SVG for bars, pins, playhead, and pointer scrubbing consistently.
5. **Tooltip overlapping scrubber header text:**
   Use `position: fixed` positioned above `riverWrap.getBoundingClientRect().top`, with a solid dark background (`#0e1520`).
6. **Low-contrast browser text selection:**
   Set custom `::selection` matching the accent palette (`rgba(229, 179, 84, 0.34)` background, `#fff8e7` ink) and keep muted labels at `#818ea0` or brighter on `#070b11` backgrounds. Put `user-select: none` on draggable scrubber headers.
7. **Overlapping branch names in swimlane views:**
   When parallel merges cluster on busy days, render clean arcs with hover tooltips, dedupe date headers closer than `48px`, and place a browsable chip grid below the chart.
8. **Ring labels colliding with nodes:**
   Draw ring labels with a dark backing pill (`rgba(7, 11, 17, 0.86)`) placed in an open angular pocket clear of nearby node angles.
9. **Inspect tab DOM thrashing during playback:**
   Rebuilding the Inspector panel on every `syncUI()` frame drops clicks and flickers. Cache `${snapIdx}:${selectedNodeId}:${cmpB}` and re-render only when it changes.
10. **Spacebar hijacking focused buttons/tabs:**
    Return early in the global `keydown` handler for `INPUT`, `SELECT`, `TEXTAREA`, `BUTTON`, `A`, and ARIA `tab` / `slider` / `button` roles.
11. **Compare mode mixing two timestamps:**
    In Compare mode, switch the header telemetry and HUD caption to show `A -> B` diffs so users never confuse playhead time with Snapshot B. Show both `NEW` (emerald) and `REMOVED` (coral dashed) nodes.
12. **Mobile layout collapsing:**
    At `<= 860px`, switch to stacked `auto` rows, give `.canvas-wrap` a fixed `min-height: 58vh; height: 58vh`, set `overflow-x: hidden`, wrap headers/legends cleanly, and use `touch-action: none` plus `pointercancel` on drag surfaces.
13. **Self-contained hosting compatibility:**
    Use local system serif/sans/mono font stacks and URL hash deep-linking (`#ch=`, `#node=`, `#mode=`) so pages deploy cleanly under shared-origin static subpaths (`/slug/`).

## Visual Guide Modal

Always include the `? Guide` button and modal so unfamiliar viewers can decode solid vs. dashed lines, ambient vs. new-edge moving dots, merge-commit shock waves vs. new-module rings, the `sqrt(loc)` sizing formula, compare badges, river time slots, and hotkeys. Keep modal spacing compact enough that all cards fit cleanly inside a `1280x800` viewport.

## Node Spacing Checklist

On concentric rings `[114, 222, 336, 444]`, verify minimum center-to-center distance between any two nodes is `>= 95` world units (node radii max at `36px`). If a repo has >32 nodes, either collapse minor leaf packages into one node per area or add a fifth outer ring (`540`).
