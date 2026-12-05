"""Turn a saved word diff into JSON rows of reader-facing copy changes.

Usage:
  git -C REPO diff -U4 --word-diff=porcelain BASE HEAD -- src content > diff.txt
  extract.py diff.txt [--areas areas.json] [--source-root REPO] > rows.json
Reads files only: the diff, the optional area map, and (for *.generated.* labels)
files under --source-root, which must have HEAD checked out. Runs no commands.
"""
import argparse, collections, json, pathlib, re, sys
ap = argparse.ArgumentParser()
ap.add_argument('diff', help='output of git diff -U4 --word-diff=porcelain')
ap.add_argument('--areas', help='JSON list of [path substring, area name]; first match wins, list order is page order')
ap.add_argument('--source-root', help='checkout of HEAD, used only to label rows from *.generated.* files')
args = ap.parse_args()
raw = pathlib.Path(args.diff).read_text()
A0,A1,D0,D1 = '\x01','\x02','\x03','\x04'
files=[]; cur=None; hunk=None; line=None
for l in raw.split('\n'):
    if l.startswith('diff --git'):
        cur={'path':l.split(' b/',1)[1],'hunks':[]}; files.append(cur); hunk=None; continue
    if cur is None or l.startswith(('index ','--- ','+++ ','new file','deleted file')): continue
    if l.startswith('@@'):
        hunk=[]; cur['hunks'].append((int(re.search(r'\+(\d+)',l).group(1)),hunk)); line=[]; continue
    if hunk is None: continue
    if l=='~':
        hunk.append(line); line=[]; continue
    if l[:1] in (' ','-','+'): line.append((l[0],l[1:]))
import difflib
TOK=re.compile(r"\w+|[^\w\s]|\s+")
def rediff(a,b):
    ta,tb=TOK.findall(a),TOK.findall(b); out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,ta,tb,autojunk=False).get_opcodes():
        if op=='equal': out.append((' ',''.join(ta[i1:i2])))
        else:
            if i2>i1: out.append(('-',''.join(ta[i1:i2])))
            if j2>j1: out.append(('+',''.join(tb[j1:j2])))
    return out
def respace(seg):
    # git's porcelain word diff drops the space at a boundary between context and a change
    out=[]
    for k,t in seg:
        if out and k!=out[-1][0] and not (out[-1][0]=='-' and k=='+') \
           and not out[-1][1][-1:].isspace() and not t[:1].isspace() and t[:1] not in ',.;:!?)':
            t=' '+t
        out.append((k,t))
    return out
def minimise(seg):
    seg=respace(seg)
    out=[]; i=0
    while i<len(seg):
        k,t=seg[i]
        if k=='-' and i+1<len(seg) and seg[i+1][0]=='+':
            a,b=t,seg[i+1][1]; p=0
            while p<min(len(a),len(b)) and a[p]==b[p]: p+=1
            s=0
            while s<min(len(a),len(b))-p and a[len(a)-1-s]==b[len(b)-1-s]: s+=1
            out+= rediff(a,b); i+=2; continue
        out.append((k,t)); i+=1
    return [(k,t) for k,t in out if t]
def norm(x): return re.sub(r'\{[A-Z_]+\.length\}','N',x.replace('&apos;',"'"))
def mark(seg): return norm(''.join(t if k==' ' else (A0+t+A1 if k=='+' else D0+t+D1) for k,t in seg))
plain=lambda s: re.sub('[\x01-\x04]','',s)
LIT=re.compile('"([^"]*)"|\'([^\']*)\'|`([^`]*)`')
ATTR=re.compile(r'\b(as|className|variant|href|id|key|type|role|target|rel|src|size|surface|kind|layout|state|step|index)=\s*\{?\s*$')
def literals(m):
    # match literals on the text with markers; quotes are never inside markers after minimising
    out=[]
    for mm in LIT.finditer(m):
        if mm.group(3) is not None: continue                 # backtick: class lists, not copy
        if ATTR.search(plain(m[:mm.start()])): continue      # JSX attribute value
        out.append(mm.group(1) if mm.group(1) is not None else mm.group(2))
    return out
