"""Prompt: A friendly round robot wearing a chef hat and apron, proudly
pulling a golden loaf of bread from a glowing oven in a cozy kitchen,
flour dust in warm light, a bowl of dough and wheat stalks beside it.
Design intent: pure Pillow shapes/gradients, no assets, no text.
Warm amber kitchen against teal robot so subject reads instantly;
big simple silhouettes, deterministic output, 1024x1024 PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
img = Image.new("RGB", (W, H), (38, 24, 18))
d = ImageDraw.Draw(img, "RGBA")

# warm kitchen wall gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(86 + 60 * t), int(48 + 30 * t), int(30 + 12 * t)))
# window with morning light (left)
d.rounded_rectangle([70, 90, 360, 430], 28, fill=(255, 214, 140), outline=(90, 52, 30), width=14)
d.line([(215, 90), (215, 430)], fill=(90, 52, 30), width=10)
d.line([(70, 260), (360, 260)], fill=(90, 52, 30), width=10)
d.ellipse([110, 130, 200, 220], fill=(255, 240, 190))
# hanging pans / shelf (right)
d.rectangle([640, 150, 980, 172], fill=(90, 52, 30))
for cx, r, c in [(700, 42, (196, 90, 60)), (810, 36, (220, 160, 80)), (915, 46, (170, 70, 55))]:
    d.ellipse([cx - r, 185, cx + r, 185 + 2 * r], fill=c, outline=(70, 40, 25), width=6)
    d.rectangle([cx - 6, 172, cx + 6, 195], fill=(70, 40, 25))
# floor
d.rectangle([0, 820, W, H], fill=(64, 38, 24))
for x in range(-200, W, 170):
    d.line([(x, 820), (x + 90, H)], fill=(52, 30, 18), width=8)

# oven (right, glowing)
d.rounded_rectangle([590, 470, 970, 850], 36, fill=(52, 48, 58), outline=(30, 28, 36), width=8)
d.rounded_rectangle([640, 540, 920, 760], 26, fill=(255, 122, 26))
for i in range(26):  # inner glow bands
    d.rounded_rectangle([640 + i * 4, 540 + i * 3, 920 - i * 4, 760 - i * 3], 22,
                        outline=(255, 150 + i * 3, 40 + i * 5), width=5)
d.rectangle([640, 470, 920, 512], fill=(30, 28, 36))
for cx in (690, 780, 870):
    d.ellipse([cx - 22, 476, cx + 22, 520], fill=(200, 200, 210), outline=(20, 20, 26), width=5)
# bread loaf on tray sliding out of oven
d.rectangle([520, 700, 800, 724], fill=(120, 120, 132))
d.rounded_rectangle([545, 610, 790, 706], 48, fill=(222, 150, 62), outline=(160, 92, 30), width=7)
for sx in (600, 665, 730):  # scored slashes
    d.arc([sx - 34, 618, sx + 34, 680], 200, 340, fill=(255, 226, 170), width=11)
# steam curls
for sx in (610, 680, 745):
    pts = [(sx + 22 * ((i % 2) * 2 - 1), 590 - i * 26) for i in range(6)]
    d.line(pts, fill=(255, 244, 224, 200), width=10, joint="curve")

# robot body (left-center, teal)
d.rounded_rectangle([215, 470, 545, 830], 90, fill=(38, 166, 168), outline=(18, 96, 104), width=9)
# apron
d.polygon([(300, 560), (460, 560), (500, 800), (260, 800)], fill=(250, 244, 228), outline=(210, 196, 168))
d.rectangle([300, 560, 460, 600], fill=(238, 226, 200))
d.ellipse([352, 660, 408, 716], fill=(232, 120, 70))  # apron pocket badge (no text)
# belly light
d.ellipse([355, 500, 405, 550], fill=(255, 214, 90), outline=(18, 96, 104), width=6)
# arms: right arm holding tray, left arm waving
d.line([(520, 580), (640, 690)], fill=(38, 166, 168), width=58)
d.line([(520, 580), (640, 690)], fill=(18, 96, 104), width=58)
d.line([(520, 580), (640, 690)], fill=(38, 166, 168), width=44)
d.ellipse([612, 662, 676, 726], fill=(250, 244, 228), outline=(18, 96, 104), width=7)  # oven mitt
d.line([(245, 560), (130, 430)], fill=(18, 96, 104), width=58)
d.line([(245, 560), (130, 430)], fill=(38, 166, 168), width=44)
d.ellipse([92, 382, 168, 458], fill=(250, 244, 228), outline=(18, 96, 104), width=7)  # waving mitt
# legs / feet
d.rectangle([285, 820, 345, 890], fill=(18, 96, 104))
d.rectangle([420, 820, 480, 890], fill=(18, 96, 104))
d.rounded_rectangle([255, 882, 375, 922], 20, fill=(52, 48, 58))
d.rounded_rectangle([392, 882, 512, 922], 20, fill=(52, 48, 58))

# head
d.rounded_rectangle([225, 225, 535, 480], 95, fill=(64, 196, 198), outline=(18, 96, 104), width=9)
d.rounded_rectangle([268, 285, 492, 440], 70, fill=(24, 38, 52))  # face screen
d.ellipse([318, 335, 372, 395], fill=(140, 240, 235))  # eyes
d.ellipse([392, 335, 446, 395], fill=(140, 240, 235))
d.ellipse([338, 352, 356, 374], fill=(16, 40, 52))
d.ellipse([412, 352, 430, 374], fill=(16, 40, 52))
d.arc([340, 375, 425, 445], 15, 165, fill=(140, 240, 235), width=12)  # smile
d.ellipse([282, 392, 330, 424], fill=(255, 150, 130, 190))  # cheeks
d.ellipse([438, 392, 486, 424], fill=(255, 150, 130, 190))
# ears / antenna
d.rounded_rectangle([188, 330, 228, 410], 18, fill=(255, 180, 70), outline=(18, 96, 104), width=6)
d.rounded_rectangle([532, 330, 572, 410], 18, fill=(255, 180, 70), outline=(18, 96, 104), width=6)
# chef hat
d.rectangle([300, 185, 462, 245], fill=(252, 250, 244), outline=(214, 206, 190), width=6)
for cx, cy, r in [(310, 175, 62), (385, 140, 74), (458, 175, 62)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(252, 250, 244), outline=(214, 206, 190), width=6)
d.rectangle([300, 200, 462, 248], fill=(252, 250, 244))

# counter with dough bowl + wheat (front left)
d.rectangle([40, 760, 330, 800], fill=(110, 66, 38))
d.polygon([(80, 700), (300, 700), (262, 766), (118, 766)], fill=(196, 90, 60), outline=(140, 58, 36))
d.ellipse([105, 662, 275, 716], fill=(246, 226, 186), outline=(214, 186, 140), width=5)  # dough
for i, wx in enumerate((880, 920, 958)):  # wheat stalks right
    d.line([(wx, 850), (wx - 14, 700)], fill=(222, 178, 84), width=7)
    for j in range(5):
        yy = 700 + j * 26
        d.ellipse([wx - 34, yy, wx - 6, yy + 20], fill=(238, 196, 100))
        d.ellipse([wx - 8, yy, wx + 20, yy + 20], fill=(238, 196, 100))
# flour dust sparkles (fixed positions, deterministic)
for x, y, r in [(150, 520, 7), (560, 380, 6), (620, 300, 8), (480, 120, 6),
                (90, 640, 6), (700, 420, 6), (400, 880, 7), (940, 360, 6)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 205, 220))

img = img.filter(ImageFilter.GaussianBlur(0.6))
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
img.save(os.path.join(out, "entry.png"), optimize=True)
print("wrote entry.png", img.size)
