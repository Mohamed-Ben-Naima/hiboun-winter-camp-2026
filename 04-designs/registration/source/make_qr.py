"""The QR code for the registration form.

  python make_qr.py   -> qr-form.svg (used by the posters and the Reel) and qr-form.png (1140 px, to print anywhere)

Error correction Q (25 %), so it still scans when printed small or slightly damaged. Night on cream, 4-module margin.
"""
from pathlib import Path
import qrcode
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSeqvGUF8-jSKILEyUHz2Q5GE-tIob0drvqJNNzsG9LsQK7rUQ/viewform'
INK, PAPER = '#141833', '#FBF6EC'

def main():
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=4)
    q.add_data(FORM); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    runs = []
    for y, row in enumerate(m):
        x = 0
        while x < n:
            if row[x]:
                s = x
                while x < n and row[x]: x += 1
                runs.append(f'M{s},{y}h{x - s}v1h-{x - s}z')
            else: x += 1
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges">'
           f'<rect width="{n}" height="{n}" fill="{PAPER}"/><path d="{"".join(runs)}" fill="{INK}"/></svg>')
    (HERE / 'qr-form.svg').write_text(svg)
    px = 20; im = Image.new('RGB', (n * px, n * px), PAPER); d = ImageDraw.Draw(im)
    for y, row in enumerate(m):
        for x, v in enumerate(row):
            if v: d.rectangle([x * px, y * px, x * px + px - 1, y * px + px - 1], fill=INK)
    im.save(HERE / 'qr-form.png')
    print(f'qr-form.svg / qr-form.png: {n} modules')

if __name__ == '__main__':
    main()
