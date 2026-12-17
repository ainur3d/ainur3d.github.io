# Portfolio content. Each work: (id, orientation h|v, ru title, ru note, en title, en note, is_fragment)
W = {
 # talking head
 "vasilina": ("h", "Онлайн-школа · YouTube", "YouTube · 16:9", "Online school · YouTube", "YouTube · 16:9", False),
 "psy40": ("v", "Психолог · Reels", "Reels · 40 сек", "Psychologist · Reels", "Reels · 40 sec", False),
 "reaction": ("v", "Эксперт · реакция", "Reels · реакция", "Expert · reaction", "Reels · reaction", False),
 "royal2b": ("v", "Недвижимость · графика", "Reels · графика", "Real estate · graphics", "Reels · graphics", False),
 "royal3": ("v", "ЖК · Двор-парк", "Reels", "Housing · park courtyard", "Reels", False),
 # 3D
 "fallout24": ("h", "Fallout · Курьер", "Кинематографичная 3D-сцена", "Fallout · The Courier", "Cinematic 3D scene", True),
 "jj_ramen": ("h", "Minecraft · рамен", "3D-анимация для YouTube", "Minecraft · ramen", "3D animation for YouTube", True),
 "boiro": ("h", "Тру-крайм · эпизод", "2D-анимация · эпизод 6 мин", "True crime · episode", "2D animation · 6-min episode", True),
 "gf": ("h", "Гравити Фолз · фан-эпизод", "Анимационный эпизод · 9 мин", "Gravity Falls · fan episode", "Animated episode · 9 min", True),
 "orca": ("h", "Косатки", "Генеративное видео", "Orcas", "Generative video", False),
 "kv3d_school": ("v", "Кватум · Школа", "3D-реклама", "Kvatum · School", "3D ad", False),
 "kv3d_brutal": ("v", "Кватум · Брутальный", "Персонажная анимация", "Kvatum · Brutal", "Character animation", False),
 "hank": ("v", "Blender · 3D-история", "3D-история · Shorts", "Blender · 3D story", "3D story · Shorts", False),
 "icecream": ("v", "Roblox · фабрика мороженого", "3D-анимация · Shorts", "Roblox · ice-cream factory", "3D animation · Shorts", False),
 # motion & ads
 "zhk": ("h", "ЖК · межевание участков", "3D-визуализация", "Housing · land plots", "3D visualisation", False),
 "iceberg": ("h", "Айсберг животных", "Инфографика", "Animal iceberg", "Infographic", True),
 "kv780": ("v", "Кватум · 780 дней", "Моушн-реклама", "Kvatum · 780 days", "Motion ad", False),
 "kvtroyan": ("v", "Кватум · Троян", "Моушн-реклама", "Kvatum · Trojan", "Motion ad", False),
 "kvkent": ("v", "Кватум · Кент орёт", "Моушн-реклама", "Kvatum · Kent yells", "Motion ad", False),
 "kvvoice": ("v", "Кватум · как летит голос", "Моушн-инфографика", "Kvatum · how a voice travels", "Motion infographic", False),
 "kvmeet": ("v", "Кватум · Встречи", "Продуктовый ролик", "Kvatum · Meet", "Product video", False),
 "vw": ("v", "Volkswagen · автосалон", "Моушн-реклама", "Volkswagen · car dealer", "Motion ad", False),
 "panel": ("v", "Панелькомплект", "3D-реклама", "Panelkomplekt", "3D ad", False),
 "shade_v": ("v", "Шейд · пиксель-арт", "Пиксельная анимация", "Shade · pixel art", "Pixel animation", False),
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
