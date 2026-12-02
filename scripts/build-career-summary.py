"""Generate concise bilingual recruiter-facing pages from approved career facts."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COPY = {
 'zh': {
  'lang': 'zh-Hant', 'name': '阿龍', 'title': '專案主管／資深工程師',
  'intro': '我擅長在問題陌生、資源有限時，找出真正卡住的地方，帶著專案往前走。十多年來從語音應用做到金融系統，做開發、系統分析，也負責規劃、協作與交付。',
  'tagline': '把問題理清楚，讓團隊做得出來。', 'home': '完整作品集', 'github': 'GitHub 個人頁',
  'switch': 'English', 'other': 'career.en.html', 'print': '列印／存成 PDF',
  'heading': '能帶進團隊的經驗',
  'cases': [
   ('FPGA：接手專案，也把品質接起來', '交大五年期產學合作案，我在第三年中途接任專案 PM。人力由三人縮到一人後，負責規劃、技術方向、程式審查與驗證；接手既有基礎後，五個月內完成整合，較原先預估開發工期提前一年以上。', 'fpga.md'),
   ('虛擬交易所：讓難題可以再發生一次', '為風控開發團隊製作測試工具：以腳本設定特殊案例、自動壓測，並匯入實際日誌重現事件。讓除錯不必等待同一個問題偶然再出現。', 'testing-tools.md'),
   ('Logger Monitor：把巡查變成持續運作的工具', '供資訊部多個團隊使用。檢查檔案與異常關鍵字，以 INI 調整規則，串接 LINE／Telegram Bot 通報，補足人工巡查容易漏掉的地方。', 'testing-tools.md')],
  'link': '閱讀案例', 'skillsTitle': '技術與交付',
  'skills': 'Java／Spring、C／C++、Python、Node.js、JavaScript、REST API、資料庫設計；Git、Docker、Jenkins、Linux。工作涵蓋需求釐清、系統分析、開發、程式審查、測試驗證與團隊協作。',
  'backgroundTitle': '走過的工程現場', 'background': '康和綜合證券 · 中國信託 · 富邦人壽 · 資策會 · 聯合信用卡中心 · 賽微科技 · 英業達。交通大學資訊工程系畢業。',
  'creativeTitle': '下班以後，繼續把想法做出來', 'creative': '寫長篇小說、整理人物與設定，也用 Godot 製作 Cryptfall 遊戲原型。工程之外的創作，讓我持續練習把複雜想法變成能閱讀、能操作的東西。',
  'video': '看遊戲影片與創作', 'quote': '不要害怕犯錯，要害怕犯同樣的錯。',
  'footer': '工作案例以本人責任、方法與成果呈現；公司程式碼與內部資料不公開。',
  'homeFile': 'index.html', 'aboutFile': 'about.md', 'backgroundLink': '完整經歷'},
 'en': {
  'lang': 'en', 'name': 'Noah Chien', 'title': 'Project Lead / Senior Software Engineer',
  'intro': 'I help projects move forward when the problem is unfamiliar and resources are limited. My work spans more than ten years in speech applications and financial systems, across development, systems analysis, planning, collaboration, and delivery.',
  'tagline': 'Make the problem clearer. Help the team deliver.', 'home': 'Full portfolio', 'github': 'GitHub profile',
  'switch': '中文', 'other': 'career.html', 'print': 'Print / save as PDF',
  'heading': 'What I bring to a team',
  'cases': [
   ('FPGA: taking responsibility for the project and its quality', 'I took over as PM during year three of a five-year university partnership. When the team shrank from three people to one, I owned planning, technical direction, code review, and validation. Building on the existing work, I completed integration within five months, over a year ahead of the original development estimate.', 'fpga.en.md'),
   ('Virtual exchange: making difficult incidents reproducible', 'I built tools for the risk-control development team to script edge cases, automate stress tests, and replay real incidents from logs. Debugging no longer had to wait for the same problem to happen by chance.', 'testing-tools.en.md'),
   ('Logger Monitor: turning manual checks into a running tool', 'Used by several IT teams, it checks files and error keywords, supports configurable INI rules, and sends alerts through LINE and Telegram bots to cover gaps in manual checks.', 'testing-tools.en.md')],
  'link': 'Read the case', 'skillsTitle': 'Technology and delivery',
  'skills': 'Java / Spring, C / C++, Python, Node.js, JavaScript, REST APIs, and database design; Git, Docker, Jenkins, and Linux. My responsibilities include requirements, systems analysis, development, code review, validation, and team collaboration.',
  'backgroundTitle': 'Where I have worked', 'background': 'Concord Securities, CTBC Bank, Fubon Life, Institute for Information Industry, National Credit Card Center, Cyberon, and Inventec. B.S. in Computer Science, National Chiao Tung University.',
  'creativeTitle': 'After work, I keep building', 'creative': 'I write long-form fiction and organize its characters and continuity. I also build Cryptfall, a Godot game prototype. These projects keep me practicing how to turn complex ideas into something people can read and use.',
  'video': 'Game videos and creative projects', 'quote': 'Do not be afraid of making mistakes. Be afraid of repeating the same ones.',
  'footer': 'Work cases describe my responsibilities, methods, and results. Company source code and internal materials remain private.',
  'homeFile': 'en.html', 'aboutFile': 'about.en.md', 'backgroundLink': 'Career background'}
}
for language, c in COPY.items():
    e = escape
    cards = ''.join('<article><h3>' + e(title) + '</h3><p>' + e(body) + '</p><a href="https://github.com/noahchien/portfolio/blob/main/projects/' + path + '">' + e(c['link']) + '</a></article>' for title, body, path in c['cases'])
    page = f'''<!doctype html>
<html lang="{c['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(c['intro'], quote=True)}"><title>{e(c['name'])} | {e(c['title'])}</title>
<link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="career.css"><link rel="stylesheet" href="light.css"></head><body>
<header class="summary-nav"><a href="{c['homeFile']}">{e(c['home'])}</a><a href="{c['other']}" lang="{'en' if language == 'zh' else 'zh-Hant'}">{c['switch']}</a><button onclick="window.print()">{e(c['print'])}</button></header>
<main class="summary"><div class="summary-intro"><p class="summary-name">{e(c['name'])}</p><h1>{e(c['tagline'])}</h1><p class="summary-role">{e(c['title'])}</p><p>{e(c['intro'])}</p>
<a href="https://github.com/noahchien">{e(c['github'])}</a></div>
<section><h2>{e(c['heading'])}</h2>{cards}</section>
<section class="summary-pair"><div><h2>{e(c['skillsTitle'])}</h2><p>{e(c['skills'])}</p></div><div><h2>{e(c['backgroundTitle'])}</h2><p>{e(c['background'])}</p><a href="https://github.com/noahchien/portfolio/blob/main/{c['aboutFile']}">{e(c['backgroundLink'])}</a></div></section>
<section><h2>{e(c['creativeTitle'])}</h2><p>{e(c['creative'])}</p><a href="{c['homeFile']}#projects">{e(c['video'])}</a></section>
<blockquote>{e(c['quote'])}</blockquote></main><footer class="summary-footer">{e(c['footer'])}</footer></body></html>'''
    (ROOT / 'docs' / ('career.html' if language == 'zh' else 'career.en.html')).write_text(page, encoding='utf-8')
print('Generated both recruiter summaries.')
