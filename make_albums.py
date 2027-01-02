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
    # Pictures 23 and 32 are left out on purpose: they give away the chapter 22 twist.
    dict(id='action', name='Action', line='Fights, rescues and close calls from all three volumes. Spoilers ahead if you are still reading.',
         src='action-art-new-v1/art/original', cover='14-duel-veyra-seris.png', pics=[
        ('01-ren-pushes-misora-clear-v2.png', 'Chapter 1: Ren Pushes Misora Clear'),
        ('02-darrik-hits-ren.png', 'Chapter 1: Darrik Hits Ren'),
        ('03-vaelkor-s-first-swing-v2.png', "Chapter 5: Vaelkor's First Swing"),
        ('04-fire-does-not-stop-him.png', 'Chapter 5: Fire Does Not Stop Him'),
        ('05-holding-up-the-mine.png', 'Chapter 10: Holding Up the Mine'),
        ('06-the-bird-hits-the-bridge.png', 'Chapter 11: The Bird Hits the Bridge'),
        ('07-thunderbird-dive-v2.png', 'Chapter 11: Thunderbird Dive'),
        ('08-out-of-the-shadow.png', 'Chapter 17: Out of the Shadow'),
        ('09-the-leap-at-ren.png', 'Chapter 17: The Leap at Ren'),
        ('10-veyra-cuts-the-shadow.png', 'Chapter 17: Veyra Cuts the Shadow'),
        ('11-veyra-meets-the-first-guard.png', 'Chapter 20: Veyra Meets the First Guard'),
        ('12-tessara-breaks-the-charge.png', 'Chapter 20: Tessara Breaks the Charge'),
        ('13-nyssara-slips-inside-v2.png', 'Chapter 20: Nyssara Slips Inside'),
        ('14-duel-veyra-seris.png', 'Chapter 20: Veyra and Seris'),
        ('15-the-general-is-better.png', 'Chapter 20: The General Is Better'),
        ('16-three-against-the-general-v2.png', 'Chapter 20: Three Against the General'),
        ('17-the-sword-leaves-her-hand-v2.png', 'Chapter 20: The Sword Leaves Her Hand'),
        ('18-the-branch-falls.png', 'Chapter 20: The Branch Falls'),
        ('19-the-first-charge.png', 'Chapter 22: The First Charge'),
        ('20-back-to-back-at-the-river-v2.png', 'Chapter 22: Back to Back at the River'),
        ('21-steel-on-armor.png', 'Chapter 22: Steel on Armor'),
        ('22-the-king-splits-them-up.png', 'Chapter 22: The King Splits Them Up'),
        ('24-veyra-goes-in-alone-part-1.png', 'Chapter 23: Veyra Goes In Alone'),
        ('25-veyra-goes-in-alone-part-2.png', 'Chapter 23: A Crack in the Armor'),
        ('26-keep-looking-at-me.png', 'Chapter 23: Keep Looking at Me'),
        ('27-nyssara-s-one-chance-v3.png', "Chapter 23: Nyssara's One Chance"),
        ('28-the-fusion-ignites.png', 'Chapter 23: The Fusion Ignites'),
        ('29-together.png', 'Chapter 23: Together'),
        ('30-the-charge.png', 'Chapter 23: The Charge'),
        ('31-strike-that-wins.png', 'Chapter 23: The Final Strike')]),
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
