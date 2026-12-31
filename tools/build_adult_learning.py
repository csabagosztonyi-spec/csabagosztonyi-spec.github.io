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
r('aria-label="Főmenü"><a href="#cikkek">Cikkek</a><a href="#eloadasok">Előadások</a><a href="#podcast">Podcast</a><a href="#rolam">Rólam</a><a href="#felkeres">Felkérés</a>',
  'aria-label="Main menu"><a href="#eloadasok">Talks</a><a href="#cikkek">Articles</a><a href="#podcast">Podcast</a><a href="#rolam">About</a><a href="#felkeres">Contact</a>')
r('<a class="lang" href="/adult-learning/" hreflang="en" lang="en">English</a>', '<a class="lang" href="/felnottkepzes/" hreflang="hu" lang="hu">Magyar</a>')

# opening
r('<h1>Jövőszorongásból kreatív energia: tanulással.</h1>', '<h1>Turn future anxiety into creative energy: learn.</h1>')
r('Gosztonyi Csaba vagyok, felnőttképzéssel foglalkozom. Arról írok és beszélek, mit érdemes felnőttként megtanulni, hogyan fér bele az életünkbe, és kinek kellene fizetnie érte.',
  'I’m Csaba Gosztonyi, and I work in adult education. I write and speak about what is worth learning as an adult, how to fit it into your life, and who should pay for it.')
r('2021 óta a Moholy-Nagy Művészeti Egyetem felnőttképzését, a MOME Opent építem.', 'Since 2021 I have been building MOME Open, the adult education arm of Moholy-Nagy University of Art and Design in Budapest.')
r('Előadásra hívnál?', 'Invite me to speak')
r('<a class="link" href="#cikkek">Elolvasom a cikkeket</a>', '<a class="link" href="#eloadasok">See the topics</a>')
r('Gosztonyi Csaba portréja sárga kör előtt. Balról egy összegubancolt vonal fut mögé, jobbról színes formák jönnek ki belőle.',
  'Portrait of Csaba Gosztonyi in front of a yellow circle. A tangled line runs in behind him on the left and comes out on the right as coloured shapes.')

# questions
r('aria-label="Amivel foglalkozom"', 'aria-label="What I work on"')
r('<h2>Pálya</h2><p>Mihez kezdjen, aki negyven vagy ötven fölött tanulna valami újat?</p>', '<h2>Careers</h2><p>Where do you start if you’re past forty or fifty and want to learn something new?</p>')
r('<h2>Munka</h2><p>Mi változik hétfőn, ha pénteken véget ért a céges képzés?</p>', '<h2>Work</h2><p>The company training ended on Friday. What changes on Monday?</p>')
r('<p>Mire jó a designgondolkodás annak, aki sosem lesz designer?</p>', '<p>What use is design thinking if you’ll never be a designer?</p>')
r('<h2>Közpénz</h2><p>Ki fizesse a felnőttek tanulását: az állam, a cég vagy mi magunk?</p>', '<h2>Public money</h2><p>Who should pay when adults learn: the state, the employer or ourselves?</p>')

# articles
r('<h2>Ki fizeti a tanulást?</h2><p>Három cikkben jártam körül, kinek éri meg fizetni a felnőttek képzéséért, és mikor megy el rá hiába a pénz.</p>',
  '<h2>Who pays for learning?</h2><p>Three articles on who gains from paying for adult education, and when the money is wasted. They are in Hungarian; your browser’s translation will give you the gist.</p>')
r('<h3>Fizesse-e az állam a felnőttképzést?</h3><p>Tizenegy ország tapasztalata arról, mikor hasznosul a pénz, és mikor vész kárba.</p>', '<h3>Should the state pay for adult education?</h3><p>What eleven countries can tell us about when the money works and when it doesn’t.</p>')
r('<h3>Fizesse-e a cég a felnőttképzést?</h3><p>Kinek éri meg, ki marad ki belőle, és elég-e csak szaktudást tanítani?</p>', '<h3>Should employers pay for it?</h3><p>Who benefits, who gets left out, and is it enough to teach job skills alone?</p>')
r('<h3>Fizessük-e magunk a felnőttképzést?</h3><p>Mit érdemes a saját pénzünkből tanulni, és mit fizessen inkább a cég vagy az állam?</p>', '<h3>Should we pay for it ourselves?</h3><p>What is worth learning with your own money, and what should be left to the company or the state?</p>')
r('Feliratkozom a Substacken</a><p>Ingyenesen olvasható.</p>', 'Read me on Substack</a><p>Free to read, in Hungarian.</p>')

# talks
r('<h2>Miről hívhatsz beszélni?</h2>', '<h2>What I can speak about</h2>')
r('alt="Gosztonyi Csaba mikrofonnal a kezében, vetítővászon előtt"', 'alt="Csaba Gosztonyi holding a microphone in front of a projection screen"')
r('<h3>Mit tanuljunk, ha nem tudjuk, mi jön?</h3><p>A munkaadók arra számítanak, hogy a munkához kellő alapkészségek 40%-a öt éven belül megváltozik (',
  '<h3>What should we learn when we don’t know what’s coming?</h3><p>Employers expect 40% of the core skills people need at work to change within five years (')
r('). Melyik tudás marad akkor is használható, ha közben átalakul a szakmánk?</p><p>Cégvezetőknek, HR‑eseknek, szakmai konferenciákra</p>',
  '). Which knowledge stays useful when your profession changes around you?</p><p>For business leaders, HR teams and industry conferences</p>')
