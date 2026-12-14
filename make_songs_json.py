# Run in the folder that contains your "audio" folder:  python3 make_songs_json.py
# It writes songs.json with one entry per audio file:
#   {"file": "Epitaph of Seikilos.wav", "genre": "", "composer": "", "title": "Epitaph of Seikilos"}
# Open songs.json and fill in "genre" (and "composer" if there is one).
# Re-running keeps anything you already filled in and only adds new files.
import json, os, re
exts = ('.mp3', '.m4a', '.wav', '.ogg', '.aac', '.flac')
old = {}
if os.path.exists('songs.json'):
    with open('songs.json', encoding='utf-8') as f:
        for e in json.load(f):
            if isinstance(e, dict) and 'file' in e:
                old[e['file']] = e
out = []
for name in sorted(f for f in os.listdir('audio') if f.lower().endswith(exts)):
    if name in old:
        out.append(old[name]); continue
    base = os.path.splitext(name)[0]
    parts = [p.strip() for p in re.split(r'\s+[-\u2010-\u2015\u2212]\s+', base) if p.strip()]
    genre, composer = (parts[0], parts[1]) if len(parts) >= 2 else ('', '')
    out.append({'file': name, 'genre': genre, 'composer': composer, 'title': base})
with open('songs.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
missing = [e['file'] for e in out if not e.get('genre')]
print(len(out), 'songs written to songs.json')
if missing:
    print(len(missing), 'still need a genre:', ', '.join(missing[:5]) + ('...' if len(missing) > 5 else ''))