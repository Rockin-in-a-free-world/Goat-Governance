---
name: copy-diff-review
description: Build a shareable before-and-after HTML page of every reader-facing copy change in a branch or PR, with additions in rose blush, removals marked in place, a clean "Reads as" line for rewrites, filters, and a summary report at the end. Use when asked to show, review, or share what copy a PR changes, to proof a copy-edit branch, or for a "before and after" of site or docs text.
---

# Copy diff review

Produces one self-contained HTML file that lets a reviewer read a PR's copy edits without reading code: before on the left, after on the right.

## Page anatomy

- **Top:** a short title, filter chips per kind of edit (serial comma, full stop dropped, capitalisation, wording, restructured), a search box, a live "Showing N of M" count, and a **Report ↓** button.
- **Body:** rows grouped by page (area), then section. Before is plain text. After shows additions as a rose-blush highlight and removals as a struck-through rose mark where the text used to be. Each row is tagged with its kinds.
- **Rewrites:** a row tagged Wording also gets a `Reads as` quote with the clean final text, because scratch-outs alone don't show the outcome.
- **Restructured text:** text that moves into a new element is merged back into the row it left and tagged Restructured. Examples are a heading split into a heading and a paragraph, or one statement split into a list of headings. The after column shows each new element on its own line, and `Reads as` shows the final text one element per line, because a word diff of a split reads as unrelated deletions and additions.
- **End:** the report. It has the computed finding ("N copy edits across M parts of the site"), counts per kind, a tally strip with one cell per edit coloured by kind, the legend, and the source footer with refs, SHAs and notes.
- **Display:** light and dark themes, stacks below 600px, and `calt` is off so `=>` isn't drawn as an arrow.

## Steps

1. **Find the real base. Never assume `main` or the fork's `staging`.** Compare candidates with `git rev-list --count BASE..HEAD` and `git merge-base`. A fork's `origin/staging` can be hundreds of commits behind, so the PR target is usually `upstream/<branch>`. Report the base you chose and why.
2. **Save the diff, then extract.** Run git yourself. The script runs no commands; it only reads files.
   `git -C <repo> diff -U4 --word-diff=porcelain <base> <head> -- src content > diff.txt`
   `python3 scripts/extract.py diff.txt [--areas assets/areas.<site>.json] [--source-root <repo>] > rows.json`
   - `--source-root` is used only to label rows from `*.generated.*` files. It needs `<head>` checked out in that repo. Without it, those rows are still extracted, just without the Worker and item label.
   - `--areas` is a JSON list of `[path substring, area name]`. The first match wins, and list order is page order. Put more specific substrings first. For example, `src/app/page` is needed for Home, because `app/page` also matches `build-an-app/page`.
   - Without `--areas`, the area is the file's parent folder.
3. **Check the rows before building:** the count, the areas, and a sample of each kind. Code comments, JSX attribute values (`as=`, `className=` and the like), and backtick class lists are skipped. JSX text split across lines is joined into one paragraph. Markdown list items stay separate. When git pairs a deleted prose line with an added code line, the prose side is kept. Look at any Restructured row against the source to confirm the merge.
4. **Build:**
   `python3 scripts/build.py rows.json <out.html> --title "<2–4 words>" --heading "<heading>" --base-ref <ref> --head-ref <ref> --base <sha> --head <sha> --date "<d Mon yyyy>" [--note "<plain text>"]`
   Use `--note` for anything a reviewer needs, for example "these rows come from generated data; fix them at the source".
5. **Check the result once:** take a headless browser screenshot at 1280px and 600px (Chrome-family headless won't go much narrower), or dump the DOM. Hash-anchor screenshots come out blank in headless runs, so don't treat that as a page bug.
6. **Save the file** where the user asks. Don't publish or upload it unless asked for that exact action, since it can hold unreleased copy.

## Report back

Give the file path, the base and head used, what was excluded (code comments, scripts, config, internal docs, uncommitted changes), and any copy problems noticed while reading the rows. For example, report a serial comma the PR missed on a line it didn't touch, as a finding to fix, not as part of the diff.

## Limits

- **The extraction is heuristic:** word-level `git diff --word-diff=porcelain`, refined with a token diff. String literals are pulled from TS/TSX. Unusual syntax can drop or merge a line, so spot-check against `git diff`.
- **Worker and item labels for `*.generated.*` files** come from the nearest object key and `name:` above the line, so they assume the MDK landing site's generated data shape.
- **Kinds are inferred.** A row can carry several kinds, and each kind it carries is counted once. Restructured matching works on words: an addition of two or more words whose words all come from another row's removed text in the same file counts as moved.
- **Fonts** load from Google Fonts. Offline, the page falls back to system fonts.

## Provenance

Written in a maintainer session on 2026-12-04, from the page built to review the landing site's pre-launch copy-proof PR. `assets/areas.mdk-site.json` is that site's area map.
