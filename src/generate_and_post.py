import os
import random
import textwrap
import urllib.request
import urllib.error
import json
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

BRAND = os.getenv("BRAND_NAME", "WinsomePay")
TAGLINE = os.getenv("BRAND_TAGLINE", "USDT information & transaction awareness")
FOOTER = os.getenv(
    "POST_FOOTER",
    "Digital assets involve risk. Check applicable laws and official information."
)
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise RuntimeError(
        "Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID. "
        "Add both under GitHub Settings > Secrets and variables > Actions."
    )

POSTS = [
    {
        "title": "USDT क्या है?",
        "body": "USDT एक digital token है जिसे अमेरिकी डॉलर के मूल्य से जुड़ा रखने के लिए बनाया गया है।",
        "note": "इसका मूल्य हमेशा बिल्कुल $1 रहने की गारंटी नहीं है।",
        "tag": "BASIC KNOWLEDGE",
    },
    {
        "title": "Transaction से पहले जाँचें",
        "body": "Amount, recipient wallet address और चुने गए network को ध्यान से verify करें।",
        "note": "गलत पते या network पर भेजे गए assets वापस पाना मुश्किल हो सकता है।",
        "tag": "TRANSACTION SAFETY",
    },
    {
        "title": "हर Network एक जैसा नहीं",
        "body": "USDT कई blockchain networks पर उपलब्ध हो सकता है।",
        "note": "भेजने और पाने वाले wallet पर compatible network की पुष्टि करें।",
        "tag": "NETWORK AWARENESS",
    },
    {
        "title": "Fees को समझें",
        "body": "Network fees और service charges अलग-अलग हो सकते हैं।",
        "note": "Confirm करने से पहले लागू charges और final amount देखें।",
        "tag": "FEE AWARENESS",
    },
    {
        "title": "Stablecoin का मतलब Risk-Free नहीं",
        "body": "Digital assets में technology, issuer, liquidity और regulatory risks हो सकते हैं।",
        "note": "किसी भी निर्णय से पहले जोखिम और आधिकारिक जानकारी समझें।",
        "tag": "RISK AWARENESS",
    },
    {
        "title": "Wallet सुरक्षा का ध्यान रखें",
        "body": "Password, OTP और recovery phrase किसी के साथ साझा न करें।",
        "note": "अनजान links, messages और impersonation attempts से सावधान रहें।",
        "tag": "WALLET SECURITY",
    },
    {
        "title": "Final Amount जाँचें",
        "body": "Quoted rate, fees और मिलने वाली final amount को confirm करें।",
        "note": "Rates और terms समय व provider के अनुसार बदल सकते हैं।",
        "tag": "BEFORE YOU CONFIRM",
    },
    {
        "title": "पहले जानकारी, फिर निर्णय",
        "body": "Provider की terms, applicable rules और transaction details पढ़ें।",
        "note": "केवल आधिकारिक और सत्यापित जानकारी पर भरोसा करें।",
        "tag": "STAY INFORMED",
    },
]

W, H = 1080, 1350
BG1 = (3, 25, 27)
BG2 = (5, 62, 53)
MINT = (35, 232, 184)
GOLD = (246, 202, 105)
WHITE = (248, 250, 247)
MUTED = (198, 225, 216)

