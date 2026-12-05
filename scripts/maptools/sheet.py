import sys
from pathlib import Path
from PIL import Image, ImageDraw
out, cols, scale = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
ims = [Image.open(f).convert('RGB') for f in files]
w, h = 240 * scale, 160 * scale
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (w + 6), rows * (h + 18)), '#111'); d = ImageDraw.Draw(sheet)
for i, (f, im) in enumerate(zip(files, ims)):
    r, c = divmod(i, cols); x, y = c * (w + 6), r * (h + 18)
    sheet.paste(im.resize((w, h), Image.NEAREST), (x, y + 16)); d.text((x + 2, y + 2), Path(f).stem, fill='yellow')
sheet.save(out)
