"""
make-favicons.py

Generate a complete favicon package from cozyfoot-logo.png:
- favicon.ico (16+32+48 multi-size) - browser tabs, Google Search
- favicon-16x16.png, favicon-32x32.png - browser tabs
- apple-touch-icon.png (180x180) - iOS bookmarks
- android-chrome-192x192.png, android-chrome-512x512.png - Android
- icon-1024.png (high-res master for future use)

Two-tier design:
- Small sizes (16, 32, 48) = just the cloud+foot icon on cream circle
- Large sizes (180+) = full logo with "CozyFoot Cotton Slippers" text
"""
from PIL import Image, ImageDraw, ImageFont
import os

# Brand colors (from the existing logo / site)
PINE       = (31, 72, 66)        # --c-pine  #1F4842
CORAL      = (232, 69, 69)       # --c-coral #E84545
CREAM      = (250, 246, 240)     # --c-cream #FAF6F0
DARK_BROWN = (61, 43, 31)        # approx
PEACH      = (233, 125, 90)      # cloud color from logo

LOGO_SOURCE = r'D:\AI建站\goodshoe-b2b\assets\images\brand\cozyfoot-logo.png'
OUT_DIR     = r'D:\AI建站\goodshoe-b2b\assets\images\brand'
ROOT_OUT    = r'D:\AI建站\goodshoe-b2b'

os.makedirs(OUT_DIR, exist_ok=True)

# === Load source logo ===
src = Image.open(LOGO_SOURCE).convert('RGBA')
src_w, src_h = src.size
print(f'Source logo: {src_w}x{src_h}')

# === Find the cream circle (icon area) bounds ===
# The icon (cloud+foot+cream circle) is in the top portion of the image
# Let's find it by detecting non-cream pixels in the top half

# Heuristic: icon area is roughly the top 55% of the image (before the text)
# Looking at the source, the icon circle + cloud + foot occupies top ~55%
# Text "CozyFoot" + "COTTON SLIPPERS" occupy the rest

# Let's find the icon area more precisely by looking for where the cream circle ends
# Use vertical scan to find where cream-on-cream becomes text
arr = src.load()
# Scan vertically: find the topmost and bottommost rows that contain non-cream pixels
# (the cream background of the icon is similar to overall image background)
# Actually, the entire logo has a cream background, so this is tricky.
# Better: just use top 55% as icon area based on visual inspection

# From the logo: icon area = top 60% of image
icon_top = 0
icon_bottom = int(src_h * 0.58)
icon_left = int(src_w * 0.10)  # some padding
icon_right = int(src_w * 0.90)

# Crop icon (full width of circle + cloud + foot)
icon_crop = src.crop((icon_left, icon_top, icon_right, icon_bottom))
print(f'Icon crop: {icon_crop.size}')

# Make icon square (take a square crop centered)
icon_size_src = icon_crop.size
side = min(icon_size_src)
# Center the crop
cx = (icon_left + icon_right) // 2
cy = (icon_top + icon_bottom) // 2
icon_square = src.crop((cx - side//2, cy - side//2, cx + side//2, cy + side//2))
print(f'Icon square: {icon_square.size}')

# Save the icon square for inspection
icon_square.save(os.path.join(OUT_DIR, 'icon-source-square.png'))

# === Generate favicon.ico with multiple sizes ===
ico_sizes = [(16, 16), (32, 32), (48, 48)]
ico_images = []
for size in ico_sizes:
    resized = icon_square.resize(size, Image.LANCZOS)
    ico_images.append(resized)

# Save as multi-size ICO
ico_path = os.path.join(ROOT_OUT, 'favicon.ico')
ico_images[0].save(ico_path, format='ICO', sizes=ico_sizes, append_images=ico_images[1:])
print(f'Saved: {ico_path} (multi-size 16+32+48)')

# === Generate individual PNG sizes ===
for size in [(16, 16), (32, 32), (48, 48)]:
    img = icon_square.resize(size, Image.LANCZOS)
    out = os.path.join(OUT_DIR, f'favicon-{size[0]}x{size[1]}.png')
    img.save(out, 'PNG')
    print(f'Saved: {out}')

# === Apple touch icon (180x180) - full logo with text ===
apple = src.resize((180, 180), Image.LANCZOS)
apple_path = os.path.join(OUT_DIR, 'apple-touch-icon.png')
apple.save(apple_path, 'PNG')
print(f'Saved: {apple_path} (180x180 full logo)')

# === Android Chrome icons ===
for size in [(192, 192), (512, 512)]:
    img = src.resize(size, Image.LANCZOS)
    out = os.path.join(OUT_DIR, f'android-chrome-{size[0]}x{size[1]}.png')
    img.save(out, 'PNG')
    print(f'Saved: {out}')

# === Master 1024x1024 ===
master = src.resize((1024, 1024), Image.LANCZOS)
master_path = os.path.join(OUT_DIR, 'icon-1024.png')
master.save(master_path, 'PNG')
print(f'Saved: {master_path}')

# === Preview: 64x64 of the icon (to show user what favicon will look like) ===
preview = icon_square.resize((64, 64), Image.LANCZOS)
preview.save(os.path.join(OUT_DIR, 'icon-preview-64.png'))
print(f'Saved preview: {os.path.join(OUT_DIR, "icon-preview-64.png")}')

print()
print('=' * 60)
print('FAVICON PACKAGE GENERATED')
print('=' * 60)
print('Site root:  favicon.ico (Google Search reads this)')
print('Apple:      apple-touch-icon.png (iOS bookmarks)')
print('Android:    android-chrome-192x192.png, android-chrome-512x512.png')
print('Standard:   favicon-16x16.png, favicon-32x32.png, favicon-48x48.png')
