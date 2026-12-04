# usage: python make_portrait.py photo.jpg  -> assets/portrait.svg (ASCII-art portrait)
import sys
from PIL import Image, ImageOps
CH = " .:-=+*#%@"
W = 70
img = ImageOps.autocontrast(Image.open(sys.argv[1]).convert("L"))
H = int(img.height / img.width * W * 0.5)
img = img.resize((W, H))
rows = ["".join(CH[p * (len(CH) - 1) // 255] for p in img.getdata()[r * W:(r + 1) * W]) for r in range(H)]
fs, lh = 7, 8
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4.3:.0f}" height="{H*lh+20}" style="background:#0a0e14">',
       '<style>text{font-family:monospace;font-size:%dpx;fill:#e6edf3;white-space:pre}</style>' % fs]
for i, r in enumerate(rows):
    r = r.replace("&", "&amp;").replace("<", "&lt;")
    out.append(f'<text x="8" y="{10+i*lh}" xml:space="preserve">{r}</text>')
out.append("</svg>")
open("assets/portrait.svg", "w").write("\n".join(out))
print("done: assets/portrait.svg")
