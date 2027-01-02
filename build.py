# Writes index.html, characters.html and gallery.html around one shared header and footer. Run: python build.py
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://morrfish.github.io/survival-skill-manga/'
TITLE = 'I Chose a Survival Skill in Another World, but Everything That Should Kill Me Hatches into an Ally!'
DESC = 'A full-color fantasy manga by Courtnee R. Morris. Read all three volumes of the first saga free online.'

def page(file, name, body, script, cur):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in [('read.html', 'Read'), ('characters.html', 'Characters'), ('gallery.html', 'Gallery')])
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name}</title>
<meta name="description" content="{DESC}">
<meta property="og:type" content="website"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}">
<meta property="og:image" content="{SITE}art/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{SITE}{'' if file == 'index.html' else file}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#2f1329">
<link rel="icon" href="art/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,800;1,500&family=Alegreya+Sans:wght@400;500;700&display=swap">
<link rel="stylesheet" href="style.css?v=4"></head>
<body>
<nav><div class="in"><a class="home" href="index.html" aria-label="Home"><img src="art/icon.png" alt=""><span>{TITLE}</span></a>{nav}</div></nav>
{body}
<footer><img src="art/logo.webp" alt="" loading="lazy" width="1000" height="563"><p>Written and illustrated by Courtnee R. Morris</p><p>Published by Mack N' Morris Entertainment</p><p>© 2026 Courtnee R. Morris. All rights reserved.</p></footer>
<script src="data.js?v=2"></script>
<script>{{
{script}
}}</script>
</body></html>
'''
    open(os.path.join(HERE, file), 'w', encoding='utf8', newline='\n').write(html)

page('index.html', 'I Chose a Survival Skill in Another World', f'''
<header class="hero"><img src="art/hero.webp" srcset="art/hero-1000.webp 1000w, art/hero.webp 1672w" sizes="100vw" alt="Ren walks a forest path with Nyssara, Veyra and a small striped fox" fetchpriority="high">
<div class="say"><h1><img src="art/logo.webp" alt="{TITLE}" width="1000" height="563"></h1>
<p>A full-color fantasy manga by Courtnee R. Morris</p>
<div class="btns"><a class="btn" id="go" href="read.html?v=1">Start reading</a><a class="btn alt" href="characters.html">Meet the characters</a></div></div></header>
<section class="band dark"><div class="in story"><div>
<h2>He only wanted to eat without pain</h2>
<p class="lead">Dying to save a friend wasn't part of Ren Fujimoto's plan. Reborn in another world, he chooses Perfect Digestion for one ordinary reason: a meal that won't make him sick.</p>
<p class="lead">Then a mercenary forces him to swallow a poisonous dragon scale, and surviving the night leaves something impossible beside his bed.</p>
<p class="lead">An egg.</p>
<p class="lead">The allies who follow have powers, tempers and dreams of their own. Ren can help them face this dangerous world. Learning to let them protect him may be harder.</p>
</div><img src="art/ch02.webp" alt="A crimson scaled egg resting on the floor beside a bed" loading="lazy"></div></section>
<section class="band" id="volumes"><div class="in"><h2>Read the first saga</h2>
<div class="vols" id="vols"></div></div></section>
<section class="band dark"><div class="in"><h2>Six things that should have killed him</h2>
<p class="lead" style="margin-top:14px">Each one became an egg. Tap an egg to see who hatched.</p>
<div class="eggs" id="eggs"></div><div id="hatch" aria-live="polite"></div>
<p style="margin:28px 0 0"><a class="btn" href="characters.html">See every character</a></p></div></section>
''', '''
  const $ = i => document.getElementById(i);
  $('vols').innerHTML = VOLUMES.map(V => `<article class="vol"><a class="cov" href="read.html?v=${V.v}"><img src="pages/v${V.v}/000.webp" alt="Volume ${V.v} cover" loading="lazy" width="1400" height="2100"></a>
    <div><h3>Volume ${V.v}</h3><p class="line">${V.line}</p><p>${V.blurb}</p><a class="btn" href="read.html?v=${V.v}">Read Volume ${V.v}</a>
    <ol class="chs">${V.ch.map(c => `<li><a href="read.html?v=${V.v}&p=${c[2]}"><b>${c[0]}</b><span>${c[1]}</span></a></li>`).join('')}</ol></div></article>`).join('');
  $('eggs').innerHTML = ALLIES.map((a, i) => `<button class="nest" data-i="${i}" aria-pressed="false"><img src="art/egg-${a.id}.webp" alt="" loading="lazy"><span>${a.egg}</span></button>`).join('');
  const hatch = i => {
    const a = ALLIES[i];
    document.querySelectorAll('.nest').forEach((b, j) => { b.classList.toggle('open', i === j); b.setAttribute('aria-pressed', i === j); });
    $('hatch').style.background = a.bg;
    $('hatch').innerHTML = `<div class="pic"><img src="art/${a.id}.webp" alt="${a.name}"></div><div><h3>${a.name}</h3><p class="q">“${a.quote}”</p><a class="btn alt" href="characters.html#${a.id}">Read her profile</a></div>`;
  };
  $('eggs').onclick = e => { const b = e.target.closest('button'); if (b) hatch(+b.dataset.i); };
  hatch(0);
  try { const s = JSON.parse(localStorage.getItem('ssm-last')); if (s && VOLUMES[s.v - 1] && s.p > 0) { $('go').href = `read.html?v=${s.v}&p=${s.p}`; $('go').textContent = `Continue Volume ${s.v}`; } } catch (e) {}
