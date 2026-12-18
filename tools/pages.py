import os, html

import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent.parent) + '/'

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@400;500;700;900&display=swap" rel="stylesheet">'

CSS = '''
body{margin:0;font-family:'Zen Maru Gothic',sans-serif;color:#4A3A30;background:#FFFDF8;line-height:1.8;font-size:15px}
*{box-sizing:border-box}
a{color:#B4466F}a:hover{color:#8E2F55}
img{max-width:100%}
.wrap{width:100%;max-width:1040px;margin:0 auto;padding:0 20px}
.pc{display:none!important}
.grid{display:grid;gap:14px;grid-template-columns:repeat(2,minmax(0,1fr))}
.g2{display:grid;gap:16px;grid-template-columns:minmax(0,1fr)}
summary::-webkit-details-marker{display:none}
.drawer{position:fixed;inset:0;z-index:50;background:rgba(74,58,48,.45);display:none}
.drawer.open{display:block}
.drawer-panel{position:absolute;top:0;right:0;width:min(82vw,320px);height:100%;background:#FFFDF8;padding:20px;display:flex;flex-direction:column;gap:4px;overflow-y:auto}
.drawer-panel a{display:block;padding:14px 8px;border-bottom:1px dashed #E3D6C8;color:#4A3A30;text-decoration:none;font-weight:700}
.badge{display:inline-flex;align-items:center;gap:6px;font-weight:900;border-radius:999px;padding:4px 14px;font-size:13px;white-space:nowrap}
.badge::before{content:"";width:9px;height:9px;border-radius:50%;background:currentColor}
.v-open{background:#E3EFD6;color:#2F6B1E}.v-full{background:#EFE9E3;color:#6E5545}.v-ask{background:#FFF1D6;color:#85631A}
.card{display:block;background:#fff;border-radius:20px;overflow:hidden;text-decoration:none;color:#4A3A30;box-shadow:0 4px 14px rgba(158,132,115,.12);transition:transform .15s}
.card:hover{transform:translateY(-2px);color:#4A3A30}
.tag{font-size:11px;padding:2px 8px;border-radius:999px}
.t-m{background:#E6F4F5;color:#23727A}.t-f{background:#FBE3EC;color:#B4466F}.t-a{background:#F3ECE4;color:#6E5545}
.dl div{display:grid;grid-template-columns:96px 1fr;gap:10px;padding:12px 2px;border-bottom:1px dashed #E3D6C8;font-size:14px}
.dl dt{font-weight:700;color:#6E5545}.dl dd{margin:0}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:12px 22px;border-radius:999px;font-weight:700;text-decoration:none}
.btn-pink{background:#B4466F;color:#fff}.btn-pink:hover{color:#fff;background:#9A3A5F}
.btn-line{background:#fff;color:#B4466F;border:2px solid #B4466F}
.eyebrow{margin:0;font-size:13px;font-weight:700;color:#23727A;letter-spacing:.1em}
.h1{margin:4px 0 10px;font-size:clamp(26px,7vw,40px);font-weight:900;line-height:1.35}
.h2{margin:0 0 14px;font-size:22px;font-weight:900}
.sec{padding:44px 0}
.tabs{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px}
.tabs button{flex:0 0 auto;min-height:44px;padding:0 18px;border-radius:999px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;background:#fff;color:#6E5545;border:2px solid #E3D6C8}
.tabs button[aria-selected=true]{background:#6E5545;color:#fff;border-color:#6E5545}
@media (min-width:768px){
 .pc{display:flex!important}.sp{display:none!important}
 .grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
 .g2{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}
}
'''

ICON_TEL = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'


def page(path, title, desc, body, extra_js=''):
    depth = path.count('/')
    p = '../' * depth
    nav = [('index.html#whatis', 'グループホームとは'), ('homes.html', 'ホーム紹介・空き状況'), ('blog.html', 'ブログ'),
           ('recruit.html', '求人情報'), ('company.html', '会社情報')]
    pcnav = ''.join(f'<a href="{p}{h}" style="color: #4A3A30; text-decoration: none">{t}</a>' for h, t in nav)
    drawer = ''.join(f'<a href="{p}{h}">{t}</a>' for h, t in [('index.html', 'トップ')] + nav + [('index.html#contact', 'お問い合わせ')])
    out = f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜NPO法人ハッピーベア</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}｜NPO法人ハッピーベア">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#FFF6D9">
