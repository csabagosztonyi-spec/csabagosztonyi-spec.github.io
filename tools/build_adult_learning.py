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
r('Gosztonyi Csaba vagyok, felnőttképzéssel foglalkozom. Úgy gondolom, hogy a bizonytalanságból folyamatos tanulással és képzéssel lehet eljutni a magabiztosságig, és <span class="nb">2027-ben</span> ennél nincs fontosabb.',
  'I’m Csaba Gosztonyi, and I work in adult education. I think the way from uncertainty to confidence is to keep learning and training, and in 2027 nothing matters more.')
r('Arról írok és beszélek, mit érdemes felnőttként tanulni, miért, és hogyan fér bele az életünkbe. Az üzlet, a kreatív kultúra és a tanulás metszetében dolgozom, 2021 óta a Moholy-Nagy Művészeti Egyetem felnőttképzését, a MOME Opent vezetem.', 'I write and speak about what is worth learning as an adult, why, and how to fit it into your life. I work where business, creative culture and learning meet. Since 2021 I have led MOME Open, the adult education arm of Moholy-Nagy University of Art and Design in Budapest.')
r('Előadásra hívnál?', 'Invite me to speak')
r('<a class="link" href="#cikkek">Elolvasom a cikkeket</a>', '<a class="link" href="#eloadasok">See the topics</a>')
r('Gosztonyi Csaba portréja sárga kör előtt. Balról egy összegubancolt vonal fut mögé, jobbról színes formák jönnek ki belőle.',
  'Portrait of Csaba Gosztonyi in front of a yellow circle. A tangled line runs in behind him on the left and comes out on the right as coloured shapes.')

# articles
r('<h2>Cikkeim</h2>', '<h2>My articles</h2>')
r('<h3>Fizesse-e az állam a felnőttképzést?</h3><p>Tizenegy ország tapasztalata arról, mikor hasznosul a pénz, és mikor vész kárba.</p>', '<h3>Should the state pay for adult education?</h3><p>What eleven countries can tell us about when the money works and when it doesn’t.</p>')
r('<h3>Fizesse-e a cég a felnőttképzést?</h3><p>Kinek éri meg, ki marad ki belőle, és elég-e csak szaktudást tanítani?</p>', '<h3>Should employers pay for adult education?</h3><p>Who benefits, who gets left out, and is it enough to teach job skills alone?</p>')
r('<h3>Fizessük-e magunk a felnőttképzést?</h3><p>Mit érdemes a saját pénzünkből tanulni, és mit fizessen inkább a cég vagy az állam?</p>', '<h3>Should we pay for adult education ourselves?</h3><p>What is worth learning with your own money, and what should be left to the company or the state?</p>')
r('Feliratkozom a Substacken</a><p>Ingyenesen olvasható.</p>', 'Read me on Substack</a><p>Free to read, in Hungarian.</p>')

# talks
r('<h2>Miről hívhatsz beszélni?</h2>', '<h2>What I can speak about</h2>')
r('alt="Gosztonyi Csaba mikrofonnal a kezében, vetítővászon előtt"', 'alt="Csaba Gosztonyi holding a microphone in front of a projection screen"')
r('<h3>A karrier mászóka, nem létra</h3><p>Oldalra és lefelé is el lehet indulni rajta. A folyamatos megújulásról beszélek: mi visz rá valakit a váltásra, mitől fél közben, és mi segít talpon maradni.</p>',
  '<h3>A career is a jungle gym, not a ladder</h3><p>You can move sideways or even down. I talk about constant renewal: what makes people change direction, what scares them, and what helps them stay on their feet.</p>')
r('<h3>Mit tanuljunk, ha nem tudjuk, mi jön?</h3><p>A munkaadók arra számítanak, hogy a munkához kellő alapkészségek 40%-a öt éven belül megváltozik (<a href="https://www.weforum.org/publications/the-future-of-jobs-report-2027" target="_blank" rel="noopener">WEF, 2026</a>). Melyik tudás marad akkor is használható, és min tanul meg dolgozni a kezdő, ha a feladatait az AI végzi?</p>',
  '<h3>What should we learn when we don’t know what’s coming?</h3><p>Employers expect 40% of the core skills people need at work to change within five years (<a href="https://www.weforum.org/publications/the-future-of-jobs-report-2027" target="_blank" rel="noopener">WEF, 2026</a>). Which knowledge will still be useful, and how do beginners learn the job if AI does their tasks?</p>')
r('<h3>Miért nincs a cégeknél próba?</h3><p>A színész hetekig hibázhat, mielőtt közönség elé áll, és minden próbán kap visszajelzést. Mit vehetnek át ebből a vezetők és a csapatok?</p>',
  '<h3>Why don’t companies rehearse?</h3><p>Actors get weeks to make mistakes before they face an audience, and feedback at every rehearsal. What could managers and teams borrow from that?</p>')