def prose(m):
    p=plain(m).strip()
    if re.match(r'^[\])}]', p) or ' as const' in p: return False
    return bool(p) and not p.startswith('- ') and not re.search(r"""[<>{}=;]|^\*|^/[/*]|^[A-Za-z_]\w*\s*:\s*(?:['"`\[{(]|$)|^['"`]""", p)
AREA = [tuple(x) for x in json.load(open(args.areas))] if args.areas else []
def default_area(path):
    parts = path.split('/')
    name = parts[-2] if len(parts) > 1 else parts[0]
    return re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', name).replace('-', ' ')
def where(path):
    area=next((a for k,a in AREA if k in path), None) or default_area(path)
    stem=path.rsplit('/',1)[1].split('.')[0]
    if stem=='page': sec='Page title and hero'
    elif stem=='Header': sec='Navigation menu'
    elif 'generated' in path: sec='Worker details (generated from Worker contracts)'
    elif stem=='pages': sec='Page description (metadata)'
    elif path.startswith('content/'): sec='Post: '+stem.replace('-',' ')
    else:
        sec=re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])',' ',stem)
        for k,a in AREA:
            pre=re.sub(r'(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])',' ',k.rsplit('/',1)[-1])
            if pre and sec.startswith(pre+' '): sec=sec[len(pre)+1:]; break
        sec=sec[0].upper()+sec[1:].lower() if sec else stem
    return area,sec
def kinds(m):
    dels=re.findall('\x03(.*?)\x04',m); adds=re.findall('\x01(.*?)\x02',m); out=set()
    pairs=re.findall('\x03(.*?)\x04\x01(.*?)\x02',m)
    for a in adds:
        if a.strip()==',' and not any(a==y for _,y in pairs): out.add('Serial comma')
    for d in dels:
        if d=='.' and not any(d==x for x,_ in pairs): out.add('Full stop dropped')
    for x,y in pairs:
        out.add('Capitalisation' if x.lower()==y.lower() else 'Wording')
    other=[a for a in adds if a.strip()!=','] + [d for d in dels if d!='.']
    if other and not pairs: out.add('Wording')
    return sorted(out) or ['Wording']
def kind(m):
    dels=re.findall('\x03(.*?)\x04',m); adds=re.findall('\x01(.*?)\x02',m)
    if adds and not dels and all(a.strip()==',' for a in adds): return 'Serial comma'
    if dels and not adds and all(d=='.' for d in dels): return 'Full stop dropped'
    b=re.sub('\x01.*?\x02','',m); a=re.sub('\x03.*?\x04','',m)
    if plain(b).lower()==plain(a).lower(): return 'Capitalisation'
    if adds and all(x.strip()==',' for x in adds) and all(x.lower()==y.lower() for x,y in zip(dels,[])): return 'Serial comma'
    return 'Wording'
