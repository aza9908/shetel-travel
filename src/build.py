import json, html, os, re
E = html.escape
OUT = '../public'

ICON = {
 'clock': '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-clock3 lucide-clock-3" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M12 6v6h4"></path></svg>',
 'users': '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-users-round" aria-hidden="true"><path d="M18 21a8 8 0 0 0-16 0"></path><circle cx="10" cy="8" r="5"></circle><path d="M22 20c0-3.37-2-6.5-4-8a5 5 0 0 0-.45-8.3"></path></svg>',
 'pin': '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map-pin" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"></path><circle cx="12" cy="10" r="3"></circle></svg>',
 'pin19': '<svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map-pin" aria-hidden="true"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"></path><circle cx="12" cy="10" r="3"></circle></svg>',
 'arrow': '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-right" aria-hidden="true"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>',
 'cal': '<svg xmlns="http://www.w3.org/2000/svg" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-calendar-days" aria-hidden="true"><path d="M8 2v3"></path><path d="M16 2v3"></path><rect x="3" y="3" width="18" height="18" rx="2"></rect><path d="M3 9h18"></path><path d="M8 13h.01"></path><path d="M12 13h.01"></path><path d="M16 13h.01"></path><path d="M8 17h.01"></path><path d="M12 17h.01"></path><path d="M16 17h.01"></path></svg>',
 'cal15': '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-calendar-days" aria-hidden="true"><path d="M8 2v3"></path><path d="M16 2v3"></path><rect x="3" y="3" width="18" height="18" rx="2"></rect><path d="M3 9h18"></path><path d="M8 13h.01"></path><path d="M12 13h.01"></path><path d="M16 13h.01"></path><path d="M8 17h.01"></path><path d="M12 17h.01"></path><path d="M16 17h.01"></path></svg>',
 'foot': '<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-footprints" aria-hidden="true"><path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z"></path><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z"></path><path d="M16 17h4"></path><path d="M4 13h4"></path></svg>',
 'gift': '<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-gift" aria-hidden="true"><rect x="3" y="8" width="18" height="4" rx="1"></rect><path d="M12 8v13"></path><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"></path><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"></path></svg>',
}

HEADER = '''<a class="skip-link" href="#main">К содержанию</a><header class="site-header {cls}"><div class="frame header-inner"><div class="brand-lockup"><a class="brand" href="/" aria-label="Shetel Travel, на главную"><span class="brand-globe" aria-hidden="true"><i></i><b></b></span><span class="wordmark">Shetel <span>Travel</span></span></a><span class="brand-descriptor">Туристическое<br/>агентство</span></div><nav class="desktop-nav" aria-label="Основное меню"><a href="/countries">Страны</a><a href="/planner">Подбор тура</a><a href="/compare">Сравнение</a><a href="/cruises">Круизы</a></nav><a class="header-enquiry" href="/account"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-user-round" aria-hidden="true"><circle cx="12" cy="8" r="5"></circle><path d="M20 21a8 8 0 0 0-16 0"></path></svg>Кабинет</a><button type="button" class="menu-toggle" aria-controls="mobile-menu" aria-expanded="false" aria-label="Открыть меню"><svg xmlns="http://www.w3.org/2000/svg" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-menu" aria-hidden="true"><path d="M4 5h16"></path><path d="M4 12h16"></path><path d="M4 19h16"></path></svg></button></div></header>'''

FOOTER = '''<footer class="footer"><div class="frame"><div class="footer-top"><div><a class="brand" href="/" aria-label="Shetel Travel, на главную"><span class="brand-globe" aria-hidden="true"><i></i><b></b></span><span class="wordmark">Shetel <span>Travel</span></span></a><p>Туристическое агентство</p></div><nav aria-label="Меню в подвале"><a href="/countries">Страны</a><a href="/planner">Подбор тура</a><a href="/compare">Сравнение</a><a href="/cruises">Круизы</a><a href="/account">Личный кабинет</a><a href="/photos">Авторы фотографий</a><a href="/request">Тестовая заявка</a></nav></div><div class="footer-base"><span>© 2026 Shetel Travel</span><a href="/privacy">О данных кабинета</a></div></div></footer>'''

WA = 'https://wa.me/77000999193'


def page(path, title, desc, img, main):
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} · Shetel Travel</title><link rel="canonical" href="https://shetel-travel-kz.web.app{path}"><meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(title)} · Shetel Travel"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="https://shetel-travel-kz.web.app/images/{img}.webp"><link rel="icon" href="/icon.png"><link rel="stylesheet" href="/assets/site-IF55BJ5O.css"></head><body><div id="site" data-page="{path}">{HEADER.format(cls="header-overlay")}<main id="main">{main}</main>{FOOTER}</div><script src="/assets/shetel-extra.js" defer></script></body></html>'''


def hero(t, country=False):
    tags = ''.join(f'<span>{ICON[i]}{E(x)}</span>' for i, x in t['tags'])
    if t.get('price_tag'):
        tags += f'<a href="#price">{E(t["price_tag"])}</a>'
    return f'''<section class="detail-hero{' country-hero' if country else ''}"><picture class="detail-photo"><source media="(max-width: 600px)" srcset="/images/{t['img']}-mobile.webp"><img class="detail-cover" src="/images/{t['img']}.webp" alt="{E(t['alt'])}" fetchpriority="high"></picture><div class="hero-shade" aria-hidden="true"></div><div class="frame detail-heading"><nav class="breadcrumbs" aria-label="Хлебные крошки"><a href="/countries">Все страны</a><span>/</span><span>{E(t['region'])}</span></nav><h1>{E(t['name'])}</h1><p class="hero-subtitle">{E(t['subtitle'])}</p><div class="detail-tags">{tags}</div></div></section>'''