r('<h3>Honnan lesz senior, ha nem lesz junior?</h3><p>A kezdők feladatainak egy részét már a mesterséges intelligencia végzi. De min tanulja meg valaki a szakmát, ha épp ezek a feladatok tűnnek el?</p><p>Szakmai vezetőknek, HR‑eseknek, egyetemeknek</p>',
  '<h3>No juniors today. Where will the seniors come from?</h3><p>AI already does some of the work beginners used to do. If those are the tasks that disappear, how does anyone learn the trade?</p><p>For team leads, HR teams and universities</p>')
r('<h3>Miért nincs a cégeknél próba?</h3><p>Egy színész hetekig hibázhat, mielőtt közönség elé áll. Egy vezető élesben tanul. Mindkét oldalt ismerem, és arról beszélek, mit lehet átvenni a színházból.</p><p>Vezetőknek, csapatoknak</p>',
  '<h3>Why don’t companies rehearse?</h3><p>Actors get weeks to make mistakes before they face an audience. Managers learn on the job, in front of everyone. I’ve done both, and I talk about what companies can borrow from the theatre.</p><p>For leaders and teams</p>')
r('<h3>Ki fizesse a felnőttek tanulását?</h3><p>Mire költ az állam más országokban, mikor éri meg a cégnek, és mit érdemes a saját zsebünkből állni?</p><p>Oktatással, munkaerőpiaccal foglalkozó rendezvényekre</p>',
  '<h3>Who should pay when adults learn?</h3><p>What governments fund in other countries, when it pays off for employers, and what is worth covering out of your own pocket.</p><p>For events on education and the labour market</p>')
r('Kerekasztalt és színpadi beszélgetést is vezetek: <a href="https://csabagosztonyi.com/moderator/">moderátori oldalam</a>.', 'I also host panels and on-stage interviews. See my <a href="https://csabagosztonyi.com/moderator/?lang=en">moderator page</a>.')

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
r('Azt, hogy milyen egy szakmát elölről kezdeni, magam is többször kipróbáltam. 1998-ban a reklám- és médiaszakmában indultam: a Kreatív főszerkesztője voltam, aztán reklámügynökséget vezettem, nyolc évig pedig a Rádió Café heti marketingműsorát. Később társalapítója lettem a Szabadszínésznek, egy startupnak. Közel húsz éve színészként is dolgozom.',
  'I know what it’s like to start a profession from scratch, because I’ve done it more than once. I began in advertising and media in 1998. I was editor-in-chief of the trade magazine Kreatív, ran an advertising agency and co-hosted a weekly marketing show on Rádió Café for eight years. Later I co-founded a start-up, Szabadszínész. I’ve also been working as an actor for nearly twenty years.')
r('Ma a MOME Open vezetőjeként a Moholy-Nagy Művészeti Egyetem felnőttképzéseiért és szakirányú továbbképzéseiért felelek. A végzettségem magyar szakos bölcsész és tanár.',
  'Today I lead MOME Open, where I’m responsible for adult education and postgraduate specialist programmes at Moholy-Nagy University of Art and Design. I have a degree in Hungarian language and literature and a teaching qualification.')
r('Ez a saját oldalam. Amit itt és a Substacken írok, az az én véleményem, nem az egyetemé.', 'This is my own site. What I write here and on Substack is my opinion, not the university’s.')
r('alt="Gosztonyi Csaba mikrofonnal a kezében beszélgetés közben"', 'alt="Csaba Gosztonyi holding a microphone during a conversation"')

# contact and footer
r('<h2>Előadás, interjú, beszélgetés</h2>', '<h2>Talks, interviews, panels</h2>')
r('Írd meg, kiknek szólna, mikor lenne, és melyik téma érdekel. Magyarul és angolul is szívesen beszélek.', 'Tell me who it’s for, when it is and which topic interests you. I’m happy to speak in English or Hungarian.')
r('?subject=El%C5%91ad%C3%A1s%20%E2%80%93%20feln%C5%91ttk%C3%A9pz%C3%A9s', '?subject=Speaking%20enquiry%20%E2%80%93%20adult%20learning')
r('© 2026 Gosztonyi Csaba', '© 2026 Csaba Gosztonyi')
r('<a href="https://csabagosztonyi.com/moderator/">Moderátor</a>', '<a href="https://csabagosztonyi.com/moderator/?lang=en">Moderator</a>')
r('<a href="https://csabagosztonyi.com/hu">Színész</a>', '<a href="https://csabagosztonyi.com/">Actor</a>')
r('<a href="https://csabagosztonyi.com/legal.html?lang=hu">Jogi tudnivalók</a>', '<a href="https://csabagosztonyi.com/legal.html">Legal notice</a>')
r('/* Színek: a Substack-borítók palettája */', '/* Colours: the palette of the Substack covers */')

# talks come before the articles on the English page, because the articles are in Hungarian
a = s.index('<style>\n#cikkek .top'); b = s.index('<style>\n#eloadasok{'); c = s.index('<style>\n#podcast .in{')
s = s[:a] + s[b:c] + s[a:b] + s[c:]

os.makedirs(ROOT + '/adult-learning', exist_ok=True)
open(ROOT + '/adult-learning/index.html', 'w', encoding='utf-8').write(s)
print('adult-learning/index.html', len(s))
