"""Tests for regression_check.py. Pure Python: each fixture holds the merge.diff and history.log that
the SKILL.md steps saved for one scenario, built as a real repository, stored as merge-diff.txt and
history-log.txt.

Run: python3 -m unittest discover -s tests -q
"""
import io
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
import regression_check as rc  # noqa: E402

HEADING = '#### `voteAction(opts)` -> `Promise<1>`'
UNION = '#### `voteAction(opts)` -> `Promise<1 | object>`'
THROW = 'A voter the rule refuses throws `ERR_KERNEL_ACTION_FORBIDDEN`.'
NEW_FACT = 'The section intro states the error rule once for every method.'
REVERT_COMMIT = 'release: keeps Promise<1>, state the rule once'


def fixture(name):
    d = HERE / 'fixtures' / name
    return (d / 'merge-diff.txt').read_text(), (d / 'history-log.txt').read_text()


def lines(hits, kind):
    return {h.line for h in hits if h.kind == kind}


class AnalyseTest(unittest.TestCase):
    def test_reverted_line_returns_without_conflict(self):
        hits = rc.analyse(*fixture('readded'))
        self.assertIn(UNION, lines(hits, rc.READDED))
        self.assertTrue(any(REVERT_COMMIT in c for h in hits if h.line == UNION for c in h.commits))

    def test_take_both_resolution_returns_removed_sentence(self):
        self.assertIn(THROW, lines(rc.analyse(*fixture('take_both')), rc.READDED))

    def test_sentence_moved_by_the_branch_returns(self):
        self.assertIn(THROW, lines(rc.analyse(*fixture('moved')), rc.READDED))

    def test_line_release_added_then_dropped(self):
        self.assertIn(NEW_FACT, lines(rc.analyse(*fixture('dropped')), rc.DROPPED))

    def test_merged_pr_brought_back_a_reverted_line(self):
        self.assertIn(UNION, lines(rc.analyse(*fixture('merged_pr')), rc.READDED))

    def test_unrelated_branch_change_is_clean(self):
        self.assertEqual(rc.analyse(*fixture('clean')), [])

    def test_conflicted_merge_is_refused(self):
        with self.assertRaises(rc.MergeConflict):
            rc.analyse(*fixture('conflict'))

    def test_short_lines_are_ignored(self):
        self.assertTrue(rc.trivial('```'))
        self.assertTrue(rc.trivial('</Step>'))
        self.assertFalse(rc.trivial(UNION))

    def test_history_keys_lines_by_file(self):
        diff = 'diff --git a/a.md b/a.md\n+A line long enough to count, in a.md.\n'
        log = ('@@COMMIT abc1234 drop it\ndiff --git a/b.md b/b.md\n-A line long enough to count, in a.md.\n')
        self.assertEqual(rc.analyse(diff, log), [], 'a removal in another file is not a hit')


class MainTest(unittest.TestCase):
    def run_main(self, name):
        d = HERE / 'fixtures' / name
        out, sys.stdout = sys.stdout, io.StringIO()
        try:
            code = rc.main([str(d / 'merge-diff.txt'), str(d / 'history-log.txt')])
            text = sys.stdout.getvalue()
        finally:
            sys.stdout = out
        return code, text

    def test_exit_codes(self):
        self.assertEqual(self.run_main('clean')[0], 0)
        self.assertEqual(self.run_main('readded')[0], 1)
        self.assertEqual(self.run_main('conflict')[0], 2)

    def test_report_names_the_target_commit(self):
        self.assertIn(REVERT_COMMIT, self.run_main('readded')[1])

    def test_wrong_arguments_print_usage(self):
        out, sys.stdout = sys.stdout, io.StringIO()
        try:
            self.assertEqual(rc.main([]), 64)
        finally:
            sys.stdout = out


if __name__ == '__main__':
    unittest.main()