def ul(items):
    return '<ul>' + ''.join(f'<li>{E(i)}</li>' for i in items) + '</ul>'


def journey(t):
    days = ''.join(f'<li id="day-{n}"><span class="program-days">День {n}</span><div><h3>{E(h)}</h3><p>{E(p)}</p></div></li>' for n, (h, p) in enumerate(t['days'], 1))
    countries = ''.join(f'<a href="{u}">{E(n)}</a>' for n, u in t['countries'])
    dates = ''
    if t.get('dates'):
        dates = '<div class="pace-note">' + ICON['cal'] + '<div><h3>Даты вылетов</h3><p>' + '<br>'.join(E(d) for d in t['dates']) + '</p></div></div>'
    gift = ''
    if t.get('gift'):
        gift = f'<div class="pace-note">{ICON["gift"]}<div><h3>{E(t["gift"][0])}</h3><p>{E(t["gift"][1])}</p></div></div>'
    aside_price = f'<h2 class="tour-price">{E(t["price"])}</h2><p class="offer-basis">{E(t["price_note"])}</p>'
    deposit = ''
    if t.get('aside_row'):
        deposit = f'<div class="offer-deposit"><span>{E(t["aside_row"][0])}</span><strong>{E(t["aside_row"][1])}</strong></div>'
    main = hero(t) + f'''<div class="frame route-layout published-layout"><article><p class="eyebrow section-label"><i aria-hidden="true"></i>Программа Shetel Travel</p><h2>О маршруте</h2><p class="route-lead">{E(t['lead'])}</p><div class="route-path">{ICON['pin19']}<span>{E(t['route'])}</span></div><dl class="route-endpoints"><div><dt>Начало поездки</dt><dd>{E(t['start'])}</dd></div><div><dt>Возвращение</dt><dd>{E(t['end'])}</dd></div></dl><nav class="country-links" aria-label="Страны маршрута">{countries}</nav><h2 class="program-title" id="program">Программа по дням</h2><ol class="program-list">{days}</ol><div class="pace-note">{ICON['foot']}<div><h3>Темп поездки</h3><p>{E(t['pace'])}</p></div></div>{gift}{dates}<section class="program-terms" aria-labelledby="terms-heading"><h2 id="terms-heading">Условия поездки</h2><div class="program-terms-grid"><section><h3>Входит в стоимость</h3>{ul(t['incl'])}</section><section><h3>Оплачивается отдельно</h3>{ul(t['excl'])}</section></div></section></article><aside class="request-aside" id="price"><p class="eyebrow section-label"><i aria-hidden="true"></i>Стоимость тура</p>{aside_price}{deposit}<p>{E(t['aside_text'])}</p><a class="button button-lime" href="{WA}" target="_blank" rel="noopener noreferrer">Забронировать в WhatsApp</a><a class="offer-secondary" href="#terms-heading">Что входит в стоимость</a><div class="offer-tools"><a href="/request">Открыть тестовую заявку</a></div></aside></div><div class="frame more-journeys"><a href="/countries">Все страны</a><a href="{t['next'][1]}">Ещё один маршрут · {E(t['next'][0])}</a></div>'''
    return page(f"/journeys/{t['slug']}", f"{t['name']}. {t['subtitle']}", t['lead'], t['img'], main)


def country(t):
    stops = ''.join(f'<li><a href="/journeys/{t["slug"]}#day-{n}"><span class="program-days">День {n}</span><div><h3>{E(h)}</h3><p>{E(p)}</p></div>{ICON["arrow"]}</a></li>' for n, (h, p) in ((n, t['days'][n-1]) for n in t['stop_days']))
    c = dict(t, tags=[('pin', t['location'])], price_tag=None)
    main = hero(c, True) + f'''<div class="frame route-layout country-layout"><article><p class="eyebrow section-label"><i aria-hidden="true"></i>Все {t['ndays']} дней маршрута</p><h2>Что ждёт в поездке</h2><p class="route-lead">{E(t['lead'])}</p><ul class="country-stops">{stops}</ul></article><aside class="request-aside country-offer"><p class="eyebrow section-label"><i aria-hidden="true"></i>Тур агентства</p><h2>{E(t['subtitle'])}</h2><p class="country-duration">{ICON['clock']}{E(t['duration'])} · {E(t['format'])}</p><div class="country-price"><strong>{E(t['price'])}</strong><span>{E(t['price_note'])}</span></div><a href="/journeys/{t['slug']}" class="button button-lime">Смотреть весь тур {ICON['arrow'].replace('18', '17')}</a><a class="offer-secondary" href="/journeys/{t['slug']}#program">Программа по дням</a></aside></div><div class="frame more-journeys"><a href="/countries">Все страны</a><a href="/planner">Подобрать поездку</a></div>'''
    return page(f"/countries/{t['cslug']}", f"{t['name']}. {t['subtitle']}", t['lead'], t['img'], main)


TOURS = json.load(open('tours.json', encoding='utf-8'))


def write(rel, s):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)


for t in TOURS:
    write(f"journeys/{t['slug']}.html", journey(t))
    write(f"countries/{t['cslug']}.html", country(t))

# data for the catalog cards injected on / and /countries
cards = [{'href': f"/countries/{t['cslug']}", 'img': f"/images/{t['img']}-card.webp", 'alt': t['alt'], 'region': t['region'],
          'name': t['card_name'], 'kind': t['format_card'], 'caption': t['subtitle'], 'meta': t['duration'].split(' /')[0], 'price': t['card_price'],
          'thumb': f"/images/{t['img']}-card.webp"} for t in TOURS]
js = open('extra.js', encoding='utf-8').read().replace('__CARDS__', json.dumps(cards, ensure_ascii=False))
write('assets/shetel-extra.js', js)
print('ok')
