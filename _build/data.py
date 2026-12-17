# Portfolio content. Each work: (id, orientation h|v, ru title, ru note, en title, en note, is_fragment)
W = {
 # talking head
 "vasilina": ("h", "Онлайн-школа — выпуск для YouTube", "YouTube · 16:9", "Online school — YouTube episode", "YouTube · 16:9", False),
 "psy40": ("v", "Психолог — Reels", "Reels · 40 сек", "Psychologist — Reels", "Reels · 40 sec", False),
 "reaction": ("v", "Эксперт — Reels с реакцией", "Reels · реакция", "Expert — reaction Reels", "Reels · reaction", False),
 "royal2b": ("v", "Недвижимость — Reels с графикой", "Reels · графика", "Real estate — Reels with graphics", "Reels · graphics", False),
 "royal3": ("v", "Недвижимость — «Двор-парк»", "Reels", "Real estate — “Park courtyard”", "Reels", False),
 # 3D
 "fallout24": ("h", "Fallout — Курьер", "Кинематографичная 3D-сцена", "Fallout — The Courier", "Cinematic 3D scene", True),
 "jj_ramen": ("h", "Minecraft-кулинария — рамен", "3D-анимация для YouTube", "Minecraft cooking — ramen", "3D animation for YouTube", True),
 "boiro": ("h", "Тру-крайм для испанского канала", "2D-анимация · эпизод 6 мин", "True crime for a Spanish channel", "2D animation · 6-min episode", True),
 "gf": ("h", "Гравити Фолз — фан-эпизод", "Анимационный эпизод · 9 мин", "Gravity Falls — fan episode", "Animated episode · 9 min", True),
 "orca": ("h", "Косатки — ролик для исследователя китов", "Генеративное видео", "Orcas — a film for a whale researcher", "Generative video", False),
 "kv3d_school": ("v", "Кватум — 3D-ролик «Школа»", "3D-реклама", "Kvatum — 3D spot “School”", "3D ad", False),
 "kv3d_brutal": ("v", "Кватум — персонаж «Брутальный»", "Персонажная анимация", "Kvatum — “Brutal” character", "Character animation", False),
 "hank": ("v", "3D-история в Blender", "3D-история · Shorts", "3D story in Blender", "3D story · Shorts", False),
 "icecream": ("v", "Roblox-история — фабрика мороженого", "3D-анимация · Shorts", "Roblox story — ice-cream factory", "3D animation · Shorts", False),
 # motion & ads
 "zhk": ("h", "ЖК — 3D-визуализация участков", "3D-визуализация", "Housing estate — 3D plot visualisation", "3D visualisation", False),
 "iceberg": ("h", "Айсберг животных", "Инфографика", "Animal iceberg", "Infographic", True),
 "kv780": ("v", "Кватум — 780 дней без Дискорда", "Моушн-реклама", "Kvatum — 780 days without Discord", "Motion ad", False),
 "kvtroyan": ("v", "Кватум — Троян в Запрете", "Моушн-реклама", "Kvatum — Trojan in Zapret", "Motion ad", False),
 "kvkent": ("v", "Кватум — Кент орёт", "Моушн-реклама", "Kvatum — Kent is yelling", "Motion ad", False),
 "kvvoice": ("v", "Кватум — Как летит голос", "Моушн-инфографика", "Kvatum — How a voice travels", "Motion infographic", False),
 "kvmeet": ("v", "Кватум Встречи", "Продуктовый ролик", "Kvatum Meet", "Product video", False),
 "vw": ("v", "Адмиралавто — Volkswagen", "Моушн-реклама", "Admiralavto — Volkswagen", "Motion ad", False),
 "panel": ("v", "Панелькомплект", "3D-реклама", "Panelkomplekt", "3D ad", False),
 "shade_v": ("v", "Шейд — пиксельная история", "Пиксельная анимация", "Shade — pixel story", "Pixel animation", False),
}

# sections: id, ru/en title, ru/en lead, rows of layout
SECTIONS = [
 ("edit", "Монтаж говорящей головы", "Talking-head editing",
  "Reels и YouTube для экспертов: темп, субтитры, графика поверх кадра.",
  "Reels and YouTube for experts: pace, captions, graphics over the shot.",
  [("mix", ["vasilina", "psy40", "reaction", "royal2b", "royal3"])]),
 ("anim", "3D и анимация", "3D & animation",
  "Персонажи, сцены и эпизоды в Blender.",
  "Characters, scenes and episodes in Blender.",
  [("feat", ["fallout24", "jj_ramen", "boiro"]), ("h2", ["gf", "orca"]),
   ("v4", ["kv3d_school", "kv3d_brutal", "hank", "icecream"])]),
 ("ads", "Моушн и реклама", "Motion & ads",
  "Реклама и инфографика для брендов.",
  "Ads and infographics for brands.",
  [("h2", ["zhk", "iceberg"]),
   ("v4", ["kv780", "kvtroyan", "kvkent", "kvvoice"]),
   ("v4", ["kvmeet", "vw", "panel", "shade_v"])]),
]

CHANNELS = [
 ("https://www.youtube.com/@CozyMaizenASMR", "chan_cozy", "h", "420", "Cozy Maizen ASMR",
  "1,1 тыс. подписчиков · 14 видео", "1.1K subscribers · 14 videos"),
 ("https://www.youtube.com/@SproutNoob11/shorts", "chan_noobzy", "v", "238", "Noobzy", "16 Shorts", "16 Shorts"),
 ("https://www.youtube.com/@TinyHeist1/shorts", "chan_tiny", "v", "214", "TinyHeist", "7 Shorts", "7 Shorts"),
]
