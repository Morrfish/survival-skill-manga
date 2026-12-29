// Volumes, chapters and cast. Page numbers count from 0 (0 is the cover).
const VOLUMES = [
  { v: 1, n: 234, line: 'A new world. An extraordinary appetite.',
    blurb: "Ren just wanted a meal that wouldn't make him sick. A second chance in another world comes with a survival skill, a poisoned dragon scale, and an impossible egg beside his bed.",
    ch: [[1, 'I Just Wanted a Stronger Stomach', 6], [2, "There's a Dragon Woman in My Room", 48], [3, 'Stay If You Want', 74], [4, 'An Easy Job', 100], [5, 'The Forest Has a King', 126], [6, 'The Venom Has a Name', 152], [7, 'A Quiet Kind of Brave', 178], [8, 'Names on the Ledger', 204]] },
  { v: 2, n: 218, line: 'A place to come back to.',
    blurb: "Trapped miners, a storm in the mountains and a village with failing water. Ren's growing party finds that making a home takes more than surviving a fight.",
    ch: [[9, 'Something Solid to Stand On', 6], [10, 'Hands Under the Mountain', 32], [11, 'Feathers in the Storm', 58], [12, "The Girl Who Wouldn't Stay Grounded", 84], [13, 'A Home Nobody Can Take', 110], [14, 'Save Me a Seat', 136], [15, 'Roots of Our Own', 162], [16, 'What Belongs to No King', 188]] },
  { v: 3, n: 266, line: 'Nobody has to stand alone.',
    blurb: 'Beyond the bridge, Vaelkor is gathering the forest. As the danger closes in, Ren and his companions must discover what it really means to fight together.',
    ch: [[17, 'Where the Light Stops', 6], [18, 'A Door Left Open', 32], [19, "The General Who Wouldn't Yield", 58], [20, 'No One Behind Us', 84], [21, 'Ask Us This Time', 118], [22, 'The Friend Who Stayed', 144], [23, 'The Family We Choose', 178], [24, 'A Table With Room', 220]] }
];

const ALLIES = [
  { id: 'veyra', name: 'Veyra', role: 'The dragon', bg: '#8f1f26', deep: '#5d1118', ch: 2,
    egg: 'A poisoned dragon scale',
    quote: "I know what things are. I don't remember being anywhere.",
    bio: "The first egg, and the first person to tell Ren he's being an idiot. Veyra is proud, competitive and outspoken, and she covers a real fear: she woke up with no past at all. So she decides for herself what being a dragon means, starting with a broom and a tavern she nearly burned down.",
    facts: [['Element', 'Fire and dragon scale'], ['Weapon', 'Longsword'], ['Wants', 'To be wanted for more than her strength'], ['Limit', 'Panic and exhaustion make her fire unstable']] },
  { id: 'nyssara', name: 'Nyssara', role: 'The venom', bg: '#5b1f45', deep: '#3a122c', ch: 6,
    egg: "The Beast King's venom",
    quote: 'What if it is useful for something besides hurting people?',
    bio: "Quiet, observant and dryly funny once she trusts you. Nyssara hatched afraid that touching anyone could hurt them, and chose to learn remedies instead. King Vaelkor insists the venom in her makes her his. She has her own answer to that.",
    facts: [['Element', 'Venom and antidotes'], ['Weapon', 'Paired daggers'], ['Wants', 'Closeness she does not have to earn'], ['Limit', 'Powerful antidotes drain her badly']] },
  { id: 'tessara', name: 'Tessara', role: 'The mountain', bg: '#a86a0c', deep: '#4a2f0d', ch: 10,
    egg: 'Concentrated enchanted mineral',
    quote: 'What if we stopped borrowing rooms?',
    bio: "The tallest of the party and the steadiest. Tessara is practical, literal and slyly mischievous. Her first act in the world is holding up a mine so strangers can walk out of it. She wants a permanent home, and she is learning to protect people without making their choices for them.",
    facts: [['Element', 'Stone and crystal'], ['Weapon', 'Warhammer'], ['Wants', 'A home that everyone shares'], ['Limit', 'She needs solid ground, and stamina to hold it']] },
  { id: 'aeris', name: 'Aeris', role: 'The storm', bg: '#2f4596', deep: '#1c2a62', ch: 12,
    egg: "A thunderbird's charged feather",
    quote: 'I can fly. I can also fall.',
    bio: "Aeris treats the sky as an invitation. Restless, competitive and an incurable flirt, she wants to chart every road past the edge of the kingdom. The hard part isn't the flying. It's coming back to report, and saying something sincere without turning it into a joke.",
    facts: [['Element', 'Wind and lightning'], ['Weapon', 'Recurve bow'], ['Wants', 'Roads nobody has mapped, and someone to ask along'], ['Limit', 'She can only fly for a short time']] },
  { id: 'liora', name: 'Liora', role: 'The garden', bg: '#2f6136', deep: '#1b3d22', ch: 15,
    egg: "An ancient tree's poisonous seed",
    quote: 'Is there room for something stubborn?',
    bio: "Warm, expressive and openly romantic, with a stubborn streak as deep as her roots. Liora can coax life out of ruined ground, but never instantly. Growth takes water, care and time. She wants to restore the land, feed the neighbors and have dinner go right at least once.",
    facts: [['Element', 'Growth and gradual healing'], ['Weapon', 'Living-wood staff'], ['Wants', 'A garden, a kitchen, and dinners to try again'], ['Limit', 'Her magic still needs soil, water and patience']] },
  { id: 'selene', name: 'Selene', role: 'The dusk', bg: '#3a3566', deep: '#201d3d', ch: 18,
    egg: "A dusk stalker's shadow core",
    quote: 'When we get there, I want a door I can close.',
    bio: "Selene looks at the exit before she looks at you. Skeptical, perceptive and privately playful, she only stays because the door was left open. She scouts what no one else can reach, and she is slowly working out how to belong somewhere without giving up her privacy.",
    facts: [['Element', 'Shadow and illusion'], ['Weapon', 'Paired open crescent blades'], ['Wants', 'To belong and still have a door of her own'], ['Limit', 'Strong light breaks her shadows']] }
];

