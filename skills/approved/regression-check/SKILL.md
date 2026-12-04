---
name: regression-check
description: Check a merge for content the target branch deliberately removed and the merge brings back, or added and the merge drops. Use when merging a release branch into a working branch, resolving merge conflicts, before a branch's PR lands on a release branch, or when auditing PRs already merged to a release. The agent runs git and gh commands that change no branch, index, or working tree; the bundled script only compares their saved output.
---

# Regression check

A merge with no conflicts can still undo work. This skill explains why, then gives a check that lists every line a merge
brings back after the target branch removed it on purpose, or removes after the target added it.

## No conflict does not mean no regression

Git merges by comparing each side with the merge base (or, in criss-cross history, the merge bases). It does not weigh
the individual commits in between, so it cannot see a decision one side made and then reversed:

| What happened | What git sees | Result |
| --- | --- | --- |
| The target changed a line, then changed it back | The target's net change to that line is nothing | The working branch's version wins, with no conflict |
| The target removed a sentence on purpose (for example, to state a rule once), and the working branch moved or copied it elsewhere | An addition the target never touched | The sentence comes back, with no conflict. A branch that only kept it in place loses it; one that rewrote it conflicts. |
| A conflict resolved by "take both" | The resolution is the author's | Text one side deleted on purpose returns |
| The same fact restated in different words | Different lines | Git merges both; the page states it twice |

So "Automatic merge succeeded" means only that the two sides' net changes don't overlap. It says nothing about why
either side changed what it did. The target's reasons live in its commit history, and only a check against that history
finds a reversed decision.

An example of the first and third rows, from one merge: a release commit, "voteAction keeps Promise<1>", reverted a
heading the working branch had also changed, so the branch's heading came back without a conflict. In the same file, a
"take both" resolution re-added a throw sentence the same release commit had removed so the section intro states the
rule once.

## When to run it

- **Resolving conflicts:** before choosing "take both", read the target's commits on the conflicted file
  (`git log -p <fork>..<target> -- <file>`, with `<fork>` found as `FORK` is in the branch check). Text a commit there
  deleted was removed on purpose. After committing the
  resolution, run the branch check.
- **After merging the release into your branch:** run the branch check on the merged branch before you push.
- **Before your PR lands:** run the branch check against the PR's base branch.
- **Release audit:** run the merge check over the last merged PRs before a release is cut.

## How it works

You or the agent run `git` commands that change no branch, index, or working tree, and save their output to a
temporary folder. `git merge-tree` adds objects to `.git`; fetching a PR head, in the PR audit, adds objects and
`FETCH_HEAD` and uses the network. The bundled [`scripts/regression_check.py`](scripts/regression_check.py) then compares
the two saved files. It starts no process, reads no repository, and opens no network connection, so every command that
touches the repository is one you see run.

Call the script by its full path inside this skill's folder, set as `RC` in the steps: the approved, digest-verified
copy, at the base directory the skill loads from. The steps run from the
repository under check, where a relative `scripts/` path would name that repository's own files, not this skill's.

- `merge.diff`: what landing the branch changes on the target
- `history.log`: every target commit since the branch left it, for the files the merge touches

The branch-off point follows first parents, not a plain `git merge-base`: a branch that merged the target early would
otherwise hide the target's older commits and empty the history.

## Branch check

Run from the repository, in bash or zsh. Set the target (use the remote-tracking name when your local branch may be
stale), the branch, and the script's full path:

```bash
T=upstream/release/<version>
B=HEAD
RC=<this skill's folder>/scripts/regression_check.py
OUT=$(mktemp -d)
git merge-tree --write-tree --name-only "$T" "$B" > "$OUT/merge-tree.out"
echo "merge-tree exit $?"
```

Exit `1` means the merge would conflict: `$OUT/merge-tree.out` lists the files. Resolve the merge, then start again on
the resolved branch. Any other exit code is an error: stop and read its message. On exit `0`, continue:

```bash
TREE=$(head -n 1 "$OUT/merge-tree.out")
FIRST=$(git rev-list --first-parent --reverse "$T..$B" | head -n 1)
if [ -z "$FIRST" ]; then echo "nothing to check: $B has no commits that are not on $T"; else
  FORK=$(git merge-base "$T" "$FIRST^")
  git diff -U0 "$T" "$TREE" > "$OUT/merge.diff"
  { git diff -z --name-only "$T" "$TREE" | xargs -0 git --literal-pathspecs log -p --no-merges --format='@@COMMIT %h %s' "$FORK..$T" --
    git diff -z --name-only "$T" "$TREE" | xargs -0 git --literal-pathspecs log -p -m --first-parent --format='@@COMMIT %h %s' "$FORK..$T" --
  } > "$OUT/history.log"
  python3 "$RC" "$OUT/merge.diff" "$OUT/history.log"
fi
```