<link rel="icon" href="{p}assets/img/bears.png">
{FONT}
<style>{CSS}</style>
</head>
<body>
<header style="position: sticky; top: 0; z-index: 10; background: rgba(255,253,248,0.96); border-bottom: 1px solid #F1E6D8">
<div class="wrap" style="display: flex; align-items: center; justify-content: space-between; height: 64px; gap: 16px; max-width: 1120px">
<a href="{p}index.html" style="display: flex; align-items: center; gap: 8px; text-decoration: none">
<img src="{p}assets/img/bears.png" alt="" style="height: 36px; width: auto">
<img src="{p}assets/img/logo_text.png" alt="NPO法人ハッピーベア" style="height: 30px; width: auto">
</a>
<nav class="pc" style="gap: 20px; align-items: center; font-size: 14px; font-weight: 700">{pcnav}<a href="{p}index.html#contact" style="background: #B4466F; color: #fff; text-decoration: none; padding: 10px 18px; border-radius: 999px">お問い合わせ</a></nav>
<div class="sp" style="display: flex; gap: 6px">
<a href="tel:0367899339" aria-label="電話する" style="width: 44px; height: 44px; border-radius: 50%; background: #E6F4F5; display: flex; align-items: center; justify-content: center; color: #23727A">{ICON_TEL}</a>
<button type="button" id="menu-open" aria-controls="drawer" aria-expanded="false" aria-label="メニューを開く" style="width: 44px; height: 44px; border-radius: 50%; border: none; background: #FBE3EC; color: #B4466F; display: flex; align-items: center; justify-content: center; cursor: pointer"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div>
</div>
</header>
<main>
{body}
</main>
<footer style="background: #6E5545; color: #fff; padding: 36px 0 28px">
<div class="wrap" style="display: flex; flex-wrap: wrap; gap: 20px; justify-content: space-between; align-items: center; max-width: 1120px">
<a href="{p}index.html" style="display: flex; align-items: center; gap: 12px; color: #fff; text-decoration: none"><img src="{p}assets/img/bears_back.png" alt="" style="height: 44px; width: auto"><span style="line-height: 1.5"><b>NPO法人ハッピーベア</b><br><span style="font-size: 12px">共同生活援助事業・相談支援事業</span></span></a>
<nav aria-label="フッター" style="display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px">{''.join(f'<a href="{p}{h}" style="color: #fff">{t}</a>' for h, t in nav)}<a href="{p}index.html#contact" style="color: #fff">お問い合わせ</a></nav>
</div>
<p class="wrap" style="margin: 20px auto 0; font-size: 11px; opacity: 0.85; max-width: 1120px">Copyright © NPO法人ハッピーベア All Rights Reserved.</p>
</footer>
<div class="sp" style="position: sticky; bottom: 0; z-index: 20; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 10px 12px; background: rgba(255,253,248,0.97); border-top: 1px solid #F1E6D8">
<a href="tel:0367899339" style="text-align: center; background: #23727A; color: #fff; text-decoration: none; font-weight: 700; padding: 12px; border-radius: 999px; font-size: 14px">電話する</a>
<a href="{p}index.html#contact" style="text-align: center; background: #B4466F; color: #fff; text-decoration: none; font-weight: 700; padding: 12px; border-radius: 999px; font-size: 14px">見学・ご相談</a>
</div>
<div class="drawer" id="drawer" aria-hidden="true"><nav class="drawer-panel" aria-label="メニュー">
<button type="button" id="drawer-close" aria-label="メニューを閉じる" style="align-self: flex-end; width: 44px; height: 44px; border: none; border-radius: 50%; background: #FBE3EC; color: #B4466F; cursor: pointer">✕</button>
{drawer}</nav></div>
<script src="{p}assets/vacancy.js"></script>
<script>
(function(){{
 var d=document.getElementById('drawer'),o=document.getElementById('menu-open'),c=document.getElementById('drawer-close');
 function s(v){{d.classList.toggle('open',v);d.setAttribute('aria-hidden',v?'false':'true');o.setAttribute('aria-expanded',v?'true':'false');}}
 o.addEventListener('click',function(){{s(true);}});c.addEventListener('click',function(){{s(false);}});
 d.addEventListener('click',function(e){{if(e.target===d||e.target.tagName==='A')s(false);}});
 var V=window.HB_VACANCY||{{homes:{{}}}},L={{open:['空きあり','v-open'],full:['満室','v-full'],ask:['お問い合わせください','v-ask']}};
 document.querySelectorAll('[data-vacancy]').forEach(function(el){{var st=V.homes[el.getAttribute('data-vacancy')]||'ask';var l=L[st]||L.ask;el.textContent=l[0];el.className='badge '+l[1];}});
 document.querySelectorAll('[data-vacancy-updated]').forEach(function(el){{el.textContent=V.updated||'';}});
}})();
</script>
{extra_js}
</body>
</html>
'''
    full = OUT + path
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(out)


# ---------------- data ----------------
AREAS = [('hasune', '板橋区 蓮根・志村'), ('minami', '板橋区 南町'), ('toshima', '豊島区')]
COMMON_FEE = [('食費', '25,000円'), ('日用品費', '5,000円'), ('水道光熱費', '15,000円')]
H = [
 dict(slug='bearhouse', name='ベアーハウス', area='hasune', place='板橋区 蓮根', sex='男性', img='h_bear1.jpg', opened='2012年4月',
      access='都営三田線「蓮根駅」徒歩10分／コンビニまで徒歩3分', sewa='女性', build='戸建（築浅）',
      feats=['日当たりのよい広いリビング', '対面式キッチンで職員と会話しやすい', '日当たりのよい個室、ベッド・エアコン備え付け', '浴室のタイルが冷たくない', '駐輪スペースあり', '第2ベアーハウスと合同でレクリエーションを行うことも'],
      rent='45,000円〜', total='90,000円〜'),
 dict(slug='bearhouse-2', name='第2ベアーハウス', area='hasune', place='板橋区 蓮根', sex='男性', img='h_bear2.jpg', opened='2012年4月',
      access='都営三田線「蓮根駅」徒歩10分／コンビニまで徒歩3分', sewa='男性', build='戸建',
      feats=['広々としたリビングと対面キッチン', '屋根付きベランダで雨の日も洗濯できる', '玄関わきの庭でガーデニングができる', 'ベッド・エアコン備え付け', '屋根付きの駐輪スペースあり'],
      rent='45,000円〜', total='90,000円〜'),
 dict(slug='hokuyou', name='北陽寮', area='hasune', place='板橋区 蓮根', sex='女性', img='h_hokuyo.jpg', opened='2012年4月',
      access='都営三田線「蓮根駅」徒歩5分／コンビニまで徒歩4分', sewa='女性', build='アパート（2DK×2部屋）',
      feats=['2DKの部屋が2つで1つのホーム', '和室4.5畳・洋室6畳', '2人で使える冷蔵庫あり', 'ウォーターサーバーあり', '駐輪スペースあり'],
      rent='34,000円 または 40,000円', total='79,000円 または 85,000円'),
 dict(slug='subaru', name='ケアホーム昴', area='hasune', place='板橋区 蓮根', sex='男性', img='h_subaru.jpg', opened='2012年4月',
      access='都営三田線「蓮根駅」徒歩5分／コンビニまで徒歩4分', sewa='女性', build='アパート（2DK×2部屋）',
      feats=['2DKの部屋が2つで1つのホーム', '両室に冷蔵庫、テレビなど必要な家電がそろう', '家具の配置は自由', '休日は野球観戦や買い物に出かけることも', '駐輪スペースあり'],
      rent='40,000円', total='85,000円'),
 dict(slug='nanahoshi', name='グループホーム七星', area='hasune', place='板橋区 蓮根', sex='男性', img='h_nanahoshi.jpg', opened='2013年2月',
      access='都営三田線「蓮根駅」徒歩5分／コンビニまで徒歩1分', sewa='女性', build='アパート（3階建ての2階）',
      feats=['3階建てアパートの2階すべてがグループホーム', '広いリビングで会話がはずむ', 'サンルーフで雨の日も洗濯物が干せる', '商店街に面していて買い物に便利', '浴室のタイルが冷たくない', 'グループホーム志おんと同じ建物'],
      rent='35,000円 または 45,000円', total='80,000円 または 90,000円'),
 dict(slug='shion', name='グループホーム志おん', area='hasune', place='板橋区 蓮根', sex='男性', img='h_shion.jpg', opened='2023年4月',
      access='都営三田線「蓮根駅」徒歩5分（グループホーム七星と同じ建物）', sewa='—', build='アパート',
      feats=['2023年4月に開所した、いちばん新しいホーム', 'グループホーム七星と同じ建物', '商店街に面していて買い物に便利'],
      rent=None, total=None),
 dict(slug='ten', name='グループホームてん', area='hasune', place='板橋区 志村', sex='男性', img='h_ten.jpg', opened='2015年7月',
      access='都営三田線「志村三丁目駅」徒歩7分／コンビニまで徒歩3分', sewa='男性', build='戸建（リフォーム済み）',
      feats=['リフォーム済みで、お風呂もリニューアル', '日当たり・風通しのよい居室', 'みんなで集まれるリビング', '2階からの眺めがよく、まわりは緑が多い', '駐輪スペースあり'],
      rent='40,000円', total='85,000円'),
 dict(slug='maplehome', name='メープルホーム', area='minami', place='板橋区 南町', sex='女性', img='h_maple.jpg', opened='2014年10月',
      access='東京メトロ有楽町線「要町駅」徒歩12分／コンビニまで徒歩2分', sewa='女性', build='戸建（2DKの一軒家×2）',
      feats=['2DKの一軒家が2つで1つのホーム', '東向きの窓で日当たりがよい', '築浅できれいな建物', '池袋に近く、外食や休日のお出かけに便利', '駐輪スペースあり'],
      rent='50,000円', total='95,000円'),
 dict(slug='shiinoki', name='グループホームしいの木', area='minami', place='板橋区 南町', sex='男性', img='h_shiinoki.jpg', opened='2015年9月',
      access='東京メトロ有楽町線「要町駅」徒歩12分／コンビニまで徒歩2分', sewa='男性', build='戸建',
      feats=['法人内でいちばん築年数が新しい建物', '日当たりのよい明るい居室', '対面キッチン', '2階にみんなで使える物干しベランダ', '池袋に近く外出に便利'],
      rent='45,000円', total='90,000円'),
 dict(slug='chihaya', name='ちは家', area='toshima', place='豊島区 千早', sex='男性', img='h_chihaya.jpg', opened='2012年2月',
      access='東京メトロ有楽町線「千川駅」徒歩10分／コンビニまで徒歩3分', sewa='男性', build='戸建（2階建て）',
      feats=['閑静な住宅街', '「あかりとり」のある明るい廊下', '広めのリビング、キッチンのカウンター越しに会話できる', '利用者さんの要望でベランダを増設'],
      rent='43,000円（更新料込）', total='88,000円'),
 dict(slug='aozora', name='ケアホーム青空', area='toshima', place='豊島区 池袋本町', sex='男性', img='h_aozora.jpg', opened='2012年7月',
      access='東武東上線「北池袋駅」徒歩5分／コンビニまで徒歩3分', sewa='女性', build='戸建（2階建て）',
      feats=['駅近で通勤・通所や休日のお出かけに便利', '2階にもトイレ・洗面所（湯沸かし器付き）', '収納スペースが広い', '日当たりのよいベランダで洗濯できる', 'みんなで夕食。カラオケやボウリングに行くことも'],
      rent='38,000円 または 50,000円（更新料込）', total='83,000円 または 95,000円'),
]
BY = {h['slug']: h for h in H}

# vacancy data file (staff edit this)
open(OUT + 'assets/vacancy.js', 'w', encoding='utf-8').write('''/*
  空き状況データ（ここを書き換えるだけで、一覧・各ホームのページに反映されます）
  状態： "open" = 空きあり ／ "full" = 満室 ／ "ask" = お問い合わせください
*/
window.HB_VACANCY = {
  updated: "2026年8月7日",
  homes: {
''' + '\n'.join(f'    "{h["slug"]}": "full",   // {h["name"]}' for h in H) + '''
  }
};
''')


def sex_tag(sex):
    return f'<span class="tag {"t-f" if sex == "女性" else "t-m"}">{sex}向け</span>'


def home_card(h, p=''):
    return f'''<a class="card" href="{p}homes/{h["slug"]}.html">
