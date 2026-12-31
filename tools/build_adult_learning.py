"""Builds the English page (adult-learning/index.html) from felnottkepzes/index.html.
Edit the Hungarian page, update the pairs below, then run: python3 tools/build_adult_learning.py"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(ROOT + '/felnottkepzes/index.html', encoding='utf-8').read()

def r(hu, en, n=1):
    global s
    assert s.count(hu) == n, (hu[:80], s.count(hu))
    s = s.replace(hu, en)

# head
r('<html lang="hu">', '<html lang="en">')
r('Gosztonyi Csaba – felnőttképzés, cikkek, előadások', 'Csaba Gosztonyi – adult learning, talks and articles', 3)
r('Gosztonyi Csaba felnőttképzési szakember, a MOME Open vezetője. Cikkek és előadások arról, mit, miért és hogyan tanuljunk felnőttként. Podcast: Design Your Self.',
  'Csaba Gosztonyi works in adult education and leads MOME Open in Budapest. Talks and articles on what, why and how we learn as adults. Speaks in English and Hungarian.')
r('Cikkek és előadások arról, mit, miért és hogyan tanuljunk felnőttként.', 'Talks and articles on what, why and how we learn as adults.')
r('<link rel="canonical" href="https://csabagosztonyi.com/felnottkepzes/">', '<link rel="canonical" href="https://csabagosztonyi.com/adult-learning/">')
r('<meta property="og:url" content="https://csabagosztonyi.com/felnottkepzes/">', '<meta property="og:url" content="https://csabagosztonyi.com/adult-learning/">')
r('content="hu_HU"', 'content="@@"'); r('content="en_GB"', 'content="hu_HU"'); r('content="@@"', 'content="en_GB"')
r('felnottkepzes/img/og-felnottkepzes.jpg', 'adult-learning/img/og-adult-learning.jpg', 2)
r('Gosztonyi Csaba portréja, mellette a felirat: Jövőszorongásból kreatív energia: tanulással', 'Portrait of Csaba Gosztonyi next to the words: Turn future anxiety into creative energy: learn')
r('<meta property="og:site_name" content="Gosztonyi Csaba">', '<meta property="og:site_name" content="Csaba Gosztonyi">')
r('<meta name="author" content="Gosztonyi Csaba">', '<meta name="author" content="Csaba Gosztonyi">')
r('"name":"Gosztonyi Csaba","alternateName":"Csaba Gosztonyi"', '"name":"Csaba Gosztonyi","alternateName":"Gosztonyi Csaba"')
r('["Felnőttképzési szakember","Előadó","Konferenciamoderátor","Színész"]', '["Adult education professional","Speaker","Conference moderator","Actor"]')
r('Moholy-Nagy Művészeti Egyetem (MOME)', 'Moholy-Nagy University of Art and Design (MOME)')
r('["felnőttképzés","felnőttkori tanulás","vállalati képzés","pályaváltás","designgondolkodás","jövőálló készségek"]', '["adult education","adult learning","corporate training","career change","design thinking","future skills"]')
r('"@id":"https://csabagosztonyi.com/felnottkepzes/#webpage","url":"https://csabagosztonyi.com/felnottkepzes/"', '"@id":"https://csabagosztonyi.com/adult-learning/#webpage","url":"https://csabagosztonyi.com/adult-learning/"')
r('"inLanguage":"hu"', '"inLanguage":"en"')
r('"@type":"Article",', '"@type":"Article","inLanguage":"hu",', 3)
r('url(fonts/', 'url(/felnottkepzes/fonts/', 4)
s = s.replace('src="img/', 'src="/felnottkepzes/img/').replace('href="img/', 'href="/felnottkepzes/img/')

# header
r('<strong>Gosztonyi Csaba</strong>', '<strong>Csaba Gosztonyi</strong>')
r('aria-label="Főmenü"><a href="#eloadasok">Előadások</a><a href="#cikkek">Cikkek</a><a href="#interjuk">Interjúk</a><a class="wide" href="#podcast">Podcast</a><a href="#rolam">Rólam</a><a href="#felkeres">Felkérés</a>',
  'aria-label="Main menu"><a href="#eloadasok">Talks</a><a href="#cikkek">Articles</a><a href="#interjuk">Interviews</a><a class="wide" href="#podcast">Podcast</a><a href="#rolam">About</a><a href="#felkeres">Contact</a>')
r('<a class="lang" href="/adult-learning/" hreflang="en" lang="en">English</a>', '<a class="lang" href="/felnottkepzes/" hreflang="hu" lang="hu">Magyar</a>')

# opening
r('<h1>Jövőszorongásból kreatív energia: tanulással.</h1>', '<h1>Turn future anxiety into creative energy: learn.</h1>')
r('Gosztonyi Csaba vagyok. Nemcsak dolgozom a felnőttképzésben, hiszek is benne, mert szerintem ez a jövő kulcsa. Arról írok és beszélek, miért és mit érdemes felnőttként tanulni, hogyan fér bele az életünkbe, és megéri-e.',
  'I’m Csaba Gosztonyi. I don’t just work in adult education, I believe in it, because I think it’s the key to the future. I write and speak about why and what to learn as an adult, how to fit it into your life, and whether it pays off.')
r('A kreatív kultúra, a tanulás és az üzlet metszetében dolgozom. 2021 óta a Moholy-Nagy Művészeti Egyetem felnőttképzését, a MOME Opent építem.', 'I work where creative culture, learning and business meet. Since 2021 I have been building MOME Open, the adult education arm of Moholy-Nagy University of Art and Design in Budapest.')
r('Előadásra hívnál?', 'Invite me to speak')
r('<a class="link" href="#cikkek">Elolvasom a cikkeket</a>', '<a class="link" href="#eloadasok">See the topics</a>')
r('Gosztonyi Csaba portréja sárga kör előtt. Balról egy összegubancolt vonal fut mögé, jobbról színes formák jönnek ki belőle.',
  'Portrait of Csaba Gosztonyi in front of a yellow circle. A tangled line runs in behind him on the left and comes out on the right as coloured shapes.')

# questions
r('aria-label="Négy kérdés a felnőttkori tanulásról"', 'aria-label="Four questions about learning as an adult"')
r('<h2>Miért?</h2><p>Mi visz rá valakit negyven vagy ötven fölött, hogy megint kezdő legyen?</p>', '<h2>Why?</h2><p>What makes someone past forty or fifty want to be a beginner again?</p>')
r('<h2>Mit?</h2><p>Melyik tudás lesz használható öt év múlva is?</p>', '<h2>What?</h2><p>Which knowledge will still be useful in five years?</p>')
r('<h2>Hogyan?</h2><p>Mikor fér bele a hetünkbe, és hol lehet nyugodtan hibázni?</p>', '<h2>How?</h2><p>When does it fit into your week, and where is it safe to make mistakes?</p>')
r('<h2>Megéri?</h2><p>Mit kapunk vissza a pénzünkért és az időnkért, és ki fizesse?</p>', '<h2>Worth it?</h2><p>What do you get back for your money and your time, and who should pay?</p>')

# articles
r('<h2>Ki fizesse, és megéri-e?</h2><p>Az első három cikkem erről szól: mit érdemes a saját pénzünkből tanulni, mikor éri meg a cégnek, és mikor az államnak.</p>',
  '<h2>Who should pay, and is it worth it?</h2><p>My first three articles look at what is worth learning with your own money, and when paying makes sense for the employer or the state. They are in Hungarian; your browser’s translation will give you the gist.</p>')
r('<h3>Fizesse-e az állam a felnőttképzést?</h3><p>Tizenegy ország tapasztalata arról, mikor hasznosul a pénz, és mikor vész kárba.</p>', '<h3>Should the state pay for adult education?</h3><p>What eleven countries can tell us about when the money works and when it doesn’t.</p>')
r('<h3>Fizesse-e a cég a felnőttképzést?</h3><p>Kinek éri meg, ki marad ki belőle, és elég-e csak szaktudást tanítani?</p>', '<h3>Should employers pay for it?</h3><p>Who benefits, who gets left out, and is it enough to teach job skills alone?</p>')
r('<h3>Fizessük-e magunk a felnőttképzést?</h3><p>Mit érdemes a saját pénzünkből tanulni, és mit fizessen inkább a cég vagy az állam?</p>', '<h3>Should we pay for it ourselves?</h3><p>What is worth learning with your own money, and what should be left to the company or the state?</p>')
r('Feliratkozom a Substacken</a><p>Ingyenesen olvasható.</p>', 'Read me on Substack</a><p>Free to read, in Hungarian.</p>')

# talks
r('<h2>Miről hívhatsz beszélni?</h2>', '<h2>What I can speak about</h2>')
r('alt="Gosztonyi Csaba mikrofonnal a kezében, vetítővászon előtt"', 'alt="Csaba Gosztonyi holding a microphone in front of a projection screen"')
r('<b>Miért?</b><div><h3>A karrier mászóka, nem létra</h3><p>A mászókán oldalra és lefelé is el lehet indulni, és onnan is van út följebb. Kívülről minden pályaváltásom éles kanyarnak látszott, belülről egyik sem volt drámai. Arról beszélek, mi visz rá valakit a váltásra, mitől fél közben, és miért téved szinte mindig, amikor azt hiszi, hogy már késő.</p><p>Pályaváltóknak, HR‑eseknek, szélesebb közönségnek</p>',
  '<b>Why?</b><div><h3>A career is a jungle gym, not a ladder</h3><p>On a jungle gym you can move sideways or even down and still find a way up. From the outside, every one of my career changes looked like a sharp turn. From the inside, none of them were dramatic. I talk about what makes people change direction, what scares them, and why the feeling that it’s too late is almost always wrong.</p><p>For career changers, HR teams and general audiences</p>')
r('<b>Mit?</b><div><h3>Mit tanuljunk, ha nem tudjuk, mi jön?</h3><p>A munkaadók arra számítanak, hogy a munkához kellő alapkészségek 40%-a öt éven belül megváltozik (',
  '<b>What?</b><div><h3>What should we learn when we don’t know what’s coming?</h3><p>Employers expect 40% of the core skills people need at work to change within five years (')
r('). Melyik tudás marad akkor is használható, ha közben átalakul a szakmánk, és mit tud ehhez hozzátenni a designgondolkodás?</p><p>Cégvezetőknek, HR‑eseknek, szakmai konferenciákra</p>',
  '). Which knowledge stays useful when your profession changes around you, and what can design thinking add?</p><p>For business leaders, HR teams and industry conferences</p>')
r('<b>Hogyan?</b><div><h3>Miért nincs a cégeknél próba?</h3><p>Egy színész hetekig hibázhat, mielőtt közönség elé áll. Egy vezető élesben tanul. Mindkét oldalt ismerem, és arról beszélek, mit lehet átvenni a színházból.</p><p>Vezetőknek, csapatoknak</p>',
  '<b>How?</b><div><h3>Why don’t companies rehearse?</h3><p>Actors get weeks to make mistakes before they face an audience. Managers learn on the job, in front of everyone. I’ve done both, and I talk about what companies can borrow from the theatre.</p><p>For leaders and teams</p>')
r('<b>Megéri?</b><div><h3>Mikor térül meg a tanulás?</h3><p>A drága és a túlárazott nem ugyanaz: egy képzés kerülhet sokba úgy is, hogy megéri az árát. Arról beszélek, mikor nyer a tanulással az ember, mikor a cége, és mikor megy el rá hiába a pénz.</p><p>Cégvezetőknek, HR‑eseknek, oktatási rendezvényekre</p>',
  '<b>Worth it?</b><div><h3>When does learning pay off?</h3><p>Expensive and overpriced are not the same thing: a course can cost a lot and still be worth it. I talk about when the person gains from learning, when the employer does, and when the money is wasted.</p><p>For business leaders, HR teams and education events</p>')
r('<h3>A hatásbizniszben utazom</h3><p>Valaki egyszer azt mondta, hogy az életem addig három James Bond-film volt. Dolgoztam szállodai portásként, főszerkesztőként, reklámosként, színészként és startupalapítóként, és mindenhol ugyanaz érdekelt: mi hat az emberekre. Minden történetet addig viszek, ahol már nem rólam szól, hanem arról, aki hallgatja.</p><p>Kreatív csapatoknak, ügynökségi és céges elvonulásokra. 45 perc előadás és 15 perc beszélgetés.</p>',
  '<h3>I’m in the impact business</h3><p>Someone once told me that my life up to then had been three James Bond films. I’ve worked as a hotel porter, an editor-in-chief, an adman, an actor and a start-up founder, and one thing has interested me in every job: what moves people. I take each story to the point where it’s no longer about me but about the person listening.</p><p>For creative teams, agency and company retreats. A 45-minute talk and 15 minutes of questions.</p>')
r('aria-label="További témák"', 'aria-label="More topics"', 4)
r('<li>Az újrakezdés döntés, nem válság</li>', '<li>Starting over is a decision, not a crisis</li>')
r('<li>A generáció, amelyiknek nincs iskolája: tanulás ötven fölött</li>', '<li>The generation without a school: learning after fifty</li>')
r('<li>A kreativitás mint túlélési képesség</li>', '<li>Creativity as a survival skill</li>')
r('<li>Honnan lesz senior, ha nem lesz junior?</li>', '<li>No juniors today. Where will the seniors come from?</li>')
r('<li>Miért nem úgy tanulunk felnőttként, mint az iskolában?</li>', '<li>Why don’t adults learn the way we did at school?</li>')
r('<li>A képzés pénteken véget ért. Mi változik hétfőn?</li>', '<li>The training ended on Friday. What changes on Monday?</li>')
r('<li>Melyik tanfolyamról beszélnélek le?</li>', '<li>Which course would I talk you out of?</li>')
r('<li>Mennyibe kerül egy ingyenes tanfolyam?</li>', '<li>What does a free course cost?</li>')
r('Az előadás hossza 15 perctől 45 percig a rendezvényhez igazodik. Kerekasztalt és színpadi beszélgetést is vezetek: <a href="https://csabagosztonyi.com/moderator/">moderátori oldalam</a>.', 'Talks run from 15 to 45 minutes, to suit your event. I also host panels and on-stage interviews. See my <a href="https://csabagosztonyi.com/moderator/?lang=en">moderator page</a>.')

# interviews
r('<h2>Engem is kérdeztek</h2>', '<h2>Interviews with me</h2>\n <p>All of them are in Hungarian.</p>')
r('<h3>Karrier bungee jumping</h3><p>Miért hagyja ott valaki felnőttként a megszokott közegét, és hogyan lehet egy képzésből új munkakör? Dojcsák Dániel kérdezett.</p><small>Podcast, 45 perc, 2026. május</small>',
  '<h3>Career bungee jumping</h3><p>Why do people walk away from a familiar world as adults, and how can a course turn into a new job? Hosted by Dániel Dojcsák.</p><small>Podcast, 45 min, May 2026</small>')
r('<h3>„Ez nem életkor kérdése, sőt, pont életmentő dolog”</h3><p>Kik ülnek be felnőttként egy tanfolyamra, és miért bánják meg kevesen? Bőhm Kornél kérdezett.</p><small>Podcast, 32 perc, 2026. május</small>',
  '<h3>“It’s not about age. If anything, it’s a lifesaver”</h3><p>Who signs up for a course as an adult, and why do so few regret it? Hosted by Kornél Bőhm.</p><small>Podcast, 32 min, May 2026</small>')
r('<h3>Mindent a felnőttképzésről</h3><p>Az életközepi pályaváltásról szóló sorozat vendége voltam.</p><small>Podcast, 22 perc, 2025. július</small>',
  '<h3>All about adult education</h3><p>I was a guest on a series about changing careers in midlife.</p><small>Podcast, 22 min, July 2025</small>')
r('<h3>Sorozatkészítő kurzus indul a MOME-n</h3><p>Lengyel Balázs forgatókönyvíró-rendezővel az induló képzésről.</p><small>Tévé, 8 perc, 2026. október</small>',
  '<h3>A course for series makers starts at MOME</h3><p>With screenwriter and director Balázs Lengyel, on the new programme.</p><small>TV, 8 min, October 2026</small>')
r('<h3>Elakadtak a magyar dolgozók az értékek és a valóság között</h3><p>Hol akadnak el a cégek, és miben segít ilyenkor a designgondolkodás?</p><small>Interjú, 2026. szeptember</small>',
  '<h3>Hungarian employees are stuck between values and reality</h3><p>Where do companies get stuck, and how can design thinking help?</p><small>Interview, September 2026</small>')
r('<h3>„A kíváncsiság a valódi motor”</h3><p>Rövid interjú a THE SHIFT konferencia előtt a jövőálló gondolkodásról.</p><small>Cikk és videó, 2026. február</small>',
  '<h3>“Curiosity is the real engine”</h3><p>A short interview on future-ready thinking, ahead of the conference THE SHIFT.</p><small>Article and video, February 2026</small>')

# podcast
r('alt="A Design Your Self podcast stúdiója"', 'alt="The studio of the Design Your Self podcast"')
r('A MOME Open videós podcastja a felnőttkori tanulásról. Barna Mátéval 18 adásban 32 vendéget kérdeztünk arról, milyen felnőttként újra tanulni.',
  'MOME Open’s video podcast on adult learning. Over 18 episodes, Máté Barna and I asked 32 guests what it’s like to go back to learning as an adult. In Hungarian.')
r('<strong>Sosem késő újrakezdeni?</strong><span>Póth Attila, Kovács-Sárközi Helga</span>', '<strong>Is it ever too late to start again?</strong><span>Attila Póth, Helga Kovács-Sárközi</span>')
r('<strong>Miért nem ér véget a tanulás a diploma után?</strong><span>Darvas István, Litkai Gergely</span>', '<strong>Why learning doesn’t end with a degree</strong><span>István Darvas, Gergely Litkai</span>')
r('<strong>Tanulás mint karrierstratégia</strong><span>Patkó Csaba, Lippai Roland</span>', '<strong>Learning as a career strategy</strong><span>Csaba Patkó, Roland Lippai</span>')
r('<strong>Elfeledett szakmák reneszánsza</strong><span>Benczik Judit, Katona Éva</span>', '<strong>The revival of forgotten crafts</strong><span>Judit Benczik, Éva Katona</span>')
r('Az összes adás', 'All episodes')

# about
r('<h2>Rólam</h2>', '<h2>About me</h2>')
r('Három világot ismerek belülről, és az érdekel, mit tanulhatnak egymástól.', 'I know three worlds from the inside, and I’m interested in what they can learn from each other.')
r('<dt>Kreatív kultúra</dt><dd>Közel húsz éve színészként is dolgozom, és 2002 óta a Golden Drum nemzetközi reklámfesztivál magyar nagykövete vagyok.</dd>',
  '<dt>Creative culture</dt><dd>I’ve been working as an actor for nearly twenty years, and I’ve been the Hungarian ambassador of the Golden Drum international advertising festival since 2002.</dd>')
r('<dt>Tanulás</dt><dd>2021 óta a MOME Opent vezetem, a Moholy-Nagy Művészeti Egyetem felnőttképzését. Magyar szakos bölcsész és tanár vagyok.</dd>',
  '<dt>Learning</dt><dd>Since 2021 I have led MOME Open, the adult education arm of Moholy-Nagy University of Art and Design. I have a degree in Hungarian language and literature and a teaching qualification.</dd>')
r('<dt>Üzlet</dt><dd>A Kreatív szaklap főszerkesztője voltam, aztán reklámügynökséget vezettem, és társalapítója lettem egy startupnak, a Szabadszínésznek.</dd>',
  '<dt>Business</dt><dd>I was editor-in-chief of the trade magazine Kreatív, then ran an advertising agency and co-founded a start-up, Szabadszínész.</dd>')
r('Ha nem lenne túl nagy szó, azt mondanám, hogy a felnőttképzés evangélistája szeretnék lenni.', 'If it weren’t such a big word, I’d say I want to be an evangelist for adult learning.')
r('Ez a saját oldalam. Amit itt és a Substacken írok, az az én véleményem, nem az egyetemé.', 'This is my own site. What I write here and on Substack is my opinion, not the university’s.')
r('Három egymásba érő kör: kreatív kultúra, üzlet és tanulás. A közös metszetükben az áll: itt dolgozom.', 'Three overlapping circles: creative culture, business and learning. Where all three meet, it says: I work here.')
r('y="172">Kreatív</tspan>', 'y="172">Creative</tspan>'); r('y="203">kultúra</tspan>', 'y="203">culture</tspan>')
r('fill="#fff">Üzlet</text>', 'fill="#fff">Business</text>'); r('fill="#fff">Tanulás</text>', 'fill="#fff">Learning</text>')
r('y="254">Itt</tspan>', 'y="254">I work</tspan>'); r('y="280">dolgozom</tspan>', 'y="280">here</tspan>')

# contact and footer
r('<h2>Előadás, interjú, beszélgetés</h2>', '<h2>Talks, interviews, panels</h2>')
r('Írd meg, kiknek szólna, mikor lenne, és melyik téma érdekel. Magyarul és angolul is szívesen beszélek.', 'Tell me who it’s for, when it is and which topic interests you. I’m happy to speak in English or Hungarian.')
r('?subject=El%C5%91ad%C3%A1s%20%E2%80%93%20feln%C5%91ttk%C3%A9pz%C3%A9s', '?subject=Speaking%20enquiry%20%E2%80%93%20adult%20learning')
r('© 2026 Gosztonyi Csaba', '© 2026 Csaba Gosztonyi')
r('<a href="https://csabagosztonyi.com/moderator/">Moderátor</a>', '<a href="https://csabagosztonyi.com/moderator/?lang=en">Moderator</a>')
r('<a href="https://csabagosztonyi.com/hu">Színész</a>', '<a href="https://csabagosztonyi.com/">Actor</a>')
r('<a href="https://csabagosztonyi.com/legal.html?lang=hu">Jogi tudnivalók</a>', '<a href="https://csabagosztonyi.com/legal.html">Legal notice</a>')
r('/* Színek: a Substack-borítók palettája */', '/* Colours: the palette of the Substack covers */')

os.makedirs(ROOT + '/adult-learning', exist_ok=True)
open(ROOT + '/adult-learning/index.html', 'w', encoding='utf-8').write(s)
print('adult-learning/index.html', len(s))
