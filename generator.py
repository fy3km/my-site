# Python 3 | file: generator.py | amazon.sa affiliate automation

import os
import subprocess

AFFILIATE_ID = "amazon01a857-21"
BASE_URL = "https://www.amazon.sa/dp"

products = [
    {"name": "سماعات Samsung Galaxy Buds2", "asin": "B09DKXCB5N", "desc": "سماعات لاسلكية بجودة صوت رائعة"},
    {"name": "باور بانك Anker 20000", "asin": "B07S829LBX", "desc": "شحن سريع وبطارية ضخمة"},
    {"name": "ماوس Logitech اللاسلكي", "asin": "B07W6JG6Z7", "desc": "دقة عالية وراحة في الاستخدام"},
    {"name": "كيبورد Redragon ميكانيكي", "asin": "B016MAK38U", "desc": "أفضل كيبورد للجيمينج"},
    {"name": "كاميرا ويب Logitech C920", "asin": "B006JH8T3S", "desc": "جودة HD للمكالمات والتسجيل"},
]

def make_link(asin):
    return f"{BASE_URL}/{asin}?tag={AFFILIATE_ID}"

def make_page(product):
    name = product["name"]
    desc = product["desc"]
    link = make_link(product["asin"])
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <title>{name} - أفضل سعر</title>
  <style>
    body {{ font-family: Arial; max-width: 800px; margin: auto; padding: 20px; }}
    .btn {{ background: #ff9900; color: white; padding: 15px 30px;
            text-decoration: none; border-radius: 5px; font-size: 18px; }}
    h1 {{ color: #232f3e; }}
  </style>
</head>
<body>
  <h1>{name}</h1>
  <p>{desc}</p>
  <br>
  <a class="btn" href="{link}" target="_blank">🛒 اشتري من أمازون</a>
</body>
</html>"""

os.makedirs("products", exist_ok=True)

for p in products:
    filename = f"products/{p['asin']}.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(make_page(p))
    print(f"✓ {p['name']}")

print("\nكل الصفحات جاهزة — نرفعها على GitHub")

os.system("git add .")
os.system('git commit -m "add product pages"')
os.system("git push")
print("✓ رُفع الموقع")
