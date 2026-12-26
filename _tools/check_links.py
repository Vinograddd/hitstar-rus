#!/usr/bin/env python3
"""Ежемесячная проверка ссылок на видео во всех колодах.

YouTube: запрос oEmbed — 200 значит видео живо и его можно встроить,
401/403 — встраивание запрещено, 404 — видео удалено или скрыто.
RUTUBE: запрос к открытому API — 404 значит видео удалено; затем запрос
настроек воспроизведения — если плеер не получает поток (например, видео
закрыто для показа за пределами России), ссылка тоже считается проблемной.

Результат пишется в report.md. Если есть проблемы, скрипт завершается
с кодом 1, и GitHub присылает владельцу письмо о неудачном запуске.
"""
import glob, json, os, sys, time, urllib.request, urllib.error, urllib.parse

UA = {'User-Agent': 'Mozilla/5.0 (hitstar-rus link check)'}


def status(url):
    """HTTP-код ответа; до трёх попыток при сбоях сети и 429/5xx."""
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < 2:
                time.sleep(10 * (attempt + 1)); continue
            return e.code
        except Exception:
            if attempt < 2:
                time.sleep(10); continue
            return 0
    return 0


def check_youtube(vid):
    u = 'https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(f'https://www.youtube.com/watch?v={vid}')
    c, info = get_json(u)
    print(f'  YT {vid} [{c}] «{(info or {}).get("title", "")[:70]}» — {(info or {}).get("author_name", "")}' if isinstance(info, dict) else f'  YT {vid} [{c}]')
    if c == 200: return None
    if c in (401, 403): return 'YouTube: встраивание запрещено'
    if c in (400, 404): return 'YouTube: видео удалено или скрыто'
    return f'YouTube: не удалось проверить (код {c})'


def get_json(url):
    """(HTTP-код, JSON или None)."""
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                return r.status, json.loads(r.read().decode('utf-8', 'replace'))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < 2:
                time.sleep(10 * (attempt + 1)); continue
            try: return e.code, json.loads(e.read().decode('utf-8', 'replace'))
            except Exception: return e.code, None
        except Exception:
            if attempt < 2:
                time.sleep(10); continue
            return 0, None
    return 0, None


def check_rutube(vid):
    c, info = get_json(f'https://rutube.ru/api/video/{vid}/')
    if c in (404, 410): return 'RUTUBE: видео удалено'
    if c == 403: return 'RUTUBE: видео закрыто'
    if c != 200: return f'RUTUBE: не удалось проверить (код {c})'
    title = (info or {}).get('title', '')
    pc, po = get_json(f'https://rutube.ru/api/play/options/{vid}/?no_404=true&referer=' + urllib.parse.quote('https://vinograddd.github.io/'))
    vb = (po or {}).get('video_balancer') if isinstance(po, dict) else None
    ok = bool(vb) and any(vb.get(k) for k in ('m3u8', 'default', 'json')) if isinstance(vb, dict) else False
    print(f'  RT {vid} [{pc}] {"OK " if ok else "НЕТ"} «{title[:60]}»' + ('' if ok else '  ' + json.dumps({k: po.get(k) for k in list(po)[:12]} if isinstance(po, dict) else po, ensure_ascii=False)[:400]))
    if ok: return None
    if pc == 0: return 'RUTUBE: не удалось проверить воспроизведение'
    return 'RUTUBE: видео не воспроизводится (нет потока у плеера)'


CHECK = {'youtube': check_youtube, 'rutube': check_rutube}

# DECKS="4,6" — проверить только эти колоды; EXTRA="id id" — дополнительно посмотреть ролики-кандидаты
only = [x.strip() for x in os.environ.get('DECKS', '').split(',') if x.strip()]
for vid in os.environ.get('EXTRA', '').split():
    fn = check_rutube if len(vid) == 32 else check_youtube
    print('кандидат', vid, fn(vid) or 'в порядке', flush=True)
    time.sleep(0.4)

problems, total = [], 0
for path in sorted(glob.glob('data/songs*.json')):
    num = os.path.basename(path)[5:-5].lstrip('-') or '1'
    if only and num not in only: continue
    deck = json.load(open(path, encoding='utf-8'))
    name = deck.get('deck', path)
    for s in deck['songs']:
        for src in s.get('sources', []):
            fn = CHECK.get(src.get('type'))
            if not fn: continue
            total += 1
            print(f"{num}/{s['card']} {s['artist']} — {s['title']}")
            err = fn(src['id'])
            if err:
                problems.append((name, s['card'], s['artist'], s['title'], err, src['id']))
            time.sleep(0.4)

# «не удалось проверить» — это сбой связи, а не пропавшее видео; такие строки отделяем
real = [p for p in problems if 'не удалось' not in p[4]]
unsure = [p for p in problems if 'не удалось' in p[4]]

lines = [f'# Проверка ссылок Hitstar RUS', '', f'Проверено ссылок: {total}. Проблем: {len(real)}.', '']
if real:
    lines += ['## Нужно заменить', '', '| Колода | Карта | Песня | Что случилось | ID |', '|---|---|---|---|---|']
    lines += [f'| {d} | {c} | {a} — «{t}» | {e} | `{i}` |' for d, c, a, t, e, i in real]
    lines.append('')
if unsure:
    lines += ['## Не удалось проверить (возможно, сбой связи)', '']
    lines += [f'- {d}, карта {c}: {a} — «{t}» ({e})' for d, c, a, t, e, i in unsure]
open('report.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
sys.exit(1 if real else 0)
