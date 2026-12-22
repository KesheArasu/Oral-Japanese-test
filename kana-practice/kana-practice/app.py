"""Build and serve Kana Practice using only Python's standard library."""
from pathlib import Path
import json
import argparse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import webbrowser

ROOT = Path(__file__).resolve().parent

def build():
    words = []
    for line in (ROOT / 'words.tsv').read_text(encoding='utf-8').splitlines():
        english, japanese, romaji = [part.strip() for part in line.split('\t')]
        words.append(dict(id=len(words), english=english, japanese=japanese,
                          romaji=romaji.split('|'), categories=['notes'], script='katakana' if japanese[0] >= 'ァ' else 'hiragana'))
    for line in (ROOT / 'extra-words.tsv').read_text(encoding='utf-8').splitlines():
        category, english, japanese, romaji = [part.strip() for part in line.split('\t')]
        existing = next((w for w in words if w['japanese'] == japanese), None)
        if existing:
            existing['categories'].append(category)
            continue
        words.append(dict(id=len(words), english=english, japanese=japanese,
                          romaji=romaji.split('|'), categories=[category],
                          script='katakana' if japanese[0] >= 'ァ' else 'hiragana'))
    for line in (ROOT / 'number-study.tsv').read_text(encoding='utf-8').splitlines():
        category, english, japanese, romaji = line.split('\t')
        existing = next((w for w in words if w['japanese'] == japanese), None)
        if existing:
            existing['categories'].append(category)
            existing['romaji'] = list(dict.fromkeys(existing['romaji'] + romaji.split('|')))
            continue
        words.append(dict(id=len(words), english=english, japanese=japanese, romaji=romaji.split('|'), categories=[category], script='katakana' if japanese[0] >= 'ァ' else 'hiragana'))
    for w in words:
        if w['japanese'] == 'じゅっさい':
            w['alternative'] = 'じっさい (jissai)'
        if w['japanese'] == 'はたち':
            w['alternative'] = 'にじゅっさい (nijussai) / にじっさい (nijissai)'
        if w['japanese'] == 'ミゴレン':
            w['alternative'] = 'やきそば (yakisoba)'
        if w['japanese'] == 'ナシゴレン':
            w['alternative'] = 'やきめし (yakimeshi)'
    assert len(words) >= 227
    assert len({w['japanese'] for w in words}) == len(words)
    base_count=len(words)
    kana='あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん'
    sounds='a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa wo n'.split()
    for offset,kind in [(0,'hiragana'),(96,'katakana')]:
        for letter,sound in zip(kana,sounds):
            words.append(dict(id=len(words),english='Write '+sound.upper(),japanese=chr(ord(letter)+offset),romaji=[sound],script=kind,categories=['basic',kind+'Basic']))
    from lessons import expand
    labels=expand(words)
    import re
    html=(ROOT/'template.html').read_text(encoding='utf8')
    for key,file in [('ANALYTICS','analytics.js'),('TEST2','test2.js'),('ORAL_HTML','oral.html'),('ORAL_JS','oral.js'),('ORAL_DATA','oral-data.json')]:
        html=html.replace('__'+key+'__',(ROOT/file).read_text(encoding='utf8'))
    html=html.replace('__WORDS__',json.dumps(words,ensure_ascii=False)).replace('__LABELS__',json.dumps(labels,ensure_ascii=False))
    options=''
    for group,keys in labels.items():
        options+=f'<optgroup label="{group}">'
        for key,title in keys.items():
            count=sum((key=='all' or w['script']==key) and 'basic' not in w['categories'] or key in w['categories'] for w in words)
            assert count,key
            options+=f'<option value="{key}">{title} · {count}</option>'
        options+='</optgroup>'
    html=re.sub(r'<select id="script">.*?</select>', '<select id="script">'+options+'</select>',html)
    html=html.replace('227 entries</span>',f'{len(words)-92} entries</span>')
    (ROOT / 'index.html').write_text(html, encoding='utf-8')
    return words

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--build', action='store_true')
    parser.add_argument('--no-browser', action='store_true')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    words = build()
    if args.build:
        print(f'Built {len(words)} unique entries.')
    else:
        server = ThreadingHTTPServer(('127.0.0.1', args.port), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
        url = f'http://127.0.0.1:{args.port}'
        print(f'Kana Practice: {url}', flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.server_close()
