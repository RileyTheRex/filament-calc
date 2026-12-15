"""Generate icon.ico (gold spool on black). Run once: python make_icon.py"""
from PIL import Image, ImageDraw

S = 256
im = Image.new("RGBA", (S, S), (11, 11, 11, 255))
d = ImageDraw.Draw(im)
gold = (212, 175, 55, 255)
d.ellipse((20, 20, 236, 236), fill=gold)
d.ellipse((60, 60, 196, 196), fill=(11, 11, 11, 255))
d.ellipse((100, 100, 156, 156), fill=gold)
for a in range(3):  # filament strands
    d.arc((60 + a * 10, 60 + a * 10, 196 - a * 10, 196 - a * 10), 200, 340, fill=gold, width=3)
im.save("icon.ico", sizes=[(256, 256), (64, 64), (32, 32), (16, 16)])
