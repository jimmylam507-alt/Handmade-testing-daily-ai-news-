import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from google import genai

# 1. 您的推廣連結（取得 PartnerStack 等平台連結後可隨時替換此網址）
AFFILIATE_LINK = "https://your-affiliate-link.com"
AFFILIATE_TEXT = "🔥 點此免費試用本週最熱門 AI 自動化效率神器（專屬優惠）"

def fetch_trending_news():
    """自動從 HackerNews 抓取最新科技與 AI 熱門話題（完全免費免權限）"""
    url = "https://hnrss.org/newest?q=AI+OR+Crypto&count=5"
    req = urllib.request.urlopen(url)
    xml_data = req.read()
    root = ET.fromstring(xml_data)
    news_list = []
    for item in root.findall("./channel/item")[:5]:
        title = item.find("title").text
        link = item.find("link").text
        news_list.append(f"- {title} ({link})")
    return "\n".join(news_list)

def generate_money_making_article(news_summary):
    """呼叫 Gemini 自動撰寫繁體中文高轉化率文章"""
    # 這裡會自動讀取您剛才設定的 GitHub Secrets 金鑰
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    prompt = f"""
    你是一位專業的科技與財經主編。請根據以下今日全球最新資訊，撰寫一篇吸引人的繁體中文『AI 與科技創富日報』：
    {news_summary}
    
    要求：
    1. 使用清晰的 HTML 標籤排版（只需 <h2>, <p>, <ul>, <li> 內容，不需 <html> 外框）。
    2. 提煉出對普通人最有價值的 3 個重點與商業洞察。
    3. 在文章結尾自然地引導讀者點擊我們的推薦工具。
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text

def build_webpage(article_html):
    """自動合成完整網頁並嵌入自動賺錢按鈕"""
    today = datetime.now().strftime("%Y-%m-%d")
    html_template = f"""<!DOCTYPE html>
<html lang="zh-HK">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI 每日趨勢與工具情報 ({today})</title>
    <style>
        body {{ font-family: sans-serif; max-width: 720px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }}
        .cta-box {{ background: #f0f7ff; border: 2px solid #0066cc; padding: 20px; border-radius: 10px; text-align: center; margin-top: 30px; }}
        .cta-btn {{ display: inline-block; background: #0066cc; color: #fff; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold; }}
    </style>
</head>
<body>
    <h1>🚀 AI 與科技每日情報 ({today})</h1>
    {article_html}
    <div class="cta-box">
        <h3>💡 想用 AI 提升 10 倍工作效率？</h3>
        <a class="cta-btn" href="{AFFILIATE_LINK}" target="_blank">{AFFILIATE_TEXT}</a>
    </div>
</body>
</html>"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_template)

if __name__ == "__main__":
    news = fetch_trending_news()
    article = generate_money_making_article(news)
    build_webpage(article)
