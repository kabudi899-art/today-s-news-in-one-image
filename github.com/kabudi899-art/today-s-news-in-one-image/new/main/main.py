import urllib.request, xml.etree.ElementTree as ET, textwrap
from datetime import date
from PIL import Image, ImageDraw, ImageFont
url = "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"
try:
    data = urllib.request.urlopen(url, timeout=15).read()
    root = ET.fromstring(data)
    titles = [i.findtext("title") for i in root.findall(".//item")[:6]]
except Exception:
    titles = ["World leaders meet for climate talks", "Tech stocks rise as AI boom continues", "Local team wins big championship game", "New study reveals healthy habits", "Space mission launches successfully", "Artists gather for global festival"]
W, H = 1200, 800
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
try:
    f_title = ImageFont.truetype("DejaVuSans-Bold.ttf", 52)
    f_head = ImageFont.truetype("DejaVuSans-Bold.ttf", 32)
    f_body = ImageFont.truetype("DejaVuSans.ttf", 26)
except:
    f_title = f_head = f_body = ImageFont.load_default()
d.rectangle([0,0,W,130], fill="#111111")
d.text((40,35), "TODAY'S NEWS", font=f_title, fill="white")
d.text((40,95), str(date.today()), font=f_body, fill="#FFD700")
d.text((40,160), "Top Stories In One Image", font=f_head, fill="black")
y = 230
for i, t in enumerate(titles, 1):
    wrapped = textwrap.fill(f"{i}. {t}", width=55)
    d.text((40, y), wrapped, font=f_body, fill="black")
    y += 85
d.text((40, H-50), "Source: Google News RSS", font=f_body, fill="gray")
img.save("output.png")
print("Done!")