## Merge check

For a merge commit already on the target. Set `M` to the merge commit. A squash merge has no second parent, so also set
`FIRST` to the PR's first commit, or the steps stop:

```bash
M=<merge commit>
RC=<this skill's folder>/scripts/regression_check.py
OUT=$(mktemp -d)
# squash merge only: FIRST=$(gh api repos/<owner>/<repo>/pulls/<number>/commits --jq '.[0].sha')
FIRST=${FIRST:-$(git rev-list --first-parent --reverse "$M^1..$M^2" 2>/dev/null | head -n 1)}
if [ -z "$FIRST" ]; then echo "no PR commits found: a squash merge needs FIRST set to the PR's first commit"; else
  FORK=$(git merge-base "$M^1" "$FIRST^")
  git diff -U0 "$M^1" "$M" > "$OUT/merge.diff"
  { git diff -z --name-only "$M^1" "$M" | xargs -0 git --literal-pathspecs log -p --no-merges --format='@@COMMIT %h %s' "$FORK..$M^1" --
    git diff -z --name-only "$M^1" "$M" | xargs -0 git --literal-pathspecs log -p -m --first-parent --format='@@COMMIT %h %s' "$FORK..$M^1" --
  } > "$OUT/history.log"
  python3 "$RC" "$OUT/merge.diff" "$OUT/history.log"
fi
```

To audit recent PRs, list them, then run the merge check for each, with `FIRST` from `gh` so squash merges work too.
A PR's first commit must be present locally: `git fetch <remote> pull/<number>/head` fetches it without changing any branch.

```bash
gh pr list -R <owner>/<repo> --base <target branch> --state merged --limit 10 --json number,mergeCommit \
  --jq '.[] | "\(.number) \(.mergeCommit.oid)"'
```

## Read the result

Exit codes: `0` no hits, `1` hits to review, `2` the merge diff holds conflict markers (resolve, then rerun).

Each hit names the file, the line, and the target commit that removed or added it.

| Hit | Means | Do |
| --- | --- | --- |
| `RE-ADDED` | A target commit removed this line after your branch left the target, and the merge brings it back | Read that commit's message and diff. Restore the target's version unless your branch is meant to reverse that decision, and say so in the PR. |
| `DROPPED` | A target commit added this line, and the merge removes it | Expected when your branch deliberately rewrites it. Otherwise restore it. |

A rewrite shows as a pair: the target's line `DROPPED` and your line in its place. Confirm each pair is intended.

After acting on the hits, diff each touched file against the target:

```bash
git diff <target> -- <file>
```

Every remaining difference should be one the branch means to keep. Remove the `$OUT` folder when you no longer need
its files.

## Limits

- The check matches whole lines. A removed fact that comes back reworded is not flagged; only a person reading the
  diff against the target catches it.
- Lines shorter than 12 characters, and bare fences and step tags, are skipped to cut noise.
- A branch whose history was rewritten (rebased or squashed) can start the window later than its real fork. Set
  `FIRST` to the branch's original first commit to correct it.
- A branch whose first commit is a root commit has no parent to start the window from, and `git merge-base` fails.
- File names reach `git log` through `xargs -0` with `--literal-pathspecs`, so spaces and glob or magic pathspec
  characters in a name are read literally.

## Tests

```bash
python3 -m unittest discover -s tests -q
```

Each fixture under `tests/fixtures/` holds the `merge.diff` and `history.log` these steps saved for one scenario, stored
as `merge-diff.txt` and `history-log.txt`: a reverted line, a "take both" resolution, a moved sentence, a dropped line,
a merged PR, a conflicting merge, and a clean branch. The tests are pure Python and start no process.

## Provenance

- **Source:** written for the MDK docs workspace on 2026-12-02, from a regression found in review: a release merge
  brought back a `voteAction` heading and a throw sentence that a release commit had removed. It replaces the memory
  candidate `merge_check_release_reverts`.
- **Script and tests:** written in that session; standard library only, no third-party code.
- **Fixtures:** generated by running this file's Branch check and Merge check commands, in bash and zsh, on throwaway
  repositories that hold one synthetic `README.md` per scenario. They hold no repository content.
- **Checked against real history:** the steps and the script found the same hits as the earlier, process-running
  version of the script on the release branch and merged PRs they were written for.
