# トップのシェア画像（assets/images/ogp.jpg、1200×630）を作る（Mac で実行）
#   python3 _notes/make-ogp.py
# 上に写真（assets/images/home-hero.jpg＝トップの大きな写真）、下の白い所に「morugon」とキャッチコピー。
# 写真を変えたいときは home-hero.jpg を差し替えてからこれを動かす。キャッチは _config.yml の description。
import re
from PIL import Image, ImageDraw, ImageFont

W, H, PHOTO_H = 1200, 630, 400
PHOTO = 'assets/images/home-hero.jpg'
PHOTO_CENTER_Y = 0.55  # 写真のどの高さを中心に切り取るか（0＝上、1＝下）

desc = ''
for line in open('_config.yml', encoding='utf-8'):
    m = re.match(r'description:\s*(.+)', line)
    if m:
        desc = m.group(1).strip().strip('"')
        break

img = Image.new('RGB', (W, H), 'white')

# 写真：横幅1200に合わせて縮め、高さ400に切り取る
p = Image.open(PHOTO).convert('RGB')
scale = W / p.width
p = p.resize((W, round(p.height * scale)), Image.LANCZOS)
top = round((p.height - PHOTO_H) * PHOTO_CENTER_Y)
img.paste(p.crop((0, top, W, top + PHOTO_H)), (0, 0))

d = ImageDraw.Draw(img)
logo = ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc', 92, index=0)  # 0 = Avenir Next Bold
catch = ImageFont.truetype('/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc', 28)

d.text((W / 2, 472), 'morugon', font=logo, fill='#333333', anchor='mm')
d.text((W / 2, 560), desc, font=catch, fill='#888888', anchor='mm')

img.save('assets/images/ogp.jpg', quality=88)
print('assets/images/ogp.jpg', desc)
