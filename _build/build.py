"""Builds index.html (ru) and en.html from data.py. Run: python _build/build.py"""
import html, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import W, SECTIONS, CHANNELS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = os.path.join(ROOT, "media")
NB = " "

def v(name):
    p = os.path.join(MEDIA, name)
    return f"media/{name}?v={int(os.path.getmtime(p))}"

_dur = {}
def dur(i):
    if i not in _dur:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              os.path.join(MEDIA, i + ".mp4")], capture_output=True, text=True).stdout
        s = round(float(out.strip() or 0))
        _dur[i] = f"{s // 60}:{s % 60:02d}"
    return _dur[i]

def num(n, unit):
    """One format for every figure: accent number + plain unit, no plus signs."""
    sep = "" if unit in ("K", "M") else NB
    return f'<span class="n"><i>{n}</i>{sep}{unit}</span>' if unit else f'<span class="n"><i>{n}</i></span>'

L = {
 "ru": dict(
  lang="ru", file="index.html", other="en.html", other_lang="en", other_btn="EN", other_label="English version",
  title="Айнур Исмагилов — монтаж и 3D-анимация",
  desc="Портфолио: монтаж говорящей головы, 3D-анимация в Blender и моушн-реклама. Шоурил и работы для экспертов, брендов и YouTube.",
  nav=[("edit", "Монтаж"), ("anim", "3D"), ("ads", "Реклама"), ("channels", "YouTube"), ("about", "Обо мне"), ("contact", "Контакты")],
  write="Написать", role="Айнур Исмагилов · удалённо", name="Монтаж и<br><span class=nw>3D-анимация</span>",
  lead="Монтирую Reels и YouTube для экспертов, анимирую персонажей и сцены в Blender — для брендов и YouTube-каналов.",
  tg="Написать в Telegram", see="Смотреть работы",
  reel="Шоурил 2026", reel_sub="", reel_aria="Смотреть шоурил со звуком",
  pause="Пауза шоурила", playr="Запустить шоурил",
  stats=[(num("1,5", "млн"), "просмотров на YouTube", "channels"),
         (num("870", "тыс."), "просмотров 3D-анимации на трёх каналах", "channels"),
         (num("683", "тыс."), "просмотров документального проекта", "docs")],
  clients_h="Клиенты и заказчики", clients=["Голосовой мессенджер", "Автосалон", "Производитель сэндвич-панелей", "Онлайн-школа", "Психологи и эксперты", "Агентство недвижимости"],
  works_n=lambda n: f"{n} {'работ' if n % 10 in (5,6,7,8,9,0) or 11 <= n % 100 <= 14 else ('работа' if n % 10 == 1 else 'работы')}",
  frag="фрагмент", watch="Смотреть",
  docs_h="Документальный проект", docs_lead="Длинные фильмы для YouTube.",
  docs_stat=num("683", "тыс."), docs_unit="просмотров", docs_p="36 фильмов по 40–70 минут для англоязычного YouTube-канала · проект под NDA, фрагменты покажу по запросу",
  foot_name="Айнур Исмагилов", avail="Свободен для новых проектов",
  steps_h="Как работаю", steps=["Бриф и референсы", "Черновой монтаж или аниматик", "Правки по комментариям", "Готовые файлы под площадку"],
  ch_h="YouTube-каналы", ch_lead="3D-анимация на потоке: ролики для трёх каналов.",
  ch_unit="просмотров", ch_aria="Канал {} на YouTube",
  svc_h="Что делаю", svc=[("Монтаж", ["Reels и Shorts", "Выпуски для YouTube", "Субтитры и графика в кадре"]),
                         ("3D и анимация", ["Персонажная анимация", "Сцены и эпизоды в Blender", "Ролики для каналов на потоке"]),
                         ("Моушн и реклама", ["Рекламные ролики", "Инфографика", "Продуктовые ролики"])],
  tools_h="Инструменты",
  about_h="Обо мне",
  about_big="Делаю ролики целиком — от раскадровки до монтажа и звука.",
  about_p=["Мне 24, живу в Уфе. Больше года занимаюсь монтажом, 3D-анимацией и моушн-графикой: Reels и YouTube для экспертов, ролики для брендов и YouTube-каналов.",
           "Делал видео-инфографику для онлайн-школы программирования Hexlet и ролики для сети детских анимационных YouTube-каналов до 170 тыс. подписчиков. Лучший мой Shorts набрал 127 тыс. просмотров.",
           "До анимации два года был разработчиком в «Роснефти» и сделал программу для геологов, которой пользуются до сих пор. Поэтому быстро осваиваю новые инструменты и спокойно отношусь к правкам и срокам."],
  about_tools="Blender · After Effects · DaVinci Resolve · CapCut",
  cta_h="Нужен монтажёр или 3D-аниматор?", cta_p="Отвечаю в течение дня. Готов сделать тестовое задание.",
  links=[("https://t.me/dolkg", "Telegram", "@dolkg"), ("https://www.behance.net/sab39", "Behance", "5 проектов"),
         ("mailto:bruho2334@gmail.com", "Почта", "bruho2334@gmail.com"), ("tel:+79373506575", "Телефон", "+7 937 350-65-75")],
  foot="Сайт использует Яндекс Метрику и cookies для статистики посещений",
  close="Закрыть", prev="Предыдущее видео", next="Следующее видео", dialog="Просмотр видео", top="Наверх",
 ),
 "en": dict(
  lang="en", file="en.html", other="index.html", other_lang="ru", other_btn="RU", other_label="Русская версия",
  title="Ainur Ismagilov — video editing & 3D animation",
  desc="Portfolio: talking-head editing, 3D animation in Blender and motion ads. Showreel and work for experts, brands and YouTube.",
  nav=[("edit", "Editing"), ("anim", "3D"), ("ads", "Ads"), ("channels", "YouTube"), ("about", "About"), ("contact", "Contact")],
  write="Contact", role="Ainur Ismagilov · remote", name="Video editing<br>&amp; 3D animation",
  lead="I edit Reels and YouTube for experts and animate characters and scenes in Blender — for brands and YouTube channels.",
  tg="Message on Telegram", see="See the work",
  reel="Showreel 2026", reel_sub="", reel_aria="Watch the showreel with sound",
  pause="Pause showreel", playr="Play showreel",
  stats=[(num("1.5", "M"), "views on YouTube", "channels"),
         (num("870", "K"), "views of 3D animation on three channels", "channels"),
         (num("683", "K"), "views of a documentary project", "docs")],
  clients_h="Clients", clients=["Voice messenger", "Car dealership", "Sandwich-panel maker", "Online school", "Psychologists & experts", "Real-estate agency"],
  works_n=lambda n: f"{n} works",
  frag="excerpt", watch="Watch",
  docs_h="Documentary project", docs_lead="Long-form films for YouTube.",
  docs_stat=num("683", "K"), docs_unit="views", docs_p="36 films of 40–70 minutes for an English-language YouTube channel · under NDA, excerpts on request",
  foot_name="Ainur Ismagilov", avail="Open to new projects",
  steps_h="How I work", steps=["Brief and references", "Rough cut or animatic", "Revisions from your notes", "Final files for each platform"],
  ch_h="YouTube channels", ch_lead="3D animation at volume: videos for three channels.",
  ch_unit="views", ch_aria="{} channel on YouTube",
  svc_h="What I do", svc=[("Editing", ["Reels and Shorts", "YouTube episodes", "Captions and on-screen graphics"]),
                         ("3D & animation", ["Character animation", "Scenes and episodes in Blender", "Videos for channels at volume"]),
                         ("Motion & ads", ["Ad spots", "Infographics", "Product videos"])],
  tools_h="Tools",
  about_h="About",
  about_big="I make videos end to end — from storyboard to edit and sound.",
  about_p=["I’m 24 and based in Ufa, Russia. For over a year I’ve been doing editing, 3D animation and motion graphics: Reels and YouTube for experts, videos for brands and YouTube channels.",
           "I made video infographics for the Hexlet coding school and videos for a network of kids’ animation YouTube channels with up to 170K subscribers. My best Short reached 127K views.",
           "Before animation I spent two years as a developer at Rosneft and built a tool for geologists that is still in use. So I pick up new tools fast and stay calm about revisions and deadlines."],
  about_tools="Blender · After Effects · DaVinci Resolve · CapCut",
  cta_h="Need a video editor or 3D animator?", cta_p="I reply within a day. Happy to do a test task.",
  links=[("https://t.me/dolkg", "Telegram", "@dolkg"), ("https://www.behance.net/sab39", "Behance", "5 projects"),
         ("mailto:bruho2334@gmail.com", "Email", "bruho2334@gmail.com"), ("tel:+79373506575", "Phone", "+7 937 350-65-75")],
  foot="This site uses Yandex Metrica and cookies for visit statistics",
  close="Close", prev="Previous video", next="Next video", dialog="Video player", top="Back to top",
 ),
}
TOOLS = ["Blender", "After Effects", "DaVinci Resolve", "CapCut", "Seedance", "Veo · Kling", "Midjourney"]
CH_EN = {"420": "420", "238": "238", "214": "214"}