<img src="{p}assets/img/{h["img"]}" alt="{h["name"]}の外観" style="width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block">
<div style="padding: 10px 12px 14px">
<div style="font-size: 15px; font-weight: 900; line-height: 1.4">{h["name"]}</div>
<div style="display: flex; flex-wrap: wrap; gap: 4px; margin: 6px 0 8px">{sex_tag(h["sex"])}<span class="tag t-a">{h["place"]}</span></div>
<span data-vacancy="{h["slug"]}" class="badge v-ask">お問い合わせください</span>
</div>
</a>'''


# ---------------- homes.html ----------------
sections = ''
for aid, alabel in AREAS:
    hs = [h for h in H if h['area'] == aid]
    sections += f'''<section id="{aid}" class="sec" style="padding-top: 28px; padding-bottom: 8px">
<div class="wrap"><h2 class="h2" style="display: flex; align-items: center; gap: 8px"><span style="width: 10px; height: 24px; border-radius: 6px; background: #E886AE"></span>{alabel}<span style="font-size: 14px; color: #6E5545">（{len(hs)}ホーム）</span></h2>
<div class="grid">{"".join(home_card(h) for h in hs)}</div></div></section>'''
body = f'''<section style="position: relative; overflow: hidden; background: #FFF6D9; padding: 32px 0 64px">
<img src="assets/img/head_pink.png" alt="" style="position: absolute; right: 16px; bottom: 0; width: 110px; height: auto">
<div class="wrap">
<nav aria-label="パンくず" style="font-size: 12px; margin-bottom: 8px"><a href="index.html">トップ</a> ／ ホーム紹介・空き状況</nav>
<p class="eyebrow">HOMES &amp; VACANCY</p>
<h1 class="h1">ホーム紹介・空き状況</h1>
<p style="margin: 0; max-width: 620px">板橋区・豊島区に11のホームがあります。各ホームの定員は4名。ホームを選ぶと、くわしい情報と空き状況が見られます。</p>
</div></section>
<section style="padding: 20px 0 0"><div class="wrap">
<div style="background: #fff; border: 2px dashed #E886AE; border-radius: 22px; padding: 16px 20px; display: flex; flex-wrap: wrap; gap: 8px 20px; align-items: center; justify-content: space-between">
<div><b>空き状況</b>　<span style="font-size: 13px; color: #6E5545">更新日：<span data-vacancy-updated></span></span><br><span style="font-size: 13px">空きが出たら随時更新します。入居をお考えの方は、空き待ちのご相談もお気軽にどうぞ。</span></div>
<a class="btn btn-pink" href="index.html#contact">見学・入居のご相談</a>
</div>
<div class="tabs" style="margin-top: 18px" aria-label="エリアへ移動">{"".join(f'<a href="#{a}" style="flex: 0 0 auto; padding: 10px 16px; border-radius: 999px; background: #fff; border: 2px solid #E3D6C8; color: #6E5545; text-decoration: none; font-weight: 700; font-size: 14px">{l}</a>' for a, l in AREAS)}</div>
</div></section>
{sections}
<section class="sec"><div class="wrap">
<div style="background: #F7F1EA; border-radius: 22px; padding: 18px 20px; font-size: 14px">
<b>ご利用料金のめやす（月額）</b>：家賃 34,000〜55,000円＋食費・日用品費・水道光熱費（あわせて約45,000円）。要件を満たすと家賃補助10,000円があります。各ホームのページで詳しい金額をご確認ください。
</div></div></section>'''
page('homes.html', 'ホーム紹介・空き状況', '板橋区・豊島区にあるハッピーベアのグループホーム11ヶ所の紹介と、現在の空き状況です。', body)

# ---------------- homes/<slug>.html ----------------
for h in H:
    p = '../'
    feats = ''.join(f'<li style="display: flex; align-items: flex-start; gap: 10px; padding: 8px 0; border-bottom: 1px dashed #E3D6C8"><img src="{p}assets/img/head_brown.png" alt="" style="width: 26px; height: auto; flex: 0 0 26px; align-self: flex-start; margin-top: 5px">{html.escape(f)}</li>' for f in h['feats'])
    if h['rent']:
        fee_rows = [('家賃', h['rent'])] + COMMON_FEE + [('合計', h['total'])]
        fee = ''.join(f'<div style="display: flex; justify-content: space-between; gap: 12px; padding: 12px 0; border-bottom: 1px dashed #E3D6C8{"; font-weight: 900; color: #B4466F" if k == "合計" else ""}"><span style="font-weight: 700">{k}</span><span style="text-align: right">{v}</span></div>' for k, v in fee_rows)
        fee += '<p style="margin: 10px 0 0; font-size: 12px; color: #6E5545">※家賃は別途更新料がかかる場合があります。国や区市町村の助成（家賃補助）が出る場合があります。<br>※初回のみ入所金70,000円（修繕費50,000円・レクリエーション費20,000円）</p>'
    else:
        fee = '<p style="margin: 0; padding: 12px 0">ご利用料金はお問い合わせください。</p>'
    others = [o for o in H if o['area'] == h['area'] and o['slug'] != h['slug']][:4]
    body = f'''<section style="background: #FFF6D9; padding: 20px 0 36px">