const REN = { id: 'ren', name: 'Ren Fujimoto', ch: 1,
  quote: 'Please be something that eats less than I do.',
  bio: [
    "Ren is a 22-year-old university student with a bad stomach, a habit of turning down invitations, and one good friend who keeps saving him a seat. He dies pushing her out of the way of a van.",
    "Offered a new life and one gift, he picks Perfect Digestion, because he'd like to eat a normal meal without pain. It turns out the skill lets him survive nearly anything he swallows. When that something is rare and magical, an egg appears beside him by morning.",
    "He isn't a fighter. He notices people in trouble and moves before he thinks. What he has to learn is that his friends would rather be asked than protected."
  ],
  facts: [['Skill', 'Perfect Digestion'], ['Weapon', 'A plain walking staff'], ['Wants', 'An ordinary meal, then an ordinary life'], ['Limit', 'Surviving a poison still hurts']] };

const CAST = [
  { id: 'miso', name: 'Miso', role: 'Runetail fox', ch: 7, bio: "A small charcoal fox with cream rings on her tail and a pale diamond over one eye. Freed from a net on the road, she was shown a way home and followed Ren instead. She is oddly protective of him." },
  { id: 'misora', name: 'Misora Akiyama', role: "Ren's university friend", ch: 1, bio: 'She saves him a seat, brings his forgotten bag, and knows every good place to eat near campus. Ren gave his life to save hers.' },
  { id: 'mira', name: 'Mira Fenwick', role: 'Tavern owner', ch: 1, quote: 'Guests eat. Everyone else minds their plate.', bio: "Ren's first friend in the new world. Practical, fair and impossible to push around, with a few adventures of her own in mind." },
  { id: 'elin', name: 'Elin Fenwick', role: "Mira's younger sister", ch: 1, quote: 'No dramatic goodbyes. You owe me a story.', bio: 'Quick-witted and quicker on her feet. Elin helps run the tavern and was the one who ran for help when it counted.' },
  { id: 'sabine', name: 'Sabine Wren', role: 'Guild registrar', ch: 4, quote: 'The wagon job? Names first.', bio: 'Efficient, perceptive and very dry. Sabine writes down exactly what people tell her, and asks each person for their own name.' },
  { id: 'garran', name: 'Garran Holt', role: 'Blacksmith', ch: 3, quote: 'A loose boot will beat you long before a monster does.', bio: 'He mends hinges, weapons and overconfidence. Garran believes in fit first, practice second and showing off never.' },
  { id: 'iona', name: 'Iona Bellmere', role: 'Village healer', ch: 1, quote: "Rest. You haven't recovered just because you're upright.", bio: 'The calm voice at the bedside. Iona has patched Ren up more often than either of them would like.' },
  { id: 'alden', name: 'Captain Alden Rusk', role: 'Town watch', ch: 3, quote: 'Know where your partner is. Leave him a way out.', bio: "Head of the local watch. He listens to both sides, then teaches Ren how to stand so he doesn't fall on the person he's guarding." },
  { id: 'darrik', name: 'Darrik Voss', role: 'Mercenary leader', ch: 1, quote: "You've a big mouth for a dead man.", bio: "A shrewd bully who sells protection from himself. Forcing a dragon scale down a stranger's throat was meant to be a lesson." },
  { id: 'seris', name: 'General Seris Vael', role: "The queen's commander", ch: 10, quote: 'I am trying to keep the next account from being a funeral.', bio: 'Disciplined, sharp and right to worry. Seris hears that a man is making powerful beings, and she wants evidence before anyone gets hurt.' },
  { id: 'elyndra', name: 'Queen Elyndra', role: 'Ruler of the kingdom', ch: 16, quote: 'Bring me facts, Seris. If he is a threat, stop him.', bio: 'A hard ruler who has buried too many people described as harmless. She has no patience for flattery and a growing curiosity about one name in the reports.' },
  { id: 'vaelkor', name: 'King Vaelkor', role: 'The Beast King', ch: 5, quote: 'I am Vaelkor. Nothing crosses Eldricath without my leave.', bio: 'Lord of the beasts and the Forest of Eldricath. Colossal, venomous and very intelligent, he believes anything that came from him still belongs to him.' }
];

const chapter = c => { for (const V of VOLUMES) for (const h of V.ch) if (h[0] === c) return { v: V.v, title: h[1], page: h[2] }; };
const readUrl = c => { const h = chapter(c); return `read.html?v=${h.v}&p=${h.page}`; };
