import random
import math
from PIL import Image, ImageDraw, ImageFilter
WIDTH = 1920
HEIGHT = 1080
seed = random.randint(1, 100000)
random.seed(seed)
print("Wallpaper seed:", seed)
image = Image.new("RGB", (WIDTH, HEIGHT))
draw = ImageDraw.Draw(image)
for y in range(HEIGHT):
    r = int(10 + y / HEIGHT * 15)
    g = int(18 + y / HEIGHT * 18)
    b = int(45 + y / HEIGHT * 50)
    draw.line((0, y, WIDTH, y), fill=(r, g, b))
glow = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
glow_draw = ImageDraw.Draw(glow)
glow_color = random.choice([
    (50, 100, 220, 65),
    (80, 60, 200, 65),
    (0, 150, 180, 65),
    (100, 70, 180, 65)
])
glow_draw.ellipse(
    (-200, 300, 2100, 1100),
    fill=glow_color
)
glow = glow.filter(ImageFilter.GaussianBlur(180))
image = Image.alpha_composite(image.convert("RGBA"), glow)
aurora = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
aurora_draw = ImageDraw.Draw(aurora)
colors = random.choice([
    [(0, 255, 130), (0, 200, 255), (150, 50, 255)],
    [(0, 255, 180), (80, 150, 255), (200, 100, 255)],
    [(100, 255, 80), (0, 220, 200), (100, 100, 255)],
    [(0, 200, 255), (100, 100, 255), (220, 80, 255)],
    [(50, 255, 150), (150, 255, 100), (0, 180, 255)]
])
for i in range(3):
    points = []
    base_y = random.randint(180, 430)
    amplitude = random.randint(60, 140)
    wavelength = random.randint(100, 220)
    second_wave = random.randint(20, 55)
    phase = random.uniform(0, 6.28)
    for x in range(0, WIDTH + 1, 5):
        y = base_y + math.sin(x / wavelength + phase) * amplitude
        y = y + math.sin(x / 65 + phase) * second_wave
        points.append((x, int(y)))
    color = colors[i]
    aurora_draw.line(
        points,
        fill=(*color, 35),
        width=random.randint(100, 150)
    )
    aurora_draw.line(
        points,
        fill=(*color, 75),
        width=random.randint(45, 70)
    )
    aurora_draw.line(
        points,
        fill=(*color, 130),
        width=random.randint(10, 20)
    )
aurora = aurora.filter(ImageFilter.GaussianBlur(35))
image = Image.alpha_composite(image, aurora)
draw = ImageDraw.Draw(image)
for i in range(450):
    x = random.randint(0, WIDTH)
    y = random.randint(0, 680)
    size = random.randint(1, 4)
    brightness = random.randint(130, 255)
    draw.ellipse(
        (x, y, x + size, y + size),
        fill=(brightness, brightness, brightness, 255)
    )
mountains = []
for x in range(0, WIDTH + 1, 100):
    y = random.randint(620, 850)
    mountains.append((x, y))
if mountains[-1][0] != WIDTH:
    mountains.append((WIDTH, random.randint(620, 850)))
mountains.append((WIDTH, HEIGHT))
mountains.append((0, HEIGHT))
draw.polygon(mountains, fill=(7, 12, 27, 255))
mountains = []
for x in range(0, WIDTH + 1, 100):
    y = random.randint(800, 960)
    mountains.append((x, y))
if mountains[-1][0] != WIDTH:
    mountains.append((WIDTH, random.randint(800, 960)))
mountains.append((WIDTH, HEIGHT))
mountains.append((0, HEIGHT))
draw.polygon(mountains, fill=(2, 5, 15, 255))
image = image.convert("RGB")
image.save("Aurora-" + str(seed) + ".png")
print("Wallpaper created successfully!")