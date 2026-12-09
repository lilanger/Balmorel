"""Parse wide fixed-width GAMS TABLE blocks (2-D or year-prefixed 3-D) into dicts."""
import re
TOK=re.compile(r'\S+')
def _header(line):
    return [(m.start(), m.end(), m.group()) for m in TOK.finditer(line) if m.group()!='+']
def _col(hdr, s, e):
    best=None; bo=0
    for hs,he,name in hdr:
        o=min(e,he)-max(s,hs)
        if o>bo: bo,best=o,name
    if best is None:  # no overlap: nearest by right edge
        best=min(hdr,key=lambda h:abs(h[1]-e))[2]
    return best
def parse_lines(lines, yearcol):
    """lines: the body lines of one TABLE (between TABLE and ';')."""
    out={}; hdr=None
    for ln in lines:
        s=ln.rstrip()
        if not s.strip() or s.lstrip().startswith('*'): continue
        toks=[(m.start(),m.end(),m.group()) for m in TOK.finditer(s)]
        first=toks[0][2]
        isrow = (yearcol and re.fullmatch(r'(19|20)\d\d',first)) or (not yearcol and s[0]!=' ' and s[0]!='+' and len(toks)>1 and re.match(r'^-?[\d.eE+-]+$',toks[1][2]) is not None)
        if not isrow:
            hdr=_header(s); continue
        if yearcol:
            y=first; rest=[t for t in toks[1:] if t[2]!='.']
            row=rest[0][2]; vals=rest[1:]
        else:
            y=None; row=first; vals=toks[1:]
        for a,b,v in vals:
            c=_col(hdr,a,b)
            key=(y,row,c) if yearcol else (row,c)
            out[key]=float(v)
    return out
def blocks(text):
    """yield (start_line_idx, end_line_idx, body_lines) for each TABLE ... ; block"""
    L=text.splitlines(); i=0
    while i<len(L):
        if L[i].startswith('TABLE'):
            j=i+1
            while j<len(L) and not L[j].strip().startswith(';'): j+=1
            yield i,j,L[i+1:j]; i=j
        i+=1
