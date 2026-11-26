@echo off
rem AI Investment Map daily snapshot + push (local scheduler entry)
cd /d D:\zcode\ai_investment_map
set https_proxy=http://127.0.0.1:7897
set http_proxy=http://127.0.0.1:7897
python -X utf8 scripts\update_snapshot.py
git add data
git diff --cached --quiet || git commit -m "snapshot auto %date%"
git push origin main
