"""Fill the before/after page template with extracted rows.

Usage: build.py ROWS_JSON OUT_HTML --title T --heading H --base-ref R --head-ref R
                --base SHA --head SHA --date D [--note TEXT ...]
Writes one self-contained HTML file. No network access; fonts load from Google Fonts when the page is opened.
"""
import argparse, html, json, pathlib
ap = argparse.ArgumentParser()
ap.add_argument('rows'); ap.add_argument('out')
for k in ('title', 'heading', 'base-ref', 'head-ref', 'base', 'head', 'date'):
    ap.add_argument('--' + k, required=True)
ap.add_argument('--note', action='append', default=[], help='extra footer paragraph, plain text')
a = ap.parse_args()
tpl = (pathlib.Path(__file__).parent.parent / 'assets' / 'template.html').read_text()
data = json.dumps(json.load(open(a.rows)), ensure_ascii=False).replace('</', '<\\/')
e = html.escape
out = (tpl.replace('__TITLE__', e(a.title)).replace('__HEADING__', e(a.heading))
          .replace('__HEADREF__', e(a.head_ref)).replace('__BASEREF__', e(a.base_ref))
          .replace('__HEAD__', e(a.head)).replace('__BASE__', e(a.base)).replace('__DATE__', e(a.date))
          .replace('__NOTES__', ''.join('      <p>' + e(n) + '</p>\n' for n in a.note))
          .replace('__DATA__', data))
pathlib.Path(a.out).write_text(out)
print(a.out)
