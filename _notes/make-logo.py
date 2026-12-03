# 「morugon」「kasumi」の文字を Avenir Next Bold の形のまま SVG にする（Mac で実行）
#   python3 _notes/make-logo.py
# できるもの：_includes/logo-morugon.svg と _includes/logo-kasumi.svg（ページに埋め込んで使う。色は CSS の color に従う）
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

font = TTCollection('/System/Library/Fonts/Avenir Next.ttc').fonts[0]  # 0 = Avenir Next Bold
cmap = font.getBestCmap(); gs = font.getGlyphSet(); hmtx = font['hmtx']
kern = {}
if 'kern' in font:
    for t in font['kern'].kernTables:
        kern.update(t.kernTable)
os2 = font['OS/2']
top, bottom = os2.sTypoAscender, os2.sTypoDescender  # 全部の文字で同じ上下幅にそろえる

def make(text, path):
    pen = SVGPathPen(gs); x = 0; prev = None
    names = [cmap[ord(c)] for c in text]
    for n in names:
        if prev: x += kern.get((prev, n), 0)
        gs[n].draw(TransformPen(pen, (1, 0, 0, -1, x, top)))  # 上下を反転してSVGの向きに
        x += hmtx[n][0]; prev = n
    # 右端は最後の文字の余白を除く
    last = names[-1]; adv, lsb = hmtx[last]
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs); gs[last].draw(bp)
    width = x - adv + bp.bounds[2]
    firstlsb = hmtx[names[0]][1]
    h = top - bottom
    svg = (f'<svg class="logo-text" xmlns="http://www.w3.org/2000/svg" viewBox="{firstlsb} 0 {width - firstlsb} {h}" '
           f'role="img" aria-label="{text}"><title>{text}</title><path fill="currentColor" d="{pen.getCommands()}"/></svg>\n')
    open(path, 'w').write(svg)
    print(path, round((width - firstlsb) / h, 3))

make('morugon', '_includes/logo-morugon.svg')
make('kasumi', '_includes/logo-kasumi.svg')
