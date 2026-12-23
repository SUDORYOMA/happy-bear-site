/*
  空き状況データ（ここを書き換えるだけで、トップ・各ホームのページに反映されます）
  状態： "open" = 空きあり ／ "full" = 満室 ／ "ask" = お問い合わせください
  rooms： 空きの部屋数（"open" のときだけ表示。例 "chihaya": 1）
*/
window.HB_VACANCY = {
  updated: "2027年1月1日",
  homes: {
    "bearhouse": "full",   // ベアーハウス
    "bearhouse-2": "full",   // 第2ベアーハウス
    "subaru": "full",   // ケアホーム昴
    "nanahoshi": "full",   // グループホーム七星
    "shion": "full",   // グループホーム志おん
    "ten": "full",   // グループホームてん
    "shiinoki": "full",   // グループホームしいの木
    "maplehome": "full",   // メープルホーム
    "chihaya": "open",   // ちは家
    "aozora": "full",   // ケアホーム青空
  },
  rooms: {
    "chihaya": 1
  }
};
