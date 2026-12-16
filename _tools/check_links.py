#!/usr/bin/env python3
"""Ежемесячная проверка ссылок на видео во всех колодах.

YouTube: запрос oEmbed — 200 значит видео живо и его можно встроить,
401/403 — встраивание запрещено, 404 — видео удалено или скрыто.
RUTUBE: запрос к открытому API — 404 значит видео удалено.

Результат пишется в report.md. Если есть проблемы, скрипт завершается
с кодом 1, и GitHub присылает владельцу письмо о неудачном запуске.
"""
import glob, json, sys, time, urllib.request, urllib.error, urllib.parse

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
    c = status(u)
    if c == 200: return None
    if c in (401, 403): return 'YouTube: встраивание запрещено'
    if c in (400, 404): return 'YouTube: видео удалено или скрыто'
    return f'YouTube: не удалось проверить (код {c})'


def check_rutube(vid):
    c = status(f'https://rutube.ru/api/video/{vid}/')
    if c == 200: return None
    if c in (404, 410): return 'RUTUBE: видео удалено'
    if c == 403: return 'RUTUBE: видео закрыто'
    return f'RUTUBE: не удалось проверить (код {c})'


CHECK = {'youtube': check_youtube, 'rutube': check_rutube}

problems, total = [], 0
for path in sorted(glob.glob('data/songs*.json')):
    deck = json.load(open(path, encoding='utf-8'))
    name = deck.get('deck', path)
    for s in deck['songs']:
        for src in s.get('sources', []):
            fn = CHECK.get(src.get('type'))
            if not fn: continue
            total += 1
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