r('<h3>Mit tud a casting, amit az állásinterjú nem?</h3><p>A castingon mindenki ugyanazt a jelenetet kapja, és el is játssza. A kutatások szerint a munkapróba és az azonos kérdéssor jobban jelzi, ki válik be, mint a kötetlen beszélgetés (<a href="https://pubmed.ncbi.nlm.nih.gov/34968080/" target="_blank" rel="noopener">Sackett és mtsai, 2022</a>). Mit kezdhet ezzel egy cég?</p>',
  '<h3>What can a casting do that a job interview can’t?</h3><p>At a casting everyone gets the same scene, and they act it out. Research suggests that a work sample, or the same questions for everyone, predicts performance better than an informal chat (<a href="https://pubmed.ncbi.nlm.nih.gov/34968080/" target="_blank" rel="noopener">Sackett et al., 2022</a>). What can a company do with that?</p>')
r('<h3>A generáció, amelyiknek nincs iskolája</h3><p>Hol tanulhat tovább, aki elmúlt ötven, és mit nyer ezzel ő maga, a cége és a fiatalabb kollégái?</p>',
  '<h3>The generation without a school</h3><p>Where can you go on learning once you’re past fifty, and what do you, your employer and your younger colleagues gain from it?</p>')
r('<h3>Hatásbiznisz</h3><p>Mi a közös egy jó reklámban, egy színdarabban és egy tanfolyamban? Mindhárom hatni akar az emberekre. Mitől sikerül, és mitől nem?</p>',
  '<h3>The impact business</h3><p>What do a good ad, a play and a course have in common? They all want to move people. When does it work, and when doesn’t it?</p>')
r('Az előadás hossza 15 perctől 45 percig a rendezvényhez igazodik. Kerekasztalt és színpadi beszélgetést is vezetek: <a href="https://csabagosztonyi.com/moderator/">moderátori oldalam</a>.', 'Talks run from 15 to 45 minutes, to suit your event. I also host panels and on-stage interviews. See my <a href="https://csabagosztonyi.com/moderator/?lang=en">moderator page</a>.')

# interviews
r('<h2>Cikkek rólam</h2>', '<h2>Articles about me</h2>\n <p>Most of them are in Hungarian.</p>')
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

r('<h3 class="regi">Régebbről</h3>', '<h3 class="regi">From earlier years</h3>')
r('<a href="https://www.forbes.hu/uzlet/szabadszinesz-startup-hiventures/" target="_blank" rel="noopener"><span>Forbes</span><h3>Startupot indított a Jászai Mari-díjból</h3><p>Így indult a Lengyel Tamással közös startupunk, a Szabadszínész. A céget azóta lezártuk.</p><small>Cikk, 2019. május</small></a>',
  '<a href="https://www.forbes.hu/uzlet/szabadszinesz-startup-hiventures/" target="_blank" rel="noopener"><span>Forbes Hungary</span><h3>A start-up paid for by an acting award</h3><p>How Tamás Lengyel and I launched Szabadszínész, a marketplace for actors. We have since closed the company.</p><small>Article, May 2019</small></a>')
r('<a href="https://mmonline.hu/cikk/biznisztarsak-interju-gosztonyi-csabaval-es-lengyel-tamassal/" target="_blank" rel="noopener"><span>Marketing&amp;Media</span><h3>Biznisztársak</h3><p>Honnan jött az ötlet, miből élne meg egy színészeknek szóló piactér, és hogyan osztjuk el a munkát?</p><small>Interjú, 2019. március</small></a>',
  '<a href="https://mmonline.hu/cikk/biznisztarsak-interju-gosztonyi-csabaval-es-lengyel-tamassal/" target="_blank" rel="noopener"><span>Marketing&amp;Media</span><h3>Business partners</h3><p>Where did the idea come from, how would a marketplace for actors make money, and who does what?</p><small>Interview, March 2019</small></a>')
r('<a href="https://www.penzcentrum.hu/karrier/20200428/mar-a-szineszek-is-home-office-bol-dolgoznak-igy-szabadultak-ra-az-internetre-1094210" target="_blank" rel="noopener"><span>Pénzcentrum</span><h3>Már a színészek is home office-ból dolgoznak</h3><p>A járvány alatt elindítottuk az ART Peep SHOW-t, ahol a színészek pénzt kerestek az otthon készített felvételeikkel.</p><small>Cikk, 2020. április</small></a>',
  '<a href="https://www.penzcentrum.hu/karrier/20200428/mar-a-szineszek-is-home-office-bol-dolgoznak-igy-szabadultak-ra-az-internetre-1094210" target="_blank" rel="noopener"><span>Pénzcentrum</span><h3>Now even actors work from home</h3><p>During the pandemic we started ART Peep SHOW, where actors earned money with what they filmed at home.</p><small>Article, April 2020</small></a>')
