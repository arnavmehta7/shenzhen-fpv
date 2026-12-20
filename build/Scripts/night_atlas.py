"""Procedural occupancy, mullion shadows and blinds for the Futian night pass."""

from PIL import Image, ImageDraw
import random, os

os.makedirs("Textures/Night", exist_ok=True)
rng = random.Random(171)
for j in range(6):
    im = Image.new("RGB", (2048, 2048), (0, 0, 0))
    draw = ImageDraw.Draw(im)
    for row in range(32):
        y = 64 * row
        power = rng.uniform(0.35, 1)
        vacancy = rng.uniform(0.05, 0.52) if j < 4 else rng.uniform(0.1, 0.38)
        warm = [(255, 189, 120), (244, 200, 160), (255, 224, 178), (255, 171, 93)]
        cold = [(129, 180, 219), (180, 210, 230), (209, 231, 255), (130, 166, 202)]
        primary = warm if rng.random() < (0.36 if j < 4 else 0.81) else cold
        x = 0
        while x < 2048:
            width = 32 if j < 4 else 64
            count = rng.randint(1, 5) if j < 4 else rng.randint(1, 2)
            on = rng.random() < vacancy
            col = rng.choice(primary)
            bright = power * rng.uniform(0.38, 1.25) if on else rng.uniform(0.012, 0.11)
            for k in range(count):
                m = bright * rng.uniform(0.68, 1.1)

                def c(f):
                    return tuple(min(255, int(i * f * m)) for i in col)

                def box(l, t, r, b, f):
                    draw.rectangle((x + l, y + t, x + r, y + b), c(f))

                o = 2 if j < 4 else rng.choice([7, 12])
                w = width - o
                box(o, 12, w, 53, 0.7)
                box(o, 13, w, 17, 1.15)
                box(o + 3, 18, w - 4, 20, 1.9)
                if rng.random() < 0.39:
                    box(o, 12, w, rng.randint(21, 46), 0.41)
                for r in range(3):
                    a = rng.randint(o, w - 6)
                    box(a, rng.randint(30, 50), a + 5, 53, 0.28)
                if j >= 4:
                    box(29, 12, 31, 53, 0.05)
                    box(43, 12, 45, 53, 0.07)
                if rng.random() < 0.27:
                    box(o, 13, o + 4, 53, 0.15)
                x += width
    im.save("Textures/Night/Occupancy_%d.png" % j)
