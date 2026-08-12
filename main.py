import qrcode
from PIL import Image
from urllib.parse import urlparse
import os

url = input("Enter URL: ").strip()

img = qrcode.make(url).convert("RGB")

if os.path.exists("logo.png"):
    logo = Image.open("logo.png").convert("RGBA")
    logo = logo.resize((60, 60))

    x = (img.width - logo.width) // 2
    y = (img.height - logo.height) // 2

    img.paste(logo, (x, y), logo)

parsed = urlparse(url)

domain = parsed.netloc or parsed.path
domain = domain.replace("www.", "").replace(".", "_")

filename = f"{domain}.png"

count = 1
while os.path.exists(filename):
    filename = f"{domain}_{count}.png"
    count += 1

img.save(filename)

print(f"QR Code saved as: {filename}")