''', '')

page('characters.html', 'Characters | Survival Skill manga', '''
<section class="band dark" style="padding-bottom:44px"><div class="in"><h1 style="font-size:clamp(38px,6vw,64px)">Meet the characters</h1>
<p class="lead" style="margin:14px 0 0">How each person comes into the story, without giving away the big twists.</p><div class="jump" id="jump"></div></div></section>
<div id="who"></div>
<section class="band" id="others"><div class="in"><h2>Friends, rulers and trouble</h2><div class="cast" id="cast"></div></div></section>
''', '''
  const $ = i => document.getElementById(i);
  const link = (c, k) => `<a ${k ? `class="${k}"` : ''} href="${readUrl(c)}">First seen in chapter ${c}</a>`;
  const dl = f => `<dl>${f.map(x => `<div><dt>${x[0]}</dt><dd>${x[1]}</dd></div>`).join('')}</dl>`;
  $('jump').innerHTML = [REN, ...ALLIES].map(a => `<a href="#${a.id}">${a.name.split(' ')[0]}</a>`).join('') + '<a href="#others">Everyone else</a>';
  $('who').innerHTML = `<section class="who" id="ren" style="background:linear-gradient(120deg,#2d3a4d,#54657c)"><div class="in"><div class="fig"><img class="p" src="art/ren.webp" alt="Ren"></div><div class="txt"><h2>${REN.name}</h2><p class="role">The guy with the stomach</p><p class="q">“${REN.quote}”</p>${REN.bio.map(p => `<p>${p}</p>`).join('')}${dl(REN.facts)}${link(1, 'btn alt')}</div></div></section>`
    + ALLIES.map(a => `<section class="who" id="${a.id}" style="background:linear-gradient(120deg,${a.deep},${a.bg})"><div class="in"><div class="fig"><img class="p" src="art/${a.id}.webp" alt="${a.name}" loading="lazy"></div><div class="txt"><h2>${a.name}</h2><p class="role">${a.role}</p><p class="q">“${a.quote}”</p><p>${a.bio}</p><div class="from"><img src="art/egg-${a.id}.webp" alt="Her egg" loading="lazy"><span>Hatched after Ren swallowed<b>${a.egg[0].toLowerCase() + a.egg.slice(1)}</b></span></div>${dl(a.facts)}${link(a.ch, 'btn alt')}</div></div></section>`).join('');
  $('cast').innerHTML = CAST.map(c => `<article id="${c.id}"><img src="art/${c.id}.webp" alt="${c.name}" loading="lazy" width="560" height="700"><h3>${c.name}</h3><p class="role">${c.role}</p>${c.quote ? `<p class="q">“${c.quote}”</p>` : ''}<p>${c.bio}</p>${link(c.ch)}</article>`).join('');
  if (location.hash.length > 1) { const t = $(location.hash.slice(1)); if (t) requestAnimationFrame(() => t.scrollIntoView()); }