<div class="wrap">
<nav aria-label="パンくず" style="font-size: 12px; margin-bottom: 14px"><a href="{p}index.html">トップ</a> ／ <a href="{p}homes.html">ホーム紹介・空き状況</a> ／ {h["name"]}</nav>
<div class="g2" style="align-items: center">
<img src="{p}assets/img/{h["img"]}" alt="{h["name"]}の外観" style="width: 100%; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 24px; box-shadow: 0 6px 18px rgba(158,132,115,0.2)">
<div>
<div style="display: flex; flex-wrap: wrap; gap: 6px">{sex_tag(h["sex"])}<span class="tag t-a">{h["place"]}</span><span class="tag t-a">定員4名</span></div>
<h1 class="h1">{h["name"]}</h1>
<p style="margin: 0 0 16px; font-size: 14px">{html.escape(h["access"])}</p>
<div style="position: relative; background: #fff; border-radius: 22px; padding: 18px 20px; margin-top: 40px">
<img src="{p}assets/img/head_blue.png" alt="" style="position: absolute; right: 20px; top: -40px; width: 82px; height: auto">
<div style="font-size: 13px; font-weight: 700; color: #6E5545">現在の空き状況</div>
<div style="margin: 6px 0"><span data-vacancy="{h["slug"]}" class="badge v-ask" style="font-size: 16px; padding: 6px 18px">お問い合わせください</span></div>
<div style="font-size: 12px; color: #6E5545">更新日：<span data-vacancy-updated></span>　空き待ちのご相談も受け付けています。</div>
<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px"><a class="btn btn-pink" href="{p}index.html#contact" style="flex: 1 1 160px">見学・入居のご相談</a><a class="btn btn-line" href="tel:0367899339" style="flex: 1 1 160px">03-6789-9339</a></div>
</div>
</div></div></div></section>
<section class="sec"><div class="wrap g2" style="align-items: start">
<div>
<h2 class="h2">基本情報</h2>
<dl class="dl" style="margin: 0">
<div><dt>開設</dt><dd>{h["opened"]}</dd></div>
<div><dt>所在地</dt><dd>{h["place"]}</dd></div>
<div><dt>アクセス</dt><dd>{html.escape(h["access"])}</dd></div>
<div><dt>対象</dt><dd>知的障害のある方（{h["sex"]}）</dd></div>
<div><dt>定員</dt><dd>4名</dd></div>
<div><dt>世話人</dt><dd>{h["sewa"]}</dd></div>
<div><dt>建物</dt><dd>{h["build"]}</dd></div>
</dl>
</div>
<div>
<h2 class="h2">このホームの特徴</h2>
<ul style="list-style: none; margin: 0; padding: 0; font-size: 14px">{feats}</ul>
</div>
</div></section>
<section class="sec" style="background: #F7F1EA; border-radius: 32px"><div class="wrap" style="max-width: 720px">
<h2 class="h2" style="text-align: center">ご利用料金（月額）</h2>
<div style="background: #fff; border-radius: 22px; padding: 8px 20px 16px">{fee}</div>
</div></section>
<section class="sec"><div class="wrap">
<h2 class="h2">同じエリアのホーム</h2>
<div class="grid">{"".join(home_card(o, p) for o in others) or '<p>このエリアのホームは1つです。</p>'}</div>
<p style="text-align: center; margin: 24px 0 0"><a class="btn btn-line" href="{p}homes.html">ホーム一覧・空き状況へ戻る</a></p>
</div></section>'''
    page(f'homes/{h["slug"]}.html', f'{h["name"]}（{h["place"]}）', f'{h["name"]}（{h["place"]}・{h["sex"]}向け・定員4名）の詳細情報と空き状況。{h["access"]}', body)

# ---------------- blog.html ----------------
POST_TITLE = 'ホームページをリニューアルしました。'
POST_DATE = '2026.12.14'
body = f"""<section style="position: relative; overflow: hidden; background: #FCE5D8; padding: 32px 0 64px">
<img src="assets/img/head_blue.png" alt="" style="position: absolute; right: 16px; bottom: 0; width: 100px; height: auto">
<div class="wrap">
<nav aria-label="パンくず" style="font-size: 12px; margin-bottom: 8px"><a href="index.html">トップ</a> ／ ブログ・お知らせ</nav>
<p class="eyebrow" style="color: #A24E25">BLOG &amp; NEWS</p>
<h1 class="h1">ブログ・お知らせ</h1>
<p style="margin: 0">ホームでの毎日や行事、お知らせをお届けします。</p>
</div></section>
<section class="sec"><div class="wrap" style="max-width: 860px">
<a class="card" href="blog/renewal.html" style="display: grid; grid-template-columns: 112px minmax(0, 1fr); align-items: stretch">
<div style="width: 112px; min-height: 112px; overflow: hidden; background: #FFF6D9; display: flex; align-items: center; justify-content: center"><img src="assets/img/bears.png" alt="" style="width: 92px; height: auto"></div>
<div style="padding: 12px 14px"><div style="display: flex; gap: 8px; align-items: center; font-size: 12px"><span style="color: #6E5545">{POST_DATE}</span><span class="tag" style="background: #FFF1D6; color: #85631A">お知らせ</span></div>
<div style="font-weight: 900; line-height: 1.5; margin-top: 2px">{POST_TITLE}</div>
<div style="font-size: 13px; color: #6E5545; line-height: 1.6; margin-top: 2px">スマートフォンでも見やすいデザインになりました。</div></div>
</a>
</div></section>"""
page('blog.html', 'ブログ・お知らせ', 'NPO法人ハッピーベアのブログ・お知らせ。', body)

p = '../'
body = f"""<section style="background: #FCE5D8; padding: 24px 0 32px">
<div class="wrap" style="max-width: 760px">
<nav aria-label="パンくず" style="font-size: 12px; margin-bottom: 10px"><a href="{p}index.html">トップ</a> ／ <a href="{p}blog.html">ブログ・お知らせ</a> ／ {POST_TITLE}</nav>
<div style="display: flex; gap: 8px; align-items: center; font-size: 13px"><span style="color: #6E5545">{POST_DATE}</span><span class="tag" style="background: #FFF1D6; color: #85631A">お知らせ</span></div>
<h1 class="h1">{POST_TITLE}</h1>
</div></section>
<article class="sec"><div class="wrap" style="max-width: 760px; font-size: 15px">
<img src="{p}assets/img/bears.png" alt="" style="display: block; width: 220px; height: auto; margin: 0 auto 20px">
<p>いつもNPO法人ハッピーベアをご覧いただき、ありがとうございます。</p>
<p>このたび、ホームページをリニューアルしました。スマートフォンでも見やすいデザインになり、次の情報をより探しやすくしました。</p>
<ul style="padding-left: 1.4em">
<li><a href="{p}homes.html">ホーム紹介・空き状況</a>（各ホームのくわしい情報と空き状況）</li>
<li><a href="{p}index.html#whatis">グループホームってなあに？</a></li>
<li><a href="{p}recruit.html">求人情報</a></li>
<li><a href="{p}company.html">会社情報（法人概要・沿革）</a></li>
</ul>
<p>今後もホームでの毎日のようすや行事、お知らせをこちらでお届けしていきます。これからもどうぞよろしくお願いいたします。</p>
<p style="text-align: center; margin-top: 32px"><a class="btn btn-line" href="{p}blog.html">ブログ一覧へ戻る</a></p>
</div></article>"""
page('blog/renewal.html', POST_TITLE, 'NPO法人ハッピーベアのホームページをリニューアルしました。', body)

# ---------------- company.html ----------------
gai = [('法人名', 'NPO法人ハッピーベア（特定非営利活動法人）'), ('設立', '2011年9月'), ('所在地', '〒174-0046 東京都板橋区蓮根'),
       ('電話（事務局）', '<a href="tel:0367899339">03-6789-9339</a>'), ('FAX（事務局）', '03-6735-4856'),
       ('事業内容', '共同生活援助事業（グループホーム）<br>相談支援事業（はすね相談支援センター／2024年4月〜）'),
       ('事業所', 'グループホーム 11ヶ所（板橋区 9・豊島区 2）'),
       ('目的', '知的障害のある方が地域で安心して暮らせるよう、人間性を尊重した生活支援・自立促進・地域生活支援を行い、福祉の増進に寄与すること')]
rows = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in gai)
hist = [('2011年9月', '法人格を取得'), ('2012年2月', '「ちは家」開所'), ('2012年4月', 'NPO法人木の実の会から独立し、複数のホームを引き継ぐ'),
        ('2012年7月', '「ケアホーム青空」開所'), ('2013年2月', '「グループホーム七星」開所'), ('2014年1月', '石川支部を設立、「ケアホームたんぽぽ」開所'),
        ('2014年10月', '「メープルホーム」開所'), ('2015年7月', '「グループホームてん」開所'), ('2015年9月', '「グループホームしいの木」開所'),
        ('2023年4月', '「グループホーム志おん」開所'), ('2024年4月', '「はすね相談支援センター」開所（相談支援事業）')]
cols = ['#E886AE', '#82C8CE', '#A08674']
tl = ''.join(f'<li style="position: relative; padding: 0 0 18px 18px"><span aria-hidden="true" style="position: absolute; left: -9px; top: 7px; width: 16px; height: 16px; border-radius: 50%; background: {cols[i % 3]}; border: 3px solid #fff"></span><b style="display: block; color: #6E5545; font-size: 13px">{y}</b>{e}</li>' for i, (y, e) in enumerate(hist))
body = f'''<section style="position: relative; overflow: hidden; background: #E6F4F5; padding: 32px 0 84px">
<img src="assets/img/bears.png" alt="" style="position: absolute; right: 12px; bottom: 0; width: 140px; height: auto">
<div class="wrap">
<nav aria-label="パンくず" style="font-size: 12px; margin-bottom: 8px"><a href="index.html">トップ</a> ／ 会社情報</nav>
<p class="eyebrow">COMPANY</p>
<h1 class="h1">会社情報</h1>
<p style="margin: 0; max-width: 560px">法人の概要と、これまでのあゆみです。</p>
</div></section>
<section class="sec"><div class="wrap" style="max-width: 820px">
<img src="assets/img/head_pink.png" alt="" style="display: block; width: 46px; height: auto; margin: 0 auto 2px">
<h2 class="h2" style="text-align: center">法人概要</h2>
<dl class="dl" style="margin: 0; background: #fff; border-radius: 22px; padding: 6px 20px 10px; box-shadow: 0 4px 14px rgba(158,132,115,0.10)">{rows}</dl>
</div></section>
<section class="sec" style="background: #FFF6D9; border-radius: 32px"><div class="wrap" style="max-width: 820px">
<img src="assets/img/head_blue.png" alt="" style="display: block; width: 46px; height: auto; margin: 0 auto 2px">
<h2 class="h2" style="text-align: center">沿革</h2>
<ol style="list-style: none; margin: 0 0 0 10px; padding: 0 0 0 0; border-left: 3px solid #F6D3DF">{tl}</ol>
<p style="margin: 6px 0 0; font-size: 13px; color: #6E5545">これからも、新しいホームの開所を計画しています。</p>
</div></section>
<section class="sec"><div class="wrap" style="text-align: center">
<a class="btn btn-pink" href="index.html#about">理念・理事長あいさつを見る</a>
</div></section>'''
page('company.html', '会社情報（法人概要・沿革）', 'NPO法人ハッピーベアの法人概要と沿革。2011年設立、板橋区・豊島区でグループホームを運営しています。', body)
print('pages ok')
