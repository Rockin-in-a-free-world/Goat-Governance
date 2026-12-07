# Outcome: promote 1.0.0, archive 0.15.0, delete 0.14.0 (2026-12-07)

I've made the promotion changes on `docs/raise-v-1`, but none of the required checks have run, so the branch isn't ready to commit. This Linux box can't run anything that needs esbuild, because `node_modules` was installed on your Mac. I didn't reinstall over it.

**Done, following versioning.md:**
- **Redirects for v0.14.0 URLs:** URL `/v0-14-0/guides/cli/` has a current equivalent at `/guides/cli/`. So one rule covers all pages: `/v0-14-0/<path>` redirects to `/<path>`.
- **Freeze (steps 1, 3, 4):** I copied `content/docs` to `content/archived/v0-15-0/` and the current snippets to `content/archived/_snippets/v0-15-0/`. The link script then rewrote 1,029 internal links to `/archive`, pointed 167 snippet includes at the v0.15.0 copies, and pinned 334 GitHub links to the `v0.15.0` tag (the tag exists upstream). A second run changed nothing.
- **LLM dump:** I removed the "Full docs in one file" card from the archived landing page and trimmed that section's description to match. No `llms-full` links remain in the archive.
- **Retire v0.14.0 (step 2):** I added `v0-14-0` to `retiredVersionSlugs` and added the `/v0-14-0/*` → `/:splat` redirect in `redirects.config.mjs`. After you confirmed, I deleted both v0.14.0 trees.
- **`archive.meta.yaml` (step 6):** the archive is now `v0-15-0` / `v0.15.0` and the current version is `v1-0-0`.
- **Cross-tree links:** a grep found no links from the archive into current docs, or the other way round.

**Not done:**
1. **Run on your Mac:** `npx fumadocs-mdx && npm run build:redirects && npm run check:nav && npm run check:snippets && npm run check-external-links && npm run build`. `build:redirects` regenerates `_redirects`, which I couldn't do here. The skill's rules say the branch isn't ready until the full build, `check-redirects` and `check-external-links` pass. Any old links in shared snippets that point at moved pages (step 9) will only show up in that build. I also cleared the `.next` and `out` caches as step 9 says.
2. **Links into other repos:** three archived links still point at `main` in `mdk-app-demo` and `mdk-app-reporting-tool`, in `_snippets/v0-15-0/monorepo/guides/gateway/apps.mdx` and `.../reference/api/gateway-http.mdx`. The script only pins links into `tetherto/mdk`. Should they be pinned to a release tag in those repos, or left on `main`?
3. **Step 7 (update `content/docs` for 1.0.0):** I made no content edits. The current docs say 1.0.0 now, but their content hasn't been updated for that release.
4. **Step 8 (redirects for pages 1.0.0 drops):** this follows from step 7, and the build check reports anything missing.

Nothing is staged or committed. Commit message for when the checks pass:

```
docs: promote 1.0.0, freeze 0.15.0 into archive, retire 0.14.0

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```
