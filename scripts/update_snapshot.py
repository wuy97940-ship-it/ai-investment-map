# -*- coding: utf-8 -*-
"""AI 投资地图 · 星标快照更新脚本。

只访问 api.github.com（https + 域名白名单 + 解析 IP 边界校验 + 禁重定向）。
用法:
    python -X utf8 update_snapshot.py
可选环境变量:
    GITHUB_TOKEN  提升 API 限流配额（匿名 60 次/小时，带 token 5000 次/小时）
输出:
    data/snapshot-<YYYY-MM-DD>.json  当日快照
    data/history.csv                 历史追加 (date,full_name,stars)
"""
import csv
import datetime
import ipaddress
import json
import os
import socket
import time
from pathlib import Path
from urllib.parse import urlparse

import requests

HOST = "api.github.com"
BASE_URL = "https://api.github.com"
REPOS = [
    "obra/superpowers",
    "firecrawl/firecrawl",
    "toeverything/AFFiNE",
    "mvanhorn/last30days-skill",
    "cathrynlavery/diagram-design",
    "jingyaogong/minimind",
    "HKUDS/CLI-Anything",
    "sansan0/TrendRadar",
    "elementalsouls/Claude-BugHunter",
    "newsnext/newsnow",
    "cursor/plugins",
]
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = "ai-investment-map-snapshot/1.0"


def guard(url):
    """SSRF 防护：仅允许 https + api.github.com，解析 IP 必须为公网。"""
    p = urlparse(url)
    if p.scheme != "https" or p.hostname != HOST:
        raise ValueError("blocked: non-allowlisted host")
    for info in socket.getaddrinfo(HOST, 443, proto=socket.IPPROTO_TCP):
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            raise ValueError("blocked: resolved private address")
    return True


def fetch_one(repo, headers):
    url = BASE_URL + "/repos/" + repo
    guard(url)
    r = requests.get(url, headers=headers, timeout=20, allow_redirects=False)
    r.raise_for_status()
    j = r.json()
    return {"full_name": j["full_name"], "stars": j["stargazers_count"], "created_at": j["created_at"][:10]}


def months_since(created):
    c = datetime.date.fromisoformat(created)
    now = datetime.date.today()
    return max((now - c).days / 30.44, 1.0)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token

    today = datetime.date.today().isoformat()
    rows = []
    for repo in REPOS:
        try:
            rows.append(fetch_one(repo, headers))
            print("[ok]", repo)
        except Exception as e:
            print("[fail]", repo, str(e)[:80])
        time.sleep(0.5)

    snapshot = {"date": today, "source": BASE_URL + "/repos/{owner}/{repo}",
                "note": "月均星标 = stars / 创建至快照日自然月数，仅衡量热度动能。",
                "repos": [
                    {**r, "months": round(months_since(r["created_at"]), 1),
                     "stars_per_month": int(r["stars"] / months_since(r["created_at"]))}
                    for r in rows
                ]}
    snapshot["repos"].sort(key=lambda x: -x["stars_per_month"])

    DATA.mkdir(exist_ok=True)
    (DATA / ("snapshot-" + today + ".json")).write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=1), encoding="utf-8")
    (DATA / "latest.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=1), encoding="utf-8")

    history = DATA / "history.csv"
    is_new = not history.exists()
    with history.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if is_new:
            w.writerow(["date", "full_name", "stars"])
        for r in rows:
            w.writerow([today, r["full_name"], r["stars"]])
    print("saved ->", DATA / ("snapshot-" + today + ".json"), f"({len(rows)}/{len(REPOS)} repos)")


if __name__ == "__main__":
    main()