def find_font(size, bold=False):
    candidates = []
    if bold:
        candidates += [
            "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",
            "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    else:
        candidates += [
            "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf",
            "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def gradient_background():
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        c = tuple(int(BG1[i] * (1-t) + BG2[i] * t) for i in range(3))
        for x in range(W):
            px[x, y] = c
    return im

def wrap_by_width(draw, text, font, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if draw.textbbox((0, 0), candidate, font=font)[2] <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def draw_wrapped(draw, text, xy, font, fill, max_width, line_gap=18, max_lines=4):
    x, y = xy
    lines = wrap_by_width(draw, text, font, max_width)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + line_gap
    return y

def make_poster(post):
    im = gradient_background()
    d = ImageDraw.Draw(im, "RGBA")

    # Abstract decorative rings and particles
    d.ellipse((690, 180, 1190, 680), outline=(35, 232, 184, 65), width=5)
    d.ellipse((760, 250, 1120, 610), outline=(246, 202, 105, 55), width=3)
    d.ellipse((850, 340, 1030, 520), fill=(35, 232, 184, 20), outline=(35, 232, 184, 110), width=4)
    for _ in range(55):
        x, y = random.randint(55, W-55), random.randint(190, 730)
        r = random.randint(2, 5)
        d.ellipse((x-r, y-r, x+r, y+r), fill=(180, 255, 235, random.randint(35, 115)))

    # Outer frame and header
    d.rounded_rectangle((34, 34, 1046, 1316), radius=42, outline=(35, 232, 184, 210), width=4)
    d.text((76, 78), BRAND, font=find_font(62, True), fill=WHITE)
    d.text((80, 155), TAGLINE, font=find_font(24, True), fill=GOLD)
    d.rounded_rectangle((76, 207, 1004, 214), radius=4, fill=GOLD)

    # Topic chip
    d.rounded_rectangle((76, 770, 410, 824), radius=25, fill=(8, 91, 75, 255), outline=(35,232,184,180), width=2)
    d.text((100, 783), post["tag"], font=find_font(21, True), fill=MINT)

    # Content panel
    d.rounded_rectangle((64, 850, 1016, 1160), radius=32, fill=(1, 22, 23, 235), outline=(35,232,184,190), width=3)
    y = 890
    y = draw_wrapped(d, post["title"], (105, y), find_font(54, True), GOLD, 850, 10, 2)
    y += 20
    y = draw_wrapped(d, post["body"], (105, y), find_font(32), WHITE, 850, 15, 3)
    y += 12
    draw_wrapped(d, post["note"], (105, y), find_font(24), MUTED, 850, 10, 2)

    # Footer strip
    d.rounded_rectangle((64, 1185, 1016, 1285), radius=22, fill=(7, 54, 46, 255), outline=GOLD, width=2)
    draw_wrapped(d, "EDUCATIONAL INFORMATION ONLY", (92, 1200), find_font(19, True), GOLD, 890, 4, 1)
    draw_wrapped(d, FOOTER, (92, 1232), find_font(17), WHITE, 890, 4, 2)

    stamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
    path = OUT / f"winsomepay-usdt-{stamp}.jpg"
    im.save(path, "JPEG", quality=94, optimize=True)
    return path

def send_to_telegram(image_path, post):
    caption = (
        f"{BRAND}\n"
        f"{post['title']}\n\n"
        f"{post['body']}\n\n"
        f"{post['note']}\n\n"
        f"{FOOTER}"
    )
    boundary = "----WinsomePayBoundary7MA4YWxk"
    fields = {"chat_id": CHAT_ID, "caption": caption[:1024]}
    body = bytearray()
    for key, value in fields.items():
        body.extend(f"--{boundary}\r\n".encode())
        body.extend(f'Content-Disposition: form-data; name="{key}"\r\n\r\n'.encode())
        body.extend(str(value).encode("utf-8"))
        body.extend(b"\r\n")

    body.extend(f"--{boundary}\r\n".encode())
    body.extend(
        f'Content-Disposition: form-data; name="photo"; filename="{image_path.name}"\r\n'.encode()
    )
    body.extend(b"Content-Type: image/jpeg\r\n\r\n")
    body.extend(image_path.read_bytes())
    body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    req = urllib.request.Request(
        url,
        data=bytes(body),
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Telegram API error {exc.code}: {detail}") from exc

    if not result.get("ok"):
        raise RuntimeError(f"Telegram publishing failed: {result}")
    print(f"Published Telegram message ID: {result.get('result', {}).get('message_id')}")

def main():
    post = random.choice(POSTS)
    print(f"Selected topic: {post['title']}")
    poster = make_poster(post)
    print(f"Poster created: {poster}")
    send_to_telegram(poster, post)

if __name__ == "__main__":
    main()