def card(i, t):
    o, rt, rn, et, en, frag = W[i]
    title, note = (rt, rn) if t["lang"] == "ru" else (et, en)
    if o == "h":
        srcset, sizes, w, h = f'{v(i+"-s.jpg")} 640w, {v(i+".jpg")} 1280w', "(max-width:560px) 100vw, 640px", 1280, 720
    else:
        srcset, sizes, w, h = f'{v(i+"-s.jpg")} 480w, {v(i+".jpg")} 720w', "(max-width:560px) 50vw, 320px", 720, 1280
    tag = f'<span class="tag">{t["frag"]}</span>' if frag else ""
    e = html.escape
    return (f'<button class="card {o}" type="button" data-src="{v(i+".mp4")}" data-title="{e(title)}" '
            f'aria-label="{t["watch"]}: {e(title)}">'
            f'<span class="media"><img src="{v(i+".jpg")}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="" loading="lazy">'
            f'<video muted loop playsinline preload="none" data-src="{v(i+".mp4")}"></video>'
            f'<span class="dur">{dur(i)}</span><span class="play" aria-hidden="true"></span></span>'
            f'<span class="cap"><b>{e(title)}</b></span></button>')

def row(kind, ids, t):
    if kind == "feat":
        return (f'<div class="row feat">{card(ids[0], t)}<div class="side">{card(ids[1], t)}{card(ids[2], t)}</div></div>')
    if kind == "rail":
        return (f'<div class="rail"><div class="track">' + "".join(card(i, t) for i in ids) +
                f'</div><div class="rail-ui"><span class="bar"><i></i></span>'
                f'<button class="ra prev" type="button" aria-label="{t["prev"]}">‹</button>'
                f'<button class="ra next" type="button" aria-label="{t["next"]}">›</button></div></div>')
    return f'<div class="row {kind}">' + "".join(card(i, t) for i in ids) + "</div>"

