# Builds the picture albums. To add one: add a block to ALBUMS, then run  python make_albums.py
# Each picture is (file name in the source folder, caption). The first picture is the album cover unless 'cover' names another.
import os, json
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'ElementaraChronicles', 'perfect-digestion')
ALBUMS = [
    dict(id='holidays', name='Holidays and seasons', line='Festivals, feasts and a year of good excuses to get together.',
         src='standalone-and-holiday-art-v1/art/original', cover='17-harvest-picnic-v1.png', pics=[
        ('13-new-year-fireworks-v1.png', 'New Year: A Sky Full of Wishes'),
        ('14-valentine-ren-veyra-v1.png', 'Valentine: A Gift of Embers'),
        ('18-emerald-festival-v2.png', 'Emerald Festival: A Lucky Toast'),
        ('15-spring-garlands-v1.png', 'Spring: A Crown of New Leaves'),
        ('16-summer-shore-v1.png', 'Summer: A Day Off'),
        ('19-starlight-lanterns-v1.png', 'Starlight: Wishes Above the River'),
        ('17-harvest-picnic-v1.png', 'Harvest: Something Worth Sharing'),
        ('12-halloween-trick-or-treat-v2.png', 'Halloween: One More Door'),
        ('20-miso-pumpkin-patch-v1.png', 'Misora: Pumpkin Magic'),
        ('11-christmas-gifts-v2.png', 'Christmas Morning: Opening Gifts'),
        ('10-centerfold-winter-feast-v1.png', 'The Winter Table')]),
    dict(id='selfies', name='Selfies', line='The girls in our world, with one phone between them.',
         src='modern-girls-party-art-v1/art/original', cover='12-selfie-aeris-selene-miso-v1.png', pics=[
        ('05-selfie-all-slumber-v1.png', "Girls' Night: Everyone in Frame"),
        ('06-selfie-veyra-nyssara-v1.png', 'Veyra and Nyssara at the Cafe'),
        ('08-selfie-liora-selene-v1.png', 'Liora and Selene at the Garden Cafe'),
        ('12-selfie-aeris-selene-miso-v1.png', 'Aeris, Selene and Misora Go Shopping'),
        ('11-selfie-veyra-tessara-aeris-v1.png', 'Veyra, Tessara and Aeris on the Rooftop'),
        ('10-selfie-nyssara-liora-miso-v1.png', "Nyssara, Liora and Misora's Sleepover"),
        ('09-selfie-miso-veyra-v1.png', 'Misora and Veyra at Sunset'),
        ('07-selfie-tessara-aeris-v1.png', 'Tessara and Aeris by the Pool'),
        ('04-selfie-all-beach-v1.png', 'Beach Day: Everyone in Frame')]),
    dict(id='sports', name='Sports', line='Seven very strong women. Very breakable equipment.',
         src='girls-sports-comedy-art-v1/art/original', cover='01-basketball-rim-v1.png', pics=[
        ('01-basketball-rim-v1.png', 'Basketball: One Dunk Too Many'),
        ('02-tennis-strings-v1.png', 'Tennis: String Theory'),
        ('03-pickleball-paddle-v3.png', 'Pickleball: A Little Too Much Power'),
        ('04-gymnastics-ribbon-v2.png', 'Gymnastics: Ribbon Rescue'),
        ('05-powerlifting-bar-v2.png', 'Powerlifting: Barbell Problems'),
        ('06-skiing-snowmelt-v1.png', 'Skiing: Too Warm for Winter'),
        ('07-football-dummy-v1.png', 'Football: Dummy Down')]),
    dict(id='parties', name='Beach, pool and slumber party', line='Sun, snacks and one very late movie night.',
         src='modern-girls-party-art-v1/art/original', cover='03-slumber-party-v1.png', pics=[
        ('01-present-day-beach-v1.png', "Girls' Beach Day"),
        ('02-swim-party-v1.png', 'Pool Party: Summer Splash'),
        ('03-slumber-party-v1.png', "Girls' Night: Slumber Party")]),
    dict(id='bathhouse', name='Bathhouse getaway', line='Hot springs, good company and tea afterward.',
         src='japanese-bathhouse-art-v1/art/original', cover='03-yukata-lounge-v1.png', pics=[
        ('01-lantern-garden-onsen-v3.png', 'Lantern Garden Onsen'),
        ('02-hinoki-bathhouse-v2.png', 'Hinoki Bathhouse Afternoon'),
        ('03-yukata-lounge-v1.png', 'Yukata and Tea After the Bath')]),
]
out = []
for a in ALBUMS:
    d = os.path.join(HERE, 'art', a['id']); os.makedirs(d, exist_ok=True); pics = []
    for f, cap in a['pics']:
        im = Image.open(os.path.join(ROOT, a['src'], f)).convert('RGB'); n = os.path.splitext(f)[0]
        im.save(f'{d}/{n}.webp', quality=86, method=5)
        s = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS); s.save(f'{d}/{n}-s.webp', quality=78, method=5)
        pics.append([f'art/{a["id"]}/{n}-s.webp', cap, f'art/{a["id"]}/{n}.webp', *s.size])
        if f == a.get('cover', a['pics'][0][0]): cover = pics[-1][2]
    out.append(dict(id=a['id'], name=a['name'], line=a['line'], cover=cover, pics=pics)); print(a['name'], len(pics))
open(os.path.join(HERE, 'albums.js'), 'w', encoding='utf8', newline='\n').write('// Written by make_albums.py\nconst ALBUMS = ' + json.dumps(out, indent=1, ensure_ascii=False) + ';\n')
