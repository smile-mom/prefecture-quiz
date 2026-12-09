import os
from PIL import Image, ImageDraw

# 入力フォルダ(元画像)と出力フォルダ(修正後)
INPUT_DIR = "cleaned_maps"
OUTPUT_DIR = "pref_images_fixed"

# 左上の赤い四角を覆う範囲(x1, y1, x2, y2)。画像サイズは1200x1000を想定
BOX = (48, 149, 84, 186)

# 上下の黒い帯(上は0〜19行、下は980〜999行)も白く塗りつぶす
TOP_BAR = (0, 0, 1199, 19)
BOTTOM_BAR = (0, 980, 1199, 999)

os.makedirs(OUTPUT_DIR, exist_ok=True)

count = 0
for filename in sorted(os.listdir(INPUT_DIR)):
    if not filename.endswith(".png"):
        continue
    img = Image.open(os.path.join(INPUT_DIR, filename)).convert("RGBA")
    draw = ImageDraw.Draw(img)
    for area in (BOX, TOP_BAR, BOTTOM_BAR):
        draw.rectangle(area, fill=(255, 255, 255, 255))
    img.save(os.path.join(OUTPUT_DIR, filename))
    count += 1

print(f"{count}枚を {OUTPUT_DIR} に保存しました")