r('<a href="https://kreativ.hu/cikk/minden-kreativ30-as-cikk-egy-helyen#:~:text=Gosztonyi%20Csaba%20%282000%2D2002%29" target="_blank" rel="noopener"><span>Kreatív</span><h3>Vakmerőség</h3><p>Huszonhat évesen lettem a Kreatív főszerkesztője. A lap harmincadik születésnapjára írtam meg, mi maradt meg ebből.</p><small>Saját írás, 2023. január</small></a>',
  '<a href="https://www.media-marketing.com/en/news/24th-golden-drum-proudly-presents-two-new-members-of-the-hall-of-fame/" target="_blank" rel="noopener"><span>Media Marketing</span><h3>Two new members of the Hall of Fame</h3><p>On my years with the Golden Drum advertising festival and its road shows in Hungary.</p><small>Article in English, July 2017</small></a>')
r('<a href="https://kreativ.hu/cikk/a_szineszkedes_megtizszerezte_a_munkakedvemet" target="_blank" rel="noopener"><span>Kreatív</span><h3>A színészkedés megtízszerezte a munkakedvemet</h3><p>Hogyan fér össze a színészet egy reklámügynökség vezetésével?</p><small>Cikk, 2018. május</small></a>',
  '<a href="https://kreativ.hu/cikk/a_szineszkedes_megtizszerezte_a_munkakedvemet" target="_blank" rel="noopener"><span>Kreatív</span><h3>“Acting made me ten times keener to work”</h3><p>How do you combine acting with running an advertising agency?</p><small>Article, May 2018</small></a>')
r('<a href="https://web.archive.org/web/20190721030840/https://filmkultura.hu/?q=cikkek/arcok/gosztonyi_csaba" target="_blank" rel="noopener"><span>Filmkultúra</span><h3>Színész és reklámszakember</h3><p>Miért nem mentem el annak idején a színművészeti felvételijére, és hogyan lettem harminc fölött mégis színész? Klacsán Csaba kérdezett.</p><small>Interjú, 2019. február, archív példány</small></a>',
  '<a href="https://web.archive.org/web/20190721030840/https://filmkultura.hu/?q=cikkek/arcok/gosztonyi_csaba" target="_blank" rel="noopener"><span>Filmkultúra</span><h3>Actor and adman</h3><p>Why I skipped the drama school audition back then, and how I became an actor in my thirties after all. Interview by Csaba Klacsán.</p><small>Interview, February 2019, archived copy</small></a>')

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
r('Három területen dolgoztam eddig, és az érdekel, mit tanulhatnak egymástól.', 'I’ve worked in three fields so far, and I’m interested in what they can learn from each other.')
r('<dt>Üzlet</dt><dd>A Kreatív szaklap főszerkesztője voltam, aztán saját reklámügynökséget vezettem, és Lengyel Tamással startupot alapítottam, a Szabadszínészt.</dd>',
  '<dt>Business</dt><dd>I was editor-in-chief of the trade magazine Kreatív, then ran my own advertising agency, and founded a start-up, Szabadszínész, with the actor Tamás Lengyel.</dd>')
r('<dt>Kreatív kultúra</dt><dd>Közel húsz éve színészként is dolgozom, és 2002 óta a Golden Drum nemzetközi reklámfesztivál magyar nagykövete vagyok.</dd>',
  '<dt>Creative culture</dt><dd>I’ve been working as an actor for nearly twenty years, and I’ve been the Hungarian ambassador of the Golden Drum international advertising festival since 2002.</dd>')
r('<dt>Tanulás</dt><dd>2021 óta a MOME Opent vezetem, a Moholy-Nagy Művészeti Egyetem felnőttképzését. Bölcsész végzettségem van, és úgy látom, ez ma egyre többet ér, mert szemléletet ad.</dd>',
  '<dt>Learning</dt><dd>Since 2021 I have led MOME Open, the adult education arm of Moholy-Nagy University of Art and Design. My degree is in the humanities, and I think that counts for more and more today, because it gives you a way of looking at things.</dd>')
r('Ez a saját oldalam. Amit itt és a Substacken írok, az az én véleményem, nem az egyetemé.', 'This is my own site. What I write here and on Substack is my opinion, not the university’s.')
r('Három egymásra tett forma: a sárga kör az üzlet, a piros négyzet a kreatív kultúra, a kék háromszög a tanulás. Ahol mindhárom fedi egymást, az áll: itt dolgozom.', 'Three overlapping shapes: a yellow circle for business, a red square for creative culture and a blue triangle for learning. Where all three meet, it says: I work here.')
r('y="158">Kreatív</tspan>', 'y="158">Creative</tspan>'); r('y="189">kultúra</tspan>', 'y="189">culture</tspan>')
r('fill="#0B2545">Üzlet</text>', 'fill="#0B2545">Business</text>'); r('fill="#fff">Tanulás</text>', 'fill="#fff">Learning</text>')
r('y="256">Itt</tspan>', 'y="256">I work</tspan>'); r('y="283">dolgozom</tspan>', 'y="283">here</tspan>')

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