def sec_head(n, title, lead, count):
    return (f'<div class="sh"><span class="no">{n:02d}</span><h2>{title}</h2>' +
            (f'<p>{lead}</p>' if lead else '')+f'{f"<span class=cnt>{count}</span>" if count else ""}</div>')

def page(t):
    ru = t["lang"] == "ru"
    secs = []
    for n, (sid, rh, eh, rl, el, rows) in enumerate(SECTIONS, 1):
        cnt = sum(len(r[1]) for r in rows)
        body = "".join(row(k, ids, t) for k, ids in rows)
        secs.append(f'<section class="sec" id="{sid}">{sec_head(n, rh if ru else eh, "", "")}{body}</section>')
    n = len(SECTIONS)
    docs = (f'<section class="sec" id="docs">{sec_head(n+1, t["docs_h"], "", "")}'
            f'<div class="nda"><img src="{v("docs_bg.jpg")}" width="1280" height="400" alt="" loading="lazy">'
            f'<div class="nda-in"><div class="big">{t["docs_stat"]} <small>{t["docs_unit"]}</small></div><p>{t["docs_p"]}</p></div></div></section>')
    ch_cards = []
    for url, img, o, k, name, rsub, esub in CHANNELS:
        w, h = (960, 540) if o == "h" else (540, 960)
        stat = num(k, "тыс.") if ru else num(k, "K")
        ch_cards.append(f'<a class="card {o} chan" href="{url}" target="_blank" rel="noopener" aria-label="{t["ch_aria"].format(name)}">'
                        f'<span class="media"><img src="{v(img+".jpg")}" width="{w}" height="{h}" alt="" loading="lazy"><span class="yt" aria-hidden="true"></span></span>'
                        f'<span class="cap"><span class="big">{stat} <small>{t["ch_unit"]}</small></span><b>{name}</b><small>{rsub if ru else esub}</small></span></a>')
    chans = f'<section class="sec" id="channels">{sec_head(n+2, t["ch_h"], "", "")}<div class="row chans">{"".join(ch_cards)}</div></section>'

    nav = "".join(f'<li><a href="#{a}">{b}</a></li>' for a, b in t["nav"])
    stats = "".join(f'<a class="stat" href="#{h}"><span class="big">{a}</span><span class="lbl">{b}</span></a>' for a, b, h in t["stats"])
    clients = "".join(f"<li>{c}</li>" for c in t["clients"])
    svc = "".join(f'<div class="svc"><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for h, items in t["svc"])
    steps = "".join(f"<li>{x}</li>" for x in t["steps"])
    tools = "".join(f'<li>{x}</li>' for x in TOOLS)
    links = "".join(f'<a href="{u}"{"" if u.startswith(("mailto","tel")) else " target=_blank rel=noopener"}>{a}<span>{b}</span></a>' for u, a, b in t["links"])
    redirect = ("<script>try{if(localStorage.getItem('lang')==='en')location.replace('en.html')}catch(e){}</script>" if ru else "")
    js = JS.replace("__PAUSE__", t["pause"]).replace("__PLAY__", t["playr"])
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
{METRIKA}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="https://ainur3d.github.io/{v("reel.jpg")}">
<meta name="theme-color" content="#0a0a0c">
<link rel="alternate" hreflang="{t["other_lang"]}" href="{t["other"]}">
<link rel="preload" href="fonts/Unbounded-700.woff" as="font" type="font/woff" crossorigin>
{redirect}
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#edit">{t["see"]}</a>
<nav class="nav"><div class="wrap navin">
  <a class="logo" href="#top">{"Исмагилов Айнур" if ru else "Ainur Ismagilov"}</a>
  <ul>{nav}</ul>
  <div class="right"><a class="lang" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}" aria-label="{t["other_label"]}">{t["other_btn"]}</a><a class="ncta" href="https://t.me/dolkg" target="_blank" rel="noopener">{t["write"]}</a></div>
