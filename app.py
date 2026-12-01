import os
from urllib.parse import urlparse
from flask import Flask, request, jsonify, render_template
import requests
from bs4 import BeautifulSoup

app=Flask(__name__)
ALLOWED={"novelquickapp.com","www.novelquickapp.com"}

def valid(url):
    try:
        p=urlparse(url)
        return p.scheme=="https" and p.hostname in ALLOWED
    except Exception:
        return False

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/inspect")
def inspect():
    url=((request.get_json(silent=True) or {}).get("url") or "").strip()
    if not valid(url):
        return jsonify(ok=False,error="novelquickapp.com Share Link ကိုသာ ထည့်ပါ။"),400
    try:
        r=requests.get(url,timeout=15,headers={"User-Agent":"Mozilla/5.0"})
        r.raise_for_status()
        s=BeautifulSoup(r.text,"html.parser")
        title=s.title.get_text(" ",strip=True) if s.title else "Hongguo Short Drama"
        d=s.find("meta",attrs={"name":"description"})
        im=s.find("meta",property="og:image")
        return jsonify(ok=True,title=title,description=d.get("content","") if d else "",
                       cover=im.get("content","") if im else "",
                       note="Public share metadata ကိုသာ ဖတ်ထားသည်။ Episode feed/MP4 stream ရရှိမှု မအတည်ပြုရသေးပါ။")
    except requests.RequestException:
        return jsonify(ok=False,error="Share Page ကို ဖတ်မရပါ။ Link ကို ပြန်စစ်ပါ။"),502

@app.get("/health")
def health():
    return jsonify(ok=True,service="Hongguo Downloader V2")

if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))