''', 'characters.html')

page('gallery.html', 'Gallery | Survival Skill manga', '''
<section class="band dark" style="min-height:80vh"><div class="in"><h1 id="name" style="font-size:clamp(38px,6vw,64px)">Gallery</h1>
<p class="lead" id="line" style="margin:14px 0 0">Pick an album.</p><div class="jump" id="tabs" hidden></div><div class="albums" id="albums"></div><div class="wall" id="wall" hidden></div></div></section>
<dialog id="box" aria-label="Picture"><img id="big" alt=""><div class="bar"><button id="prev" aria-label="Previous picture">‹</button><span id="cap"></span><button id="next" aria-label="Next picture">›</button><button id="shut" aria-label="Close">×</button></div></dialog>
<script src="albums.js?v=4"></script>
''', '''
  const $ = i => document.getElementById(i);
  const story = VOLUMES.flatMap(V => [[`pages/v${V.v}/000.webp`, `Volume ${V.v} cover`, `pages/v${V.v}/000.webp`, 400, 600], ...V.ch.map(c => { const n = String(c[0]).padStart(2, '0'); return [`art/ch${n}-s.webp`, `Chapter ${c[0]}: ${c[1]}`, `art/ch${n}.webp`, 400, 600]; })]);
  story.unshift(['art/hero-1000.webp', 'The road into the forest', 'art/hero.webp', 1000, 563]);
  const sets = [{ id: 'story', name: 'Covers and chapter art', line: 'Every cover and chapter title picture from the first saga.', cover: 'art/hero.webp', pics: story }, ...ALBUMS];
  $('albums').innerHTML = sets.map(s => `<a href="#${s.id}"><img src="${s.cover}" alt=""><h2>${s.name}</h2><p>${s.pics.length} pictures</p></a>`).join('');
  let all = story, at = 0;
  const show = i => { at = (i + all.length) % all.length; $('big').src = all[at][2]; $('big').alt = $('cap').textContent = all[at][1]; new Image().src = all[(at + 1) % all.length][2]; };
  const open = () => {
    const s = sets.find(x => '#' + x.id === location.hash); if ($('box').open) $('box').close();
    $('name').textContent = s ? s.name : 'Gallery'; $('line').textContent = s ? s.line : 'Pick an album.';
    $('albums').hidden = !!s; $('wall').hidden = $('tabs').hidden = !s; document.title = (s ? s.name : 'Gallery') + ' | Survival Skill manga';
    if (s) {
      all = s.pics;
      $('tabs').innerHTML = '<a href="#">All albums</a>' + sets.filter(x => x !== s).map(x => `<a href="#${x.id}">${x.name}</a>`).join('');
      $('wall').innerHTML = all.map((a, i) => `<button data-i="${i}" aria-label="${a[1]}"><img src="${a[0]}" alt="" loading="lazy" width="${a[3]}" height="${a[4]}"></button>`).join('');
    }
    scrollTo({ top: 0, behavior: 'instant' });
  };
  addEventListener('hashchange', open); open();
  $('wall').onclick = e => { const b = e.target.closest('button'); if (b) { show(+b.dataset.i); $('box').showModal(); } };
  $('prev').onclick = () => show(at - 1); $('next').onclick = () => show(at + 1); $('shut').onclick = () => $('box').close();
  $('box').onclick = e => { if (e.target === $('box')) $('box').close(); };
  $('box').onkeydown = e => { if (e.key === 'ArrowLeft') show(at - 1); if (e.key === 'ArrowRight') show(at + 1); };
''', 'gallery.html')
print('built')
