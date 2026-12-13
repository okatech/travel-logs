"""旅ページを開くQRコード（SVG）を作る。 使い方: python3 qr/make_qr.py ishigaki
必要なもの: pip install segno"""
import sys, segno

BASE = 'https://okatech.github.io/travel-logs/'
for d in sys.argv[1:]:
    q = segno.make_qr(BASE + d + '/', error='l', boost_error=False)
    size = q.symbol_size(border=0)[0]
    path = []
    for y, row in enumerate(q.matrix):          # 横に続く黒マスを1本の長方形にまとめる
        x = 0
        while x < size:
            if row[x]:
                n = 1
                while x + n < size and row[x + n]: n += 1
                path.append(f'M{x} {y}h{n}v1h-{n}z')
                x += n
            else:
                x += 1
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
           f'shape-rendering="crispEdges"><path fill="#1F1E1B" d="{"".join(path)}"/></svg>\n')
    open(f'qr/{d}.svg', 'w').write(svg)
    print(d, q.designator, len(svg), 'bytes')
