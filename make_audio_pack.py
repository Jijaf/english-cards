#!/usr/bin/env python3
"""Генерация аудио-пака: озвучка всех слов и примеров из index.html в папку audio/.

Запуск на компьютере (нужен интернет и Python 3):
    pip install gTTS
    python make_audio_pack.py

Потом загрузите папку audio/ в репозиторий (через git, не через веб-интерфейс: там лимит 100 файлов за раз)
и в приложении: Настройки -> адрес аудио-пака -> ./audio/
Скрипт можно запускать повторно: уже готовые файлы пропускаются.
"""
import json, re, sys, time, pathlib
from concurrent.futures import ThreadPoolExecutor
from gtts import gTTS

HERE = pathlib.Path(__file__).parent
OUT = HERE / 'audio'
OUT.mkdir(exist_ok=True)

def slug(t):  # та же функция, что slugifyAudioText в index.html
    return re.sub(r'[^a-z0-9]+', '_', t.strip().lower()).strip('_')[:64]

html = (HERE / 'index.html').read_text(encoding='utf-8')
start = html.index('const DEFAULT_A = [')
end = html.index('\n];', start)
texts = {}
for line in html[start:end].split('\n')[1:]:
    line = line.strip().rstrip(',')
    if not line:
        continue
    row = json.loads(line)
    for t in (row[1], row[5]):          # слово и пример
        if t and slug(t):
            texts.setdefault(slug(t), t.strip())

todo = [(k, t) for k, t in texts.items() if not (OUT / (k + '.mp3')).exists()]
print(f'Всего: {len(texts)}, осталось сгенерировать: {len(todo)}')

def work(item):
    key, text = item
    for attempt in range(5):
        try:
            gTTS(text=text, lang='en').save(str(OUT / (key + '.mp3')))
            return True
        except Exception as e:
            time.sleep(2 * (attempt + 1))
    print('не удалось:', text, file=sys.stderr)
    return False

done = 0
with ThreadPoolExecutor(max_workers=4) as ex:
    for ok in ex.map(work, todo):
        done += 1
        if done % 100 == 0:
            print(f'{done}/{len(todo)}')
print('Готово. Папка:', OUT)