rows=[]
for f in files:
    area,sec=where(f['path'])
    src=None
    for start,h in f['hunks']:
        def side(seg, drop):
            return [(k,t) for k,t in seg if k!=drop]
        def keep_prose(seg):
            if not any(k=='-' for k,_ in seg) or not any(k=='+' for k,_ in seg): return seg
            d=plain(mark(side(seg,'+'))); a=plain(mark(side(seg,'-')))
            if prose(d) and not prose(a): return side(seg,'+')
            if prose(a) and not prose(d): return side(seg,'-')
            return seg
        lines=[mark(keep_prose(minimise(l))) for l in h]
        changed=[i for i,l in enumerate(lines) if re.search('[\x01\x03]',l)]
        used=set()
        for i in changed:
            if i in used: continue
            m=lines[i]
            if re.match(r'\s*(\*|/\*\*|//)',plain(m)): continue
            lits=literals(m)
            if lits and not prose(m):
                text=' '.join(lits)
                if not re.search('[\x01\x03]',text):
                    rest_a=re.sub('\x01.*?\x02','',m); rest_d=re.sub('\x03.*?\x04','',m)
                    if not plain(rest_a).strip(): text=A0+text+A1      # line is wholly added
                    elif not plain(rest_d).strip(): text=D0+text+D1    # line is wholly deleted
            elif prose(m):
                a=b=i
                while a-1>=0 and prose(lines[a-1]): a-=1
                while b+1<len(lines) and prose(lines[b+1]): b+=1
                used.update(range(a,b+1)); text=' '.join(x.strip() for x in lines[a:b+1])
            elif plain(m).strip().startswith('- '):
                text=m.strip()
            else:
                continue
            text=re.sub(r'^\s*-\s+','',text).replace('&apos;',"'")
            text=re.sub(r'\s+',' ',text).strip()
            if not re.search('[\x01\x03]',text): continue
            pt=plain(text)
            if re.search(r'\*/|/\*|(^|\s)\*(\s|$)|[a-z]\*\s', pt): continue          # code comment fragment
            words=pt.split()
            if words and sum(bool(re.fullmatch(r'[a-z0-9:\[\]\-./()%#]+', w) and re.search(r'[-:]', w)) for w in words) >= 0.6*len(words): continue  # class list
            before=re.sub('\x01(.*?)\x02',lambda mm:' ' if re.search(r'\s',mm.group(1)) else '',text).replace(D0,'').replace(D1,'')
            after=re.sub(r'\x03(.*?)\x04',lambda mm:'\x05'+mm.group(1)+'\x06',text)  # keep deletions as markers
            def segs(s):
                out=[]; 
                for part in re.split('(\x01.*?\x02|\x05.*?\x06)',s):
                    if not part: continue
                    if part[0]=='\x01': out.append(['add',part[1:-1]])
                    elif part[0]=='\x05': out.append(['del',part[1:-1]])
                    else: out.append(['same',part])
                return out
            where_sec=sec
            if 'generated' in f['path']:
                if src is None:
                    fp=pathlib.Path(args.source_root or '', f['path'])
                    src=fp.read_text().split('\n') if args.source_root and fp.is_file() else []
                n=start+i-1; wk=item=None
                for k in range(min(n,len(src)-1),-1,-1):
                    t=src[k]
                    if item is None and n-k<25:
                        mm=re.match(r"\s+name: '([^']+)'",t)
                        if mm: item=mm.group(1)
                    mm=re.match(r"  ([\w-]+): \{",t) or re.match(r"\s+slug: '([^']+)'",t)
                    if mm: wk=mm.group(1); break
                where_sec='Worker: '+(wk or '?')+(' · '+item if item and 'workers.generated' not in f['path'] else (' · store card' if 'workers.generated' in f['path'] else ''))
            rows.append({'area':area,'section':where_sec,'file':f['path'],'kinds':kinds(text),
                         'before':re.sub(r'\s+',' ',before).strip(),'after':segs(after)})
def coalesce(segs):
    out=[]; i=0
    while i<len(segs):
        if segs[i][0]=='same': out.append(segs[i]); i+=1; continue
        j=i; d=a=''
        while j<len(segs):
            k,t=segs[j]
            if k=='del': d+=t
            elif k=='add': a+=t
            elif t.strip()=='' and j+1<len(segs) and segs[j+1][0]!='same': d+=t; a+=t
            else: break
            j+=1
        if d: out.append(['del',d])
        if a: out.append(['add',a])
        i=j
    return out
for r in rows: r['after']=coalesce(r['after'])
def _n(x): return re.sub(r'[^\w]+',' ',x).strip().lower()
merged=set()
for bi,b in enumerate(rows):
    if b['before'].strip() or any(k=='del' or (k=='same' and t.strip()) for k,t in b['after']): continue
    btext=''.join(t for k,t in b['after'] if k=='add').strip()
    if len(_n(btext).split())<2: continue
    for ai,a in enumerate(rows):
        if ai==bi or ai in merged or a['file']!=b['file']: continue
        bw=collections.Counter(_n(btext).split())
        gone=collections.Counter(_n(' '.join(t for k,t in a['after'] if k=='del')).split())
        was=collections.Counter(_n(' '.join(t for k,t in a['after'] if k in ('same','del'))).split())
        if gone and not (bw-was) and sum((bw&gone).values())>=0.6*sum(bw.values()):
            a['after']+= [['break',''],['add',btext]]
            a['kinds']=sorted(set(a['kinds'])|{'Restructured'})
            merged.add(bi); break
rows=[r for i,r in enumerate(rows) if i not in merged]
order=[a for _,a in AREA]
rows.sort(key=lambda r: order.index(r['area']) if r['area'] in order else len(order))
json.dump(rows,sys.stdout,ensure_ascii=False,indent=0)
