from PIL import Image, ImageDraw
import random

random.seed(23)
for style in range(4):
    im = Image.new("RGB", (1024, 1024), "#a0a0a0")
    d = ImageDraw.Draw(im)
    for y in range(0, 1024, 64):
        for x in range(0, 1024, 32 if style < 2 else 64):
            val = random.randrange(145, 238)

            def r(a, b, c, e, v):
                d.rectangle(
                    (x + a, y + b, x + c, y + e),
                    fill=(v, v, v) if isinstance(v, int) else v,
                )

            if style < 2:
                r(0, 0, 31, 63, val)
                r(0, 0, 31, 10 if style else 5, 104)
                r(0, 11, 31, 12, 222)
                r(0, 13, 31, 15, 124)
                if random.random() < 0.28:
                    r(1, 14, 30, random.randrange(17, 49), min(val + 33, 255))
                if random.random() < 0.06:
                    r(1, 16, 30, 61, (255, 196, 120))
                r(0, 62, 31, 63, 86)
                r(0, 0, 1, 63, 116 if not style else 236)
            else:
                r(0, 0, 63, 63, random.randrange(215, 251))
                r(0, 62, 63, 63, 165)
                r(4, 11, 59, 50, 73)
                r(6, 14, 58, 48, (val // 2, val // 2 + 8, val // 2 + 15))
                r(32, 11, 34, 51, 194)
                if style == 2:
                    r(0, 37, 63, 53, 137)
                    for i in range(1, 64, 5):
                        r(i, 37, i + 1, 53, 198)
                    r(0, 52, 63, 57, 240)
                else:
                    r(0, 0, 12, 63, 211)
    im.save("Textures/facade%d.png" % style)
