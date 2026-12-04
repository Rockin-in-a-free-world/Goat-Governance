#!/usr/bin/env python3
"""Find lines a merge brings back after the target branch deliberately removed them.

Reads two text files the caller saved with git (SKILL.md lists the commands) and starts no
process, reads no repository, and opens no network connection:

  MERGE_DIFF   `git diff -U0 <target> <merged tree>`: what landing the branch changes on the target
  HISTORY_LOG  `git log -p` of the target since the branch left it, one `@@COMMIT <sha> <subject>`
               line before each commit

It reports, per file:

  RE-ADDED  a line the merge adds that a target commit removed in that window
  DROPPED   a line the merge removes that a target commit added in that window

Exit codes: 0 no hits, 1 hits to review, 2 MERGE_DIFF holds conflict markers (resolve first).

Usage: regression_check.py MERGE_DIFF HISTORY_LOG
"""
import collections
import sys

READDED = 'RE-ADDED (target removed it)'
DROPPED = 'DROPPED (target added it)'
SKIP = {'```', '</Step>', '<Step>', '</details>', '<details>', '</Steps>', '<Steps>'}
CONFLICT_MARKERS = ('<<<<<<< ', '>>>>>>> ')

Hit = collections.namedtuple('Hit', 'kind path line commits')


class MergeConflict(ValueError):
    """The merge diff still holds conflict markers."""


def trivial(line):
    return len(line) < 12 or line in SKIP


def _path(header):
    """`diff --git a/x b/x` -> x (the b side, so renames key to their new path)."""
    return header.rsplit(' b/', 1)[1] if ' b/' in header else None


def parse_diff(text):
    """Lines added and removed per file in `git diff` output."""
    added, removed, path = {}, {}, None
    for line in text.splitlines():
        if line.startswith('diff --git '):
            path = _path(line)
        elif line.startswith(('+++', '---', '@@')):
            continue
        elif path and line.startswith('+'):
            added.setdefault(path, set()).add(line[1:].strip())
        elif path and line.startswith('-'):
            removed.setdefault(path, set()).add(line[1:].strip())
    return added, removed


def parse_history(text):
    """Per file, which target commits added or removed each line."""
    added, removed = {}, {}
    commit = path = None
    for line in text.splitlines():
        if line.startswith('@@COMMIT '):
            commit, path = line[9:], None
        elif line.startswith('diff --git '):
            path = _path(line)
        elif line.startswith(('+++', '---', '@@')) or not (commit and path):
            continue
        elif line.startswith('+'):
            added.setdefault(path, {}).setdefault(line[1:].strip(), set()).add(commit)
        elif line.startswith('-'):
            removed.setdefault(path, {}).setdefault(line[1:].strip(), set()).add(commit)
    return added, removed


def analyse(merge_diff, history_log):
    added, removed = parse_diff(merge_diff)
    if any(line.startswith(CONFLICT_MARKERS) for lines in added.values() for line in lines):
        raise MergeConflict('the merge diff holds conflict markers')
    t_added, t_removed = parse_history(history_log)
    hits = []
    for path in sorted(set(added) | set(removed)):
        gone, new = t_removed.get(path, {}), t_added.get(path, {})
        hits += [Hit(READDED, path, l, sorted(gone[l])) for l in sorted(added.get(path, ())) if not trivial(l) and l in gone]
        hits += [Hit(DROPPED, path, l, sorted(new[l])) for l in sorted(removed.get(path, ())) if not trivial(l) and l in new]
    return hits


def report(hits, out=None):
    out = out or sys.stdout
    print(f'{len(hits)} hit(s)', file=out)
    for h in hits:
        print(f'  {h.kind}: {h.path}\n    | {h.line[:150]}\n    target commit(s): {"; ".join(h.commits)[:220]}', file=out)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] in ('-h', '--help'):
        print(__doc__)
        return 0 if argv[:1] in (['-h'], ['--help']) else 64
    with open(argv[0], encoding='utf-8', errors='replace') as d, open(argv[1], encoding='utf-8', errors='replace') as h:
        merge_diff, history_log = d.read(), h.read()
    try:
        hits = analyse(merge_diff, history_log)
    except MergeConflict as e:
        print(f'{e}: resolve the merge, then rerun the steps on the resolved branch.')
        return 2
    report(hits)
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main())