</div></nav>
<header class="hero" id="top">
  <div class="stage e3">
    <button class="reel" type="button" data-src="{v("reel.mp4")}" data-title="{t["reel"]}" data-note="{t["reel_sub"]}" aria-label="{t["reel_aria"]}" tabindex="-1">
      <img src="{v("reel.jpg")}" alt="" width="1280" height="720">
      <video src="{v("reel.mp4")}" muted playsinline autoplay preload="metadata"></video>
    </button>
    <div class="stage-copy">
      <div class="e1"><div class="avail"><span></span>{t["avail"]}</div><h1>{t["name"]}</h1></div>
      <div class="e2"><p>{t["lead"]}</p>
        <div class="btns"><a class="btn primary" href="https://t.me/dolkg" target="_blank" rel="noopener">{t["tg"]}</a><a class="btn glass" href="#edit">{t["see"]}</a></div></div>
    </div>
  </div>
  <div class="wrap">
    <div class="stats e4">{stats}</div>
  </div>
  <div class="wrap"><div class="mq-h e4">{t["clients_h"]}</div></div>
  <div class="marquee e4" aria-label="{t["clients_h"]}"><div class="mq"><ul>{clients}{clients}</ul><ul aria-hidden="true">{clients}{clients}</ul></div></div>
</header>
<div class="wrap">
  {"".join(secs)}
  {docs}
  {chans}
  <section class="sec about2" id="about">{sec_head(n+3, t["about_h"], "", "")}
    <div class="ab"><p class="ab-big">{t["about_big"]}</p><div class="ab-txt">{"".join(f"<p>{x}</p>" for x in t["about_p"])}<p class="ab-tools">{t["about_tools"]}</p></div></div>
  </section>
  <section class="contact" id="contact">
    <div class="cta"><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p><a class="btn dark" href="https://t.me/dolkg" target="_blank" rel="noopener">{t["tg"]}</a></div>
    <div class="links">{links}</div>
  </section>
  <footer><span>© 2026</span><small>{t["foot"]}</small></footer>
</div>
<button class="totop" type="button" aria-label="{t["top"]}">↑</button>
<div class="lb" role="dialog" aria-modal="true" aria-label="{t["dialog"]}">
  <button class="x" type="button" aria-label="{t["close"]}">×</button>
  <button class="nv pv" type="button" aria-label="{t["prev"]}">‹</button>
  <figure><video controls playsinline></video><figcaption><b></b><small></small></figcaption></figure>
  <button class="nv nx" type="button" aria-label="{t["next"]}">›</button>
</div>
<script>{js}</script>
</body>
</html>
'''

METRIKA = '''<!-- Yandex.Metrika counter -->
<script type="text/javascript">
    (function(m,e,t,r,i,k,a){
        m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};
        m[i].l=1*new Date();
        for (var j = 0; j < document.scripts.length; j++) {if (document.scripts[j].src === r) { return; }}
        k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)
    })(window, document,'script','https://mc.yandex.ru/metrika/tag.js?id=114912711', 'ym');

    ym(114912711, 'init', {ssr:true, webvisor:true, clickmap:true, ecommerce:"dataLayer", referrer: document.referrer, url: location.href, accurateTrackBounce:true, trackLinks:true});
</script>
<noscript><div><img src="https://mc.yandex.ru/watch/114912711" style="position:absolute; left:-9999px;" alt="" /></div></noscript>
<!-- /Yandex.Metrika counter -->'''

CSS = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(__file__), "app.js"), encoding="utf-8").read()

if __name__ == "__main__":
    for t in L.values():
        with open(os.path.join(ROOT, t["file"]), "w", encoding="utf-8", newline="\n") as f:
            f.write(page(t))
    print("built", ", ".join(t["file"] for t in L.values()))
