#!/usr/bin/env python3
"""Rebuild songs/songs.json and songs/songs.js from the files in the songs folder.
Run: python3 scripts/make_songs.py"""
import json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
d = os.path.join(here, '..', 'songs')
MEDIA = re.compile(r'\.(mp3|wav|m4a|ogg|flac|aac|mp4|m4v|webm|mkv|mov|avi|ogv|3gp)$', re.I)

if not os.path.isdir(d):
    print('No songs folder found, nothing to do.'); sys.exit(0)
files = [f for f in os.listdir(d) if MEDIA.search(f)]
if not files:
    print('No audio files in songs/, keeping the existing list.'); sys.exit(0)

titles = {}
try:
    with open(os.path.join(d, 'songs.json'), encoding='utf-8') as fh:
        titles = {s['file']: s['title'] for s in json.load(fh)}
except Exception:
    pass

def nice(f):
    t = re.sub(r'\.[^.]+$', '', f).replace('_', ' ')
    t = re.sub(r'^\d+[-. _]+', '', t)
    if not re.search(r'\s', t):
        t = ' '.join(w[:1].upper() + w[1:] for w in t.replace('-', ' ').split())
    return t

files.sort(key=lambda s: [int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)', s)])
songs = [{'file': f, 'title': titles.get(f) or nice(f)} for f in files]
text = json.dumps(songs, indent=2, ensure_ascii=False)
with open(os.path.join(d, 'songs.json'), 'w', encoding='utf-8') as fh: fh.write(text + '\n')
with open(os.path.join(d, 'songs.js'), 'w', encoding='utf-8') as fh: fh.write('window.ACRO_SONGS = ' + text + ';\n')
print('songs.json and songs.js updated: %d songs' % len(songs))
