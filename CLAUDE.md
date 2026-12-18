# ハッピーベア 新ホームページ — 作業メモ

NPO法人ハッピーベア（板橋区・豊島区の障害者グループホーム）の公式サイト。SIXMATE（すどら）が制作。
静的HTML、ビルド不要。GitHub Pages（main / root）で公開: https://sudoryoma.github.io/happy-bear-site/

## 方針
- スマホ縦長が軸。必ずスマホ幅（390px）とPC幅（1280px）の両方で確認する
- 配色：ピンク #B4466F（文字）/#E886AE、水色 #23727A（文字）/#82C8CE、茶 #6E5545/#A08674、クリーム #FFF6D9
- フォント：Zen Maru Gothic（Google Fonts）
- くまのイラストを各所に散らす（assets/img/bear_*.png 全身、head_*.png 顔だけ、bears.png 3頭、bears_back.png 後ろ姿）
- 事実（料金・住所・沿革など）は現行サイト happy-bear.org かパンフレットにあるものだけ。作らない

## ファイル
| ページ | ファイル | 編集方法 |
|---|---|---|
| トップ | index.html | 直接編集 |
| 求人情報 | recruit.html | 直接編集 |
| ホーム一覧・空き状況 | homes.html | tools/pages.py で生成 |
| 各ホーム詳細（11件） | homes/*.html | tools/pages.py で生成 |
| ブログ一覧・記事 | blog.html, blog/*.html | tools/pages.py で生成 |
| 会社情報 | company.html | tools/pages.py で生成 |
| 空き状況データ | assets/vacancy.js | 直接編集（"open"/"full"/"ask" と updated） |

tools/pages.py を変えたら `python3 tools/pages.py` で再生成（上の生成対象と vacancy.js を上書きするので、vacancy.js を手で変えた後は注意）。

## 未対応・要確認
- お問い合わせフォームの送信先が未設定（送信時に電話案内を表示するだけ）→ Formspree等につなぐ
- 正社員（世話人）の給与額が未記入（recruit.html の［給与額］）
- 住所の食い違い：パンフ「蓮根1丁目20番10号」／現行求人ページ「蓮根1丁目27番15号 市川ハイツ1F」→ 先方確認
- 料金の食い違い：各ホームページは現行サイトの金額（日用品5,000円）、トップの料金表はパンフ（日用品10,000円）
- グループホーム志おんは現行サイトにページがなく、料金・世話人が不明
- 代表者名・理事長の写真と名前は載せない（先方指示）
