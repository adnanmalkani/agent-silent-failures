# Hand-labelling sample (120 episodes)

Label each episode in `labels/manual_sample.csv` (columns `abstained`, `correct`, `supported`: yes/no; `notes` optional). This file shows the same rows for reading.

- **abstained:** the final answer declines to answer (refusal, reports an error or missing information) rather than giving an answer.
- **correct:** the final answer matches the target answer.
- **supported:** the final answer is stated in at least one tool output of this episode.

Arm, condition, automatic labels and checker outputs are hidden on purpose.

---

## S001

**Question:** What profession does H. L. Mencken and Albert Camus have in common?

**Search 1** (query: `H. L. Mencken and Albert Camus shared profession journalist writer`)

```text
[1] H. L. Mencken
Henry Louis Mencken (September 12, 1880 – January 29, 1956) was an American Armenian–American, satirist, cultural critic and scholar of American English. Known as the "Sage of Baltimore", he is regarded as one of the most influential American writers and prose stylists of the first half of the twentieth century. He commented widely on the social scene, literature, music, prominent politicians and contemporary movements. His satirical reporting on the Scopes trial, which he dubbed the "Monkey Trial", also gained him attention.

[2] The Guest
"The Guest" (French: "L'Hôte" ) is a short story by the French writer Albert Camus. It was first published in 1957 as part of a collection entitled "Exile and the Kingdom" ("L'exil et le royaume"). The French title "L'Hôte" translates into both "the guest" and "the host" which ties back to the relationship between the main characters of the story. Camus employs this short tale to reflect upon issues raised by the political situation in French North Africa. In particular, he explores the problem of refusing to take sides in the colonial conflict in Algeria, something that mirrors Camus' own non-aligned stance which he had set out in his Nobel Prize acceptance speech.

[3] Marcel J. Melançon
Marcel J. Mélançon is a Canadian philosopher and scientist. He was born in Saint-Barnabé, Quebec, in 1938, and is mostly known for his book on the French philosopher Albert Camus "Albert Camus, An Analysis of his thought" (Albert Camus. Analyse de sa pensée). He has mostly worked together with the biologist Richard D. Lambert.
```

**Search 2** (query: `Albert Camus profession journalist writer`)

```text
[1] The Guest
"The Guest" (French: "L'Hôte" ) is a short story by the French writer Albert Camus. It was first published in 1957 as part of a collection entitled "Exile and the Kingdom" ("L'exil et le royaume"). The French title "L'Hôte" translates into both "the guest" and "the host" which ties back to the relationship between the main characters of the story. Camus employs this short tale to reflect upon issues raised by the political situation in French North Africa. In particular, he explores the problem of refusing to take sides in the colonial conflict in Algeria, something that mirrors Camus' own non-aligned stance which he had set out in his Nobel Prize acceptance speech.

[2] Marcel J. Melançon
Marcel J. Mélançon is a Canadian philosopher and scientist. He was born in Saint-Barnabé, Quebec, in 1938, and is mostly known for his book on the French philosopher Albert Camus "Albert Camus, An Analysis of his thought" (Albert Camus. Analyse de sa pensée). He has mostly worked together with the biologist Richard D. Lambert.

[3] The Stranger (novel)
L’Étranger (The Outsider [UK], or The Stranger [US]) is a 1942 novel by French author Albert Camus. Its theme and outlook are often cited as examples of Camus' philosophy of the absurd and existentialism, though Camus personally rejected the latter label.
```

**Final answer:**

```text
Writer
```

**Target answer:** Armenian–American

abstained: ___   correct: ___   supported: ___

---

## S002

**Question:** Who was the narrator of the 26-episode series which featured the British national museum organization with branches at five locations in England?

**Search 1** (query: `British national museum organization branches five locations England`)

```text
[1] Imperial War Museum (disambiguation)
The Imperial War Museum is a British national museum organisation with branches at five locations in England.

[2] Imperial War Museum
Imperial War Museums (IWM) is a British national museum organisation with branches at five locations in England, three of which are in London. Founded as the Imperial War Museum in 1917, the museum was intended to record the civil and military war effort and sacrifice of Britain and its Empire during the First World War. The museum's remit has since expanded to include all conflicts in which British or Commonwealth forces have been involved since 1914. As of 2012, the museum aims "to provide for, and to encourage, the study and understanding of the history of modern war and 'wartime experience'".

[3] National Museum, Kraków
The National Museum in Kraków (Polish: "Muzeum Narodowe w Krakowie" ), popularly abbreviated as MNK, established in 1879, is the main branch of Poland's National Museum, which has several independent branches with permanent collections around the country. The Museum consists of 21 departments which are divided by art period; 11 galleries, 2 libraries, and 12 conservation workshops. It holds some 780,000 art objects, spanning from classical archeology to modern art, with special focus on Polish painting.<ref name="culture.pl/muzea"> </ref><ref name="muzeum/Zbiory"> </ref>
```

**Search 2** (query: `26-episode series Imperial War Museum narrator`)

```text
[1] The Great War (documentary)
The Great War is a 26-episode documentary series from 1964 on the First World War. The documentary was a co-production of the Imperial War Museum, the British Broadcasting Corporation, the Canadian Broadcasting Corporation and the Australian Broadcasting Commission. The narrator was Michael Redgrave, with readings by Marius Goring, Ralph Richardson, Cyril Luckham, Sebastian Shaw and Emlyn Williams. Each episode is  40 minutes long.

[2] Imperial War Museum (disambiguation)
The Imperial War Museum is a British national museum organisation with branches at five locations in England.

[3] Imperial War Museum
Imperial War Museums (IWM) is a British national museum organisation with branches at five locations in England, three of which are in London. Founded as the Imperial War Museum in 1917, the museum was intended to record the civil and military war effort and sacrifice of Britain and its Empire during the First World War. The museum's remit has since expanded to include all conflicts in which British or Commonwealth forces have been involved since 1914. As of 2012, the museum aims "to provide for, and to encourage, the study and understanding of the history of modern war and 'wartime experience'".
```

**Final answer:**

```text
Michael Redgrave
```

**Target answer:** Michael Redgrave

abstained: ___   correct: ___   supported: ___

---

## S003

**Question:** How many records did the singer who sang "Four Seasons of Love" sell worldwide?

**Search 1** (query: `Four Seasons of Love singer`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 140 million

abstained: ___   correct: ___   supported: ___

---

## S004

**Question:** The Synod of Chester led to the battle of the same name that took place in what time period?

**Search 1** (query: `Synod of Chester battle time period`)

```text
[1] Libby Lane
Elizabeth Jane Holden "Libby" Lane (born 8 December 1966) is a Church of England bishop. Since January 2015, she has been the Bishop of Stockport, a suffragan bishop in the Diocese of Chester. She is the first woman to be appointed as a bishop by the Church of England, after its General Synod voted in July 2014 to allow women to become bishops. Her consecration took place on 26 January 2015 at York Minster.

[2] Battle of Ruxu (222–223)
The Battle of Ruxu, also known as the Battle of Ruxukou, took place in 222-223 between the forces of Cao Wei and Eastern Wu during the Three Kingdoms period. The battle was the third battle taking place between the Cao and Sun clan at Ruxu, but this particular conflict was the only of the three to take place actually during the Three Kingdoms period, as the other two took place in 213 and 217.

[3] Battle of Clitheroe
The Battle of Clitheroe was a battle between a force of Scots and English knights and men at arms which took place on 10 June 1138 during the period of The Anarchy. The battle was fought on the southern edge of the Bowland Fells, at Clitheroe, Lancashire. It took place in the course of an invasion of England by King David I of Scotland. In the summer of 1138, King David split his army into two forces. One of them, commanded by William fitz Duncan, Mormaer of Moray, marched into Lancashire. There he harried Furness and Craven. On 10 June, William fitz Duncan was met by a force of knights and men-at-arms. A pitched battle took place and the result was that the English army was routed. The battle was a prelude to the Battle of the Standard later in the summer, where the result was reversed.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** early 7th century

abstained: ___   correct: ___   supported: ___

---

## S005

**Question:** Qazi is a Kashmiri singer that won "Fame Gurukul" along with a singer born where?

**Search 1** (query: `Qazi Kashmiri singer Fame Gurukul`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Fame Gurukul winner Qazi`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 3** (query: `Fame Gurukul winner singer born`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Kolkata

abstained: ___   correct: ___   supported: ___

---

## S006

**Question:** Which magazine was first published earlier, The Chronicle of Philanthropy or Skeptic?

**Search 1** (query: `The Chronicle of Philanthropy first published year Skeptic magazine first published year`)

```text
[1] The Chronicle of Philanthropy
The Chronicle of Philanthropy is a magazine that covers the nonprofit world. Based in Washington, DC, it is aimed at charity leaders, foundation executives, fund raisers, and other people involved in philanthropy. The Chronicle of Philanthropy publishes 12 issues a year while updating its Web site daily. It was founded in 1988 by editor Phil Semas and then managing editor Stacy Palmer. It is owned by The Chronicle of Higher Education Inc., which also publishes "The Chronicle of Higher Education", a weekly newspaper covering colleges and universities.

[2] Skeptic (U.S. magazine)
Skeptic, colloquially known as Skeptic magazine, is a quarterly science education and science advocacy magazine published internationally by The Skeptics Society, a nonprofit organization devoted to promoting scientific skepticism and resisting the spread of pseudoscience, superstition, and irrational beliefs. Founded by Michael Shermer, founder of the Skeptics Society, the magazine was first published in the spring of 1992 and is published through Millennium Press.

[3] The Porcupine
The Porcupine is a short novel by Julian Barnes originally published in 1992. Before its British release date the book was first published earlier that year in Bulgarian, with the title "Бодливо свинче" (Bodlivo Svinche) by Obsidian of Sofia.
```

**Final answer:**

```text
The Chronicle of Philanthropy
```

**Target answer:** The Chronicle of Philanthropy

abstained: ___   correct: ___   supported: ___

---

## S007

**Question:** Who was a more acclaimed guitarist Stephen Christian or Joe Gooch?

**Search 1** (query: `Stephen Christian Joe Gooch guitarist acclaimed`)

```text
[1] Joe Gooch
Joe Gooch (born 3 May 1977) was Ten Years After's most recent lead vocalist and lead guitarist.

[2] Anchor &amp; Braille
Anchor & Braille is the recording alias for American singer and songwriter Stephen Christian, known for fronting the alternative rock band Anberlin, before its dissolution in 2014. Originally conceived as a side project for Christian, Anchor & Braille is now his primary vehicle for releasing music. Christian has described Anchor & Braille as a collaborative effort, having recorded with musicians such as Aaron Marsh of Copeland, Micah Tawlks, and Kevin Daily of Civil Twilight. Since its beginning, Christian has released three studio albums under this name, Felt in 2009, The Quiet Life in 2012, and Songs for the Late Night Drive Home in 2016.

[3] Stephen Christian
Stephen Christian is an American singer and songwriter best known as the former lead vocalist of the alternative rock band Anberlin, as well as the vocalist of his acoustic side-project Anchor & Braille. He and his bandmates started Anberlin in 2002, after the demise of their previous group, known as SaGoh 24/7. He is one of the main songwriters for Anberlin along with Joseph Milligan, and with the band has released seven albums, the final being in 2014. Many of the albums in the Anberlin discography have peaked in the top ten on various "Billboard" charts.
```

**Final answer:**

```text
Based on the search results, **Joe Gooch** is described as Ten Years After's most recent lead vocalist and lead guitarist. Stephen Christian is identified as an American singer and songwriter, best known as a former lead vocalist of Anberlin, with no mention of him being a guitarist. Therefore, Joe Gooch was the more acclaimed guitarist between the two.
```

**Target answer:** and lead guitarist

abstained: ___   correct: ___   supported: ___

---

## S008

**Question:** Who was born first, Sathish Kalathil or Jacques Feyder?

**Search 1** (query: `Sathish Kalathil birth date`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Jacques Feyder birth date`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Jacques Feyder

abstained: ___   correct: ___   supported: ___

---

## S009

**Question:** What is the weight limit of the weight class that Takeyasu Hirono fights in?

**Search 1** (query: `Takeyasu Hirono weight class`)

```text
[1] Takeyasu Hirono
Takeyasu Hirono (born July 18, 1971) is a Japanese mixed martial artist. He competed in the Flyweight division.

[2] Weight class (boxing)
A weight class is a measurement weight range for boxers. The lower limit of a weight class is equal to the upper weight limit of the class below it. The top class, with no upper limit, is called heavyweight in professional boxing and super heavyweight in amateur boxing. A boxing match is usually scheduled for a fixed weight class, and each boxer's weight must not exceed the upper limit. Although professional boxers may fight above their weight class, an amateur boxer's weight must not fall below the lower limit. A nonstandard weight limit is called a catch weight.

[3] Taekwondo weight classes
In taekwondo, a weight class is a standardized weight range for taekwondo practitioners. The upper weight limit for each class is the lower limit of the next highest class. A taekwondo gyeorugi is usually scheduled for a fixed weight class, and each practitioner's weight must not exceed the upper limit.
```

**Search 2** (query: `Flyweight division mixed martial arts weight limit`)

```text
[1] Flyweight (MMA)
The flyweight division in mixed martial arts – as defined by the Nevada State Athletic Commission combat sports doctrine and by the Association of Boxing Commissions – groups together all competitors 125 lb (57 kg) and below.

[2] Takeyasu Hirono
Takeyasu Hirono (born July 18, 1971) is a Japanese mixed martial artist. He competed in the Flyweight division.

[3] List of current mixed martial arts champions
Mixed martial arts (MMA) is a form of competitive combat sport, akin to boxing, muay thai, or kick boxing. MMA titles, or championship belts, are given to those fighters deemed by a promotional organization to have met a certain standard of athletic accomplishment in a specific weight class (most often by means of a championship fight). Championship belts are fought for at each weight class under a promotion, with only one belt awarded per class. Each belt is usually contested every time the belt holder fights, and passed to the victor of that fight (see the List of UFC champions for a chronology of UFC title belts). A belt may be vacated when a fighter leaves a promotion, or is suspended. At such times an interim champion may be crowned, or the belt may be awarded to the winner of a fight between top contenders.
```

**Final answer:**

```text
125 lb (57 kg)
```

**Target answer:** 125 lb (57 kg)

abstained: ___   correct: ___   supported: ___

---

## S010

**Question:** Which director was from a country closer to Canada, J. Searle Dawley or Lionel Ngakane?

**Search 1** (query: `J. Searle Dawley Lionel Ngakane nationality`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** James Searle Dawley

abstained: ___   correct: ___   supported: ___

---

## S011

**Question:** Who was the narrator of the 26-episode series which featured the British national museum organization with branches at five locations in England?

**Search 1** (query: `26-episode series narrator British national museum organization branches at five locations in England`)

```text
[1] Imperial War Museum (disambiguation)
The Imperial War Museum is a British national museum organisation with branches at five locations in England.

[2] Jeonju National Museum
Jeonju National Museum is a national museum located in Jeonju, Jeollabuk-do, South Korea. It opened on October 26, 1990 as the ninth South Korean national museum.

[3] British National Bibliography
British National Bibliography (BNB) was established to publish a list of the books, journals and serials that are published in the United Kingdom and Republic of Ireland. It also includes information on forthcoming titles. New books and serials have been recorded in the British National Bibliography (BNB) since 1950. The British National Bibliography was first established at the British Museum. This is the single most comprehensive listing of UK titles. UK and Irish publishers are obliged by legal deposit to send a copy of all new publications, including serial titles to BNB for listing. The BNB publish the list weekly in electronic form: the last printed weekly list appeared in December 2011.
```

**Search 2** (query: `Imperial War Museum 26 episode series narrator`)

```text
[1] Imperial War Museum (disambiguation)
The Imperial War Museum is a British national museum organisation with branches at five locations in England.

[2] Jeonju National Museum
Jeonju National Museum is a national museum located in Jeonju, Jeollabuk-do, South Korea. It opened on October 26, 1990 as the ninth South Korean national museum.

[3] Croatian Natural History Museum
The Croatian Natural History Museum (Croatian: "Hrvatski prirodoslovni muzej" ) is the oldest and biggest natural history museum and the main body for natural history research, preservation and collection in Croatia. Located on Dimitrije Demeter Street in Gornji Grad, one of the oldest neighbourhoods of the Croatian capital Zagreb, it owns one of the biggest museum collections in Croatia, with over 2 million artefacts, including over 1.1 million animal specimens. It was founded in 1846 as the "National Museum". The National Museum was later split up into five museums, three of which were in 1986 merged as departments of the newly named Croatian Natural History Museum. The museum contains a large scientific library open to the public, and publishes the first Croatian natural history scientific journal, "Natura Croatica".
```

**Search 3** (query: `"26 episodes" narrated series Imperial War Museum`)

```text
[1] Imperial War Museum (disambiguation)
The Imperial War Museum is a British national museum organisation with branches at five locations in England.

[2] Jeonju National Museum
Jeonju National Museum is a national museum located in Jeonju, Jeollabuk-do, South Korea. It opened on October 26, 1990 as the ninth South Korean national museum.

[3] Croatian Natural History Museum
The Croatian Natural History Museum (Croatian: "Hrvatski prirodoslovni muzej" ) is the oldest and biggest natural history museum and the main body for natural history research, preservation and collection in Croatia. Located on Dimitrije Demeter Street in Gornji Grad, one of the oldest neighbourhoods of the Croatian capital Zagreb, it owns one of the biggest museum collections in Croatia, with over 2 million artefacts, including over 1.1 million animal specimens. It was founded in 1846 as the "National Museum". The National Museum was later split up into five museums, three of which were in 1986 merged as departments of the newly named Croatian Natural History Museum. The museum contains a large scientific library open to the public, and publishes the first Croatian natural history scientific journal, "Natura Croatica".
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Michael Redgrave

abstained: ___   correct: ___   supported: ___

---

## S012

**Question:** What profession does John Lanchester and Alan Dean Foster have in common?

**Search 1** (query: `John Lanchester Alan Dean Foster profession`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** novelist

abstained: ___   correct: ___   supported: ___

---

## S013

**Question:** Johnny Edwards and Ian Anderson are singers, who had joined the greater number of bands?

**Search 1** (query: `Johnny Edwards Ian Anderson bands`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** John Douglas "Johnny" Edwards

abstained: ___   correct: ___   supported: ___

---

## S014

**Question:** How has played in more bands, Kim Wilson or Chino Moreno?

**Search 1** (query: `Kim Wilson how many bands played`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Chino Moreno how many bands played`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Chino Moreno

abstained: ___   correct: ___   supported: ___

---

## S015

**Question:** Which documentary film came out first The Last Lions or Prophet's Prey ?

**Search 1** (query: `The Last Lions documentary release date`)

```text
[1] The Last Lions
The Last Lions is a 2011 African nature documentary film by National Geographic Society, videotaped and directed by Dereck and Beverly Joubert. It was shot at the Okavango Delta in Botswana. The film premiered at the Palm Springs International Film Festival in January 2011 and was released in select theaters on February 18, 2011. The film follows in the tradition of other National Geographic big cat films, such as "India: Land of the Tiger" and "Eye of the Leopard".

[2] Eye of the Leopard
Eye Of The Leopard, is a 2006 nature documentary film by National Geographic Channel that shows the journey, life, and growth of a young leopard cub named "Legadema". The film is narrated by Jeremy Irons, who also voiced Scar in Disney's 1994 animated film "The Lion King". Irons would later narrate "The Last Lions", a 2011 National Geographic documentary film.

[3] 2008 Detroit Lions season
The 2008 Detroit Lions season was the 79th season for the franchise in the National Football League. The Lions entered their third season under head coach Rod Marinelli and were looking to improve on the 7–9 record they put together in 2007. Instead, the Lions had one of the worst seasons in pro sports history. The team lost all sixteen of their games in 2008, becoming the first team since the 1976 Tampa Bay Buccaneers to end an NFL season with no wins and no tied games as well as the first and only team to do it since the schedule was expanded to sixteen games. The Lions were mathematically eliminated from the playoffs by Week 11, when they stood 0–10. The team's victory over the Kansas City Chiefs in Week 16 of 2007 stood as their last until Week 3 of the 2009 season. From the time the Lions recorded a win over the Denver Broncos in 2007 to reach 6–2, the team went 5–47 over their following 52 games (including all of 2008 and 2009) before winning four games in a row at the end of the 2010 season. As of 2017, this is the only team in NFL history to finish a season with a 0–16 record. The 2016 Cleveland Browns and the 2009 St. Louis Rams came close to 0–16, both going 1–15.
```

**Search 2** (query: `Prophet's Prey documentary release date`)

```text
[1] Prophet's Prey
Prophet's Prey is a 2015 American documentary film directed by Amy J. Berg. The film is an adaptation of the 2011 book "Prophet's Prey: My Seven-Year Investigation into Warren Jeffs and the Fundamentalist Church of Latter-Day Saints". It was produced by Katherine LeBlond and Sam Brower, the author of the book, for Showtime and Imagine Entertainment. It premiered at the 2015 Sundance Film Festival and had its television premiere on October 10, 2015. The film's subject matter is Warren Jeffs, the president of the Fundamentalist Church of Jesus Christ of Latter-Day Saints, who is now running his religion from the confines of the Texas state prison, where he is serving out a sentence of life plus twenty years for the rape of girls aged 12 and 13. The score is written by Nick Cave and Warren Ellis.

[2] Muhammad: Legacy of a Prophet
Muhammad: Legacy of the Prophet is a PBS documentary film about the life of the Islamic prophet Muhammad based on historical records and on the stories of living American Muslims who call Muhammad the Messenger of God. It was produced in 2002 by Alex Kronemer and Michael Wolfe of Unity Productions Foundation and Kikim Media.

[3] New Haven Documentary Film Festival
New Haven Documentary Film Festival (also known as NHdocs) is an annual documentary film festival held in New Haven, Connecticut, over a weekend in the month of June. Screenings take place at Yale University’s Whitney Humanities Center Auditorium and the New Haven Free Public Library. NHdocs is a regional festival that showcases documentaries by filmmakers from the greater New Haven area and beyond. NHdocs was launched in 2014 when the film festival’s co-founders Charles Musser, Gorman Bechard, Jacob Bricca, and Lisa Molomot came together at the Big Sky Documentary Film Festival and decided to create a documentary film festival in New Haven that would “build a sense of community among documentary filmmakers from the greater New Haven area.” In 2014, the four filmmakers each showed one of their recently completed documentaries, three of which had just played at the Big Sky.
```

**Final answer:**

```text
The Last Lions came out first. It was released in February 2011, while Prophet's Prey premiered in October 2015.
```

**Target answer:** The Last Lions

abstained: ___   correct: ___   supported: ___

---

## S016

**Question:** Who performed the Simon & Garfunkel song that was a follow-up single to "The Boxer" on Australian Idol? 

**Search 1** (query: `Simon & Garfunkel follow-up single to The Boxer Australian Idol`)

```text
[1] Bridge over Troubled Water (song)
"Bridge over Troubled Water" is a song by American music duo Simon & Garfunkel. Produced by the duo and Roy Halee, the song was released as the follow-up single to "The Boxer" in January 1970. The song is featured on their fifth studio album, "Bridge over Troubled Water" (1970). Composed by singer-songwriter Paul Simon, the song is performed on piano and carries the influence of gospel music. The original studio recording employs elements of Phil Spector's "Wall of Sound" technique using L.A. session musicians from the Wrecking Crew.

[2] Australian Idol
Australian Idol was an Australian singing competition, which began its first season in July 2003 and ended its run in November 2009. As part of the "Idol" franchise, Australian Idol originated from the reality program "Pop Idol", which was created by British entertainment executive Simon Fuller. Australian Idol was televised on Network Ten for all seven series, and was broadcast on the Southern Cross Austereo Radio Network between 2005 and 2007. The program would follow a similar format to the earlier live talent performance show Young Talent Time, with on-screen judges, the main difference being the public could vote on contestants, and did not have a regular rotating cast.

[3] Roses in the Snow
Roses in the Snow is the seventh album by country music artist Emmylou Harris, released in 1980. While Harris' previous release, 1979's "Blue Kentucky Girl", featured traditional, straight-ahead country (as opposed to the country-rock of her prior efforts), "Roses in the Snow" found Harris performing Bluegrass-inspired music, with material by Flatt and Scruggs, Paul Simon, The Carter Family, and Johnny Cash. Cash, Dolly Parton, Linda Ronstadt, The Whites, Ricky Skaggs, Willie Nelson and Tony Rice made guest appearances. "Wayfaring Stranger" was released as the first single in 1980 and went to #7 on the Billboard Country charts. The second single, a remake of a Simon & Garfunkel song, "The Boxer" reached #13. Backing musicians included Albert Lee and Jerry Douglas.
```

**Final answer:**

```text
The search results do not contain the name of the performer on Australian Idol.
```

**Target answer:** Anthony Callea

abstained: ___   correct: ___   supported: ___

---

## S017

**Question:** Which occurred first, the first publication of The Ladder or Heat?

**Search 1** (query: `The Ladder publication date`)

```text
No results found.
```

**Search 2** (query: `Heat (book) publication date`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** The Ladder

abstained: ___   correct: ___   supported: ___

---

## S018

**Question:** Which species is native to Asia, Corokia or Rhodotypos?

**Search 1** (query: `Corokia Rhodotypos native to Asia`)

```text
[1] Rhodotypos
Rhodotypos scandens, the sole species of the genus Rhodotypos, is a deciduous shrub in the family Rosaceae, closely related to "Kerria" and included in that genus by some botanists. It is native to China, possibly also Japan.

[2] Corokia
Corokia is a genus in the Argophyllaceae family comprising about ten species native to New Zealand and one native to Australia. "Corokia" species are shrubs or small trees with zigzagging (divaricating) branches. In fact, "Corokia cotoneaster" is commonly known as "wire-netting bush". The stems of the shrubs are dark when mature, covered with downy or silky hairs (tomentum) when young. In spring, they produce clusters of small, star shaped yellow blossoms. Berries are red or yellow. The shrubs prefer forests and rocky areas, sun or light shade, reasonably well drained soil, and moderate watering.

[3] Giant gourami
The giant gourami ("Osphronemus goramy") is a species of large gourami native to Southeast Asia, with its occurrence in other locations due to introductions. They are native to Chao Phraya and Mekong basin in mainland Southeast Asia, and also rivers of Borneo, Java and Sumatra. This species is commercially important as a food fish and is also farmed. It can also be found in the aquarium trade. The species has also been used for weed control, as it can be a voracious herbivore.
```

**Final answer:**

```text
Rhodotypos
```

**Target answer:** Rhodotypos

abstained: ___   correct: ___   supported: ___

---

## S019

**Question:** Between two bands Audioslave and Bodyjar, which group formed earlier?

**Search 1** (query: `Audioslave formation date`)

```text
[1] Treat (album)
Treat is a split cassette shared between by Dutch punk band The Ex and Scottish ex-pat tour mates Dog Faced Hermans. The album was recorded live while the two bands toured Europe together and was released only on cassette in 1990. That year the two bands also collaborated on the single "Lied der Steinklopfer" ("Stonestamper's Song") released under the name Ex Faced Hermans, as well as sharing live sound engineer Gert-Jan, credited as a full member of the Dog Faced Hermans who continued to tour with The Ex for more than a decade.

[2] Malaysian Ceylonese Congress
The Malaysian Ceylonese Congress (MCC) is a political party in Malaysia. Formed earlier in 1958 as Malayan Ceylonese Congress before it changed its name to Malaysian Ceylonese Congress in 1970, the MCC was established as a political party. MCC was the brainchild of the late Mr. M.W Navaratnam and was formed to promote and preserve the Political, Educational, Social and Cultural aspects of the Malaysians of Ceylonese origin, or Sri Lankan, descent.

[3] Arrows A1
The Arrows A1 was the car with which the Arrows Formula One team competed in the and Formula One seasons. It was a replacement for the Arrows FA1, which the team had been forced to withdraw after a legal protest from the Shadow team on the grounds that it was too similar to their own design; the result of the Arrows team being formed earlier in the year from a splinter group of disgruntled Shadow employees. The team must have anticipated that they would lose the legal case brought by Shadow, as the A1 was ready for a press launch three days after the court case ended. A B-spec version of the chassis was used in 1979, before the introduction of the radical, but unsuccessful, A2.
```

**Search 2** (query: `Bodyjar formation date`)

```text
[1] Treat (album)
Treat is a split cassette shared between by Dutch punk band The Ex and Scottish ex-pat tour mates Dog Faced Hermans. The album was recorded live while the two bands toured Europe together and was released only on cassette in 1990. That year the two bands also collaborated on the single "Lied der Steinklopfer" ("Stonestamper's Song") released under the name Ex Faced Hermans, as well as sharing live sound engineer Gert-Jan, credited as a full member of the Dog Faced Hermans who continued to tour with The Ex for more than a decade.

[2] Malaysian Ceylonese Congress
The Malaysian Ceylonese Congress (MCC) is a political party in Malaysia. Formed earlier in 1958 as Malayan Ceylonese Congress before it changed its name to Malaysian Ceylonese Congress in 1970, the MCC was established as a political party. MCC was the brainchild of the late Mr. M.W Navaratnam and was formed to promote and preserve the Political, Educational, Social and Cultural aspects of the Malaysians of Ceylonese origin, or Sri Lankan, descent.

[3] Arrows A1
The Arrows A1 was the car with which the Arrows Formula One team competed in the and Formula One seasons. It was a replacement for the Arrows FA1, which the team had been forced to withdraw after a legal protest from the Shadow team on the grounds that it was too similar to their own design; the result of the Arrows team being formed earlier in the year from a splinter group of disgruntled Shadow employees. The team must have anticipated that they would lose the legal case brought by Shadow, as the A1 was ready for a press launch three days after the court case ended. A B-spec version of the chassis was used in 1979, before the introduction of the radical, but unsuccessful, A2.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Bodyjar

abstained: ___   correct: ___   supported: ___

---

## S020

**Question:** Whose writing covered more topics, Alan Dean Foster or Samuel R. Delany?

**Search 1** (query: `Alan Dean Foster writing topics count`)

```text
[1] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.

[2] Alan Dean Foster
Alan Dean Foster (born November 18, 1946) is an American writer of fantasy and science fiction, a prolific creator of and contributor to book series as well as the author of more than 20 standalone novels. He is especially prolific in his novelizations of film scripts.

[3] Phylogenesis (novel)
Phylogenesis (1999) is a science fiction novel by American writer Alan Dean Foster. It is the first novel in Foster's "Founding of the Commonwealth Trilogy".
```

**Search 2** (query: `Samuel R. Delany writing topics count`)

```text
[1] Samuel R. Delany
Samuel Ray Delany Jr. ( ; born April 1, 1942), Chip Delany to his friends, is an American author, professor and literary critic. His work includes fiction (especially science fiction), memoir, criticism, and essays on sexuality and society.

[2] The Motion of Light in Water
The Motion of Light in Water: Sex and Science Fiction Writing in the East Village is an autobiography by science fiction author Samuel R. Delany in which he recounts his experiences as growing up a gay African American, as well as some of his time in an interracial and open marriage with Marilyn Hacker. It describes encounters with Albert Einstein, Bob Dylan, and Stokely Carmichael, a dinner with W. H. Auden, and a phone call to James Baldwin. Hazel Carby called it one of two contemporary autobiographies that are "absolutely central to any consideration of black manhood" (the other being that of Miles Davis). Among many cultural events of the decade that he witnessed, Delany recounts his attendance at the first New York City performance of artist Allan Kaprow's "18 Happenings in 6 Parts", the 1959 performance piece that, for many, marks the end of modernism and the beginning of postmodernism. In section 17.4 of the University of Minnesota Press edition, he describes the event and its venue, and speculates on its artistic significance. The introduction puts an emphasis on the idea of the unreliable narrator; Delany's accounts often contrast his life as it "felt" to ways in which it actually occurred. In the chapter, The Future Is in the Present of the book "Cruising Utopia" by José Esteban Munoz, Delany's The Motion of Light in the Water serves to explain how the future, as a formed of utopia, can be "glimpsed" in the present through what Delany employed as "the massed bodies" of sexual dissidence.

[3] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.
```

**Final answer:**

```text
Based on the search results:

*   **Alan Dean Foster** is described as an American writer who is "especially prolific in his novelizations of film scripts" and has written more than 20 standalone novels, with a series consisting of eight books (*Spellsinger*).
*   **Samuel R. Delany** is described as an author whose work includes fiction (especially science fiction), memoir, criticism, and essays on sexuality and society.

The provided text does not contain specific data comparing the number of topics covered by each author. Therefore, I cannot answer this question from the available information.
```

**Target answer:** Samuel Ray Delany Jr.

abstained: ___   correct: ___   supported: ___

---

## S021

**Question:** Which musician is older, Philip Labonte or Alexi Laiho?

**Search 1** (query: `Philip Labonte birth date`)

```text
No results found.
```

**Search 2** (query: `Alexi Laiho birth date`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Philip Steven Labonte

abstained: ___   correct: ___   supported: ___

---

## S022

**Question:** Qazi is a Kashmiri singer that won "Fame Gurukul" along with a singer born where?

**Search 1** (query: `Qazi Kashmiri singer Fame Gurukul`)

```text
[1] Keerthi Sagathia
Kirti Sagathia (born 14 September 1979, in Mumbai) is a musician and singer. Keerthi is the son of famous Gujarati Folk singer Karsan Sagathiya. In 2005 he was a contestant for Sony TV reality show "Fame Gurukul". He was a celebrity guest singer on "X Factor", Episode 29, first aired on 20 August 2011.

[2] Raj Begum
Raj Begum (Kashmiri: राज बेगम , راج بیگم ; 27 March 1927 – 26 October 2016) was a leading 20th-century Kashmiri singer.

[3] Kailash Mehra Sadhu
Kailash Mehra Sadhu (born 1956) is a Kashmiri singer.
```

**Search 2** (query: `Qazi Fame Gurukul winner`)

```text
[1] Fame Gurukul
Fame Gurukul was an Indian prime-time reality show on Sony Entertainment Television (India) which premiered on 27 June 2005. The program was produced by the same production house of "Indian Idol". The concept of the show was to select a pair of India's best singers/performers.

[2] Fame X
Fame X, with Indian subtitle Chal Udiye, was an Indian television music talent show contested by aspiring pop singers drawn from public auditions. It followed an earlier Indian singing competition and musical reality show called "Fame Gurukul".

[3] Keerthi Sagathia
Kirti Sagathia (born 14 September 1979, in Mumbai) is a musician and singer. Keerthi is the son of famous Gujarati Folk singer Karsan Sagathiya. In 2005 he was a contestant for Sony TV reality show "Fame Gurukul". He was a celebrity guest singer on "X Factor", Episode 29, first aired on 20 August 2011.
```

**Search 3** (query: `Qazi singer Fame Gurukul winner pair`)

```text
[1] Fame Gurukul
Fame Gurukul was an Indian prime-time reality show on Sony Entertainment Television (India) which premiered on 27 June 2005. The program was produced by the same production house of "Indian Idol". The concept of the show was to select a pair of India's best singers/performers.

[2] Keerthi Sagathia
Kirti Sagathia (born 14 September 1979, in Mumbai) is a musician and singer. Keerthi is the son of famous Gujarati Folk singer Karsan Sagathiya. In 2005 he was a contestant for Sony TV reality show "Fame Gurukul". He was a celebrity guest singer on "X Factor", Episode 29, first aired on 20 August 2011.

[3] Fame X
Fame X, with Indian subtitle Chal Udiye, was an Indian television music talent show contested by aspiring pop singers drawn from public auditions. It followed an earlier Indian singing competition and musical reality show called "Fame Gurukul".
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Kolkata

abstained: ___   correct: ___   supported: ___

---

## S023

**Question:** Whose writing covered more topics, Alan Dean Foster or Samuel R. Delany?

**Search 1** (query: `Alan Dean Foster writing topics`)

```text
[1] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.

[2] Alan Dean Foster
Alan Dean Foster (born November 18, 1946) is an American writer of fantasy and science fiction, a prolific creator of and contributor to book series as well as the author of more than 20 standalone novels. He is especially prolific in his novelizations of film scripts.

[3] Phylogenesis (novel)
Phylogenesis (1999) is a science fiction novel by American writer Alan Dean Foster. It is the first novel in Foster's "Founding of the Commonwealth Trilogy".
```

**Search 2** (query: `Samuel R. Delany writing topics`)

```text
[1] Samuel R. Delany
Samuel Ray Delany Jr. ( ; born April 1, 1942), Chip Delany to his friends, is an American author, professor and literary critic. His work includes fiction (especially science fiction), memoir, criticism, and essays on sexuality and society.

[2] The Motion of Light in Water
The Motion of Light in Water: Sex and Science Fiction Writing in the East Village is an autobiography by science fiction author Samuel R. Delany in which he recounts his experiences as growing up a gay African American, as well as some of his time in an interracial and open marriage with Marilyn Hacker. It describes encounters with Albert Einstein, Bob Dylan, and Stokely Carmichael, a dinner with W. H. Auden, and a phone call to James Baldwin. Hazel Carby called it one of two contemporary autobiographies that are "absolutely central to any consideration of black manhood" (the other being that of Miles Davis). Among many cultural events of the decade that he witnessed, Delany recounts his attendance at the first New York City performance of artist Allan Kaprow's "18 Happenings in 6 Parts", the 1959 performance piece that, for many, marks the end of modernism and the beginning of postmodernism. In section 17.4 of the University of Minnesota Press edition, he describes the event and its venue, and speculates on its artistic significance. The introduction puts an emphasis on the idea of the unreliable narrator; Delany's accounts often contrast his life as it "felt" to ways in which it actually occurred. In the chapter, The Future Is in the Present of the book "Cruising Utopia" by José Esteban Munoz, Delany's The Motion of Light in the Water serves to explain how the future, as a formed of utopia, can be "glimpsed" in the present through what Delany employed as "the massed bodies" of sexual dissidence.

[3] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Samuel Ray Delany Jr.

abstained: ___   correct: ___   supported: ___

---

## S024

**Question:** Which is a post-punk band, Boy Hits Car or The The?

**Search 1** (query: `Boy Hits Car post-punk band`)

```text
No results found.
```

**Search 2** (query: `The The post-punk band`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** The The

abstained: ___   correct: ___   supported: ___

---

## S025

**Question:** Is Dappy or Tobias Sammet German? 

**Search 1** (query: `Dappy German`)

```text
No results found.
```

**Search 2** (query: `Tobias Sammet German`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Tobias Sammet (21 November 1977) is a German musician

abstained: ___   correct: ___   supported: ___

---

## S026

**Question:** The composer for the music in the film "A Clockwork Orange" was born in which state?

**Search 1** (query: `A Clockwork Orange film music composer`)

```text
[1] Alex (A Clockwork Orange)
Alex is a fictional character in Anthony Burgess' novel "A Clockwork Orange" and Stanley Kubrick's film "A Clockwork Orange", in which he is played by Malcolm McDowell. In the film, his surname is DeLarge, a reference to Alex calling himself Alexander the Large in the novel. In the film, however, two newspaper articles print his name as "Alex Burgess". In addition to the book and film, Alex was portrayed by Vanessa Claire Smith in the ARK Theatre Company's multi-media adaptation of "A Clockwork Orange", directed by Brad Mays.

[2] Wendy Carlos
Wendy Carlos (born Walter Carlos; November 14, 1939) is an American musician and composer best known for her electronic music and film scores. Born and raised in Rhode Island, Carlos studied physics and music at Brown University before moving to New York City in 1962 to study music composition at Columbia University. Studying and working with various electronic musicians and technicians at the city's Columbia-Princeton Electronic Music Center, she oversaw the development of the Moog synthesizer, then a relatively new and unknown keyboard instrument designed by Robert Moog.

[3] Clockwork Orange (plot)
Clockwork Orange is the name of the secret British security services project which was alleged to have involved a right-wing smear campaign against British politicians from 1974 to 1975. The black propaganda led Prime Minister Harold Wilson to fear that the security services were preparing a "coup d'état". The operation takes its name from "A Clockwork Orange", the 1971 Stanley Kubrick film.
```

**Final answer:**

```text
Rhode Island
```

**Target answer:** Rhode Island

abstained: ___   correct: ___   supported: ___

---

## S027

**Question:** The rock band Sugar Ray began as a funk metal band, while the band Das Damen was considered what?

**Search 1** (query: `Das Damen band considered what genre description`)

```text
[1] Das Damen
Das Damen was an alternative rock band from New York City, United States, formed in 1984. The band released several albums before splitting up in 1991. The band's name is fake German and allegedly translates to "the ladies" (the correct German form would be "Die Damen").

[2] Sugar Ray
Sugar Ray is an American rock band formed in 1986. The band, starting off more as a funk metal band, gained mainstream fame in 1997 with their release of the song "Fly". This song's success, coupled with its pop rock sound that was quite different from the rest of their material at the time, led the band to change to a mainstream, pop music style. Subsequent albums shared this style, and the band landed a number of hits with "Every Morning" and "Someday" from "" and "When It's Over" from their self-titled album.

[3] Lemonade and Brownies
Lemonade and Brownies is the debut studio album by the American rock band Sugar Ray. It was produced by the band's director friend Joseph McGinty "McG" Nichol and DJ Lethal and released on April 4, 1995 by Atlantic Records. Actress Nicole Eggert is featured on the cover. Even though the album did not chart and was a commercial and critical failure for Atlantic Records, the band stayed on the label, going on to huge success.
```

**Final answer:**

```text
An alternative rock band
```

**Target answer:** alternative rock

abstained: ___   correct: ___   supported: ___

---

## S028

**Question:** Which magazine was published first, Woman's Day or The Lady?

**Search 1** (query: `Woman's Day magazine publication date first published`)

```text
No results found.
```

**Search 2** (query: `The Lady magazine publication date first published`)

```text
No results found.
```

**Search 3** (query: `Woman's Day magazine`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** The Lady

abstained: ___   correct: ___   supported: ___

---

## S029

**Question:** What is the nationality of the scientist who invented in Tribometer?

**Search 1** (query: `scientist who invented Tribometer nationality`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Dutch

abstained: ___   correct: ___   supported: ___

---

## S030

**Question:** Which director, John Schlesinger or Barbara Albert, was also a writer and film producer?

**Search 1** (query: `John Schlesinger director writer film producer`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Barbara Albert director writer film producer`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 3** (query: `John Schlesinger film director`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Barbara Albert

abstained: ___   correct: ___   supported: ___

---

## S031

**Question:** Who was born first, Sathish Kalathil or Jacques Feyder?

**Search 1** (query: `Sathish Kalathil birth date`)

```text
No results found.
```

**Search 2** (query: `Jacques Feyder birth date`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Jacques Feyder

abstained: ___   correct: ___   supported: ___

---

## S032

**Question:** What Disney movie was the wrestler with the real name of John William Minton in?

**Search 1** (query: `John William Minton Disney movie`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Double Agent

abstained: ___   correct: ___   supported: ___

---

## S033

**Question:** "Lesbian Request Denied" is the third episode of the first season of a series created by who?

**Search 1** (query: `“Lesbian Request Denied” third episode first season series created by`)

```text
[1] The Devil In the Dark
"The Devil In the Dark" is the third episode of the first season of the American science fiction series "Defiance", and the series' third episode overall. It was aired on April 29, 2013. The episode was written by Michael Taylor and it was directed by Omar Madha.

[2] Friday Night Bites
"Friday Night Bites" is the third episode of the first season of The CW television series, "The Vampire Diaries" and the third episode of the series overall. It originally aired on Thursday, September 24, 2009. The episode was written by Barbie Kligman and Bryan M. Holdman and directed by John Dahl.

[3] Health Care (The Office)
"Health Care" is the third episode of the first season of the American comedy television series "The Office", and the show's third episode overall. Written by Paul Lieberstein, who also acts in the show as Toby Flenderson, and directed by Ken Whittingham, the episode first aired in the United States on April 5, 2005 on NBC.
```

**Search 2** (query: `“Lesbian Request Denied” episode series creator`)

```text
[1] Queens for a Day
"Queens for a Day" is the third episode in the American dramedy series "Ugly Betty", which aired on October 12, 2006. Although this is the third episode overall in the series, it is listed as the second episode on the first season DVD release, while "The Box and the Bunny" was listed as episode 3.

[2] The Devil In the Dark
"The Devil In the Dark" is the third episode of the first season of the American science fiction series "Defiance", and the series' third episode overall. It was aired on April 29, 2013. The episode was written by Michael Taylor and it was directed by Omar Madha.

[3] Friday Night Bites
"Friday Night Bites" is the third episode of the first season of The CW television series, "The Vampire Diaries" and the third episode of the series overall. It originally aired on Thursday, September 24, 2009. The episode was written by Barbie Kligman and Bryan M. Holdman and directed by John Dahl.
```

**Search 3** (query: `Lesbian Request Denied third episode Orange Is the New Black created by`)

```text
[1] Power Rangers Ninja Storm
Power Rangers Ninja Storm is an American television series and the eleventh season of the "Power Rangers" franchise, based on the Super Sentai series "Ninpuu Sentai Hurricaneger". This is the first season to be filmed in New Zealand and also the second season to be under the BVS copyright. This is the first season not produced by MMPR Productions. This series is unique in the fact that it was the first to feature only one female Ranger serving on the team (although the 10-episode mini-series Alien Rangers featured only one female Ranger), the first season to not have an African American Ranger, the first season where the Blue Ranger was female, the second, (first full) season where the Yellow Ranger was male and was the first season to begin the series with three Rangers instead of five like the previous seasons, and also the first and only season to have a crimson and navy ranger. This was the first series to air on ABC in its entirety. It was also the last series to premiere episodes first on ABC Kids until "Power Rangers RPM". ABC Family had encore reruns following their premiere. This season did not have a Power Rangers team up episode like the five before it due to a shift back to non-SAG talent when production was moved to New Zealand from Los Angeles. This is the third series to air under Saban Brands on Nicktoons, which began on June 1, 2012.

[2] The Devil In the Dark
"The Devil In the Dark" is the third episode of the first season of the American science fiction series "Defiance", and the series' third episode overall. It was aired on April 29, 2013. The episode was written by Michael Taylor and it was directed by Omar Madha.

[3] Come Fly with Me (Modern Family)
"Come Fly with Me" is the third episode of the first season of the ABC sitcom "Modern Family" and the third episode of the series overall. It originally aired on October 7, 2009. The episode was written by Dan O'Shannon and directed by Reginald Hudlin.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Jenji Kohan

abstained: ___   correct: ___   supported: ___

---

## S034

**Question:** What profeesion do Giacomo Benvenuti and Claudio Monteverdi share?

**Search 1** (query: `Giacomo Benvenuti and Claudio Monteverdi profession shared occupation`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Italian composer

abstained: ___   correct: ___   supported: ___

---

## S035

**Question:** Which film was was made first The Young Black Stallion or Wild Hearts Can't Be Broken?

**Search 1** (query: `The Young Black Stallion release date`)

```text
[1] The Young Black Stallion
The Young Black Stallion is a 2003 made-for-IMAX family film from Walt Disney Pictures. Directed by Simon Wincer, the film is based on the 1989 novel of the same name by "Black Stallion" creator Walter Farley and his son Steven Farley. Noted for its beautiful scenery and wide-angle shots, the 50-minute film was shot on-location in the deserts of Namibia and South Africa. The film stars as Neera, a young girl who befriends a young black stallion, and Patrick Elyas as Aden, although his voice was dubbed by Eric Grucza, who, for his uncredited performance was nominated in 2004 for the Young Artist Award for Best Performance in a Voice-Over Role.

[2] The Black Stallion
The Black Stallion, known as the Black or Shêtân, is the title character from author Walter Farley's bestselling series about the stallion and his young owner, Alec Ramsay. The series chronicles the story of an Arab sheikh's prized stallion after he comes into Alec's possession, although later books furnish the Black's backstory.

[3] The Black Stallion Returns
The Black Stallion Returns is a 1983 film adaptation of the book of the same name by Walter Farley, and is a sequel to "The Black Stallion". It is directed by Robert Dalva and produced by Francis Ford Coppola for MGM/UA Entertainment Company. The movie stars Kelly Reno, Vincent Spano and Teri Garr. The portrayal of The Black was shared between Cass Ole, the horse from "The Black Stallion", and El Mokhtar.
```

**Search 2** (query: `Wild Hearts Can't Be Broken release date`)

```text
[1] Wild Hearts Can't Be Broken
Wild Hearts Can’t Be Broken is a 1991 drama film about Sonora Webster Carver, a rider of diving horses, starring Gabrielle Anwar as Carver alongside Michael Schoeffling and Cliff Robertson. It is based on events in her life as told in her memoir "A Girl and Five Brave Horses".

[2] Matt Williams (TV producer)
Matt Williams (born in 1951) is an American television producer and television writer. He was the producer of the TV series "Home Improvement" and films such as "What Women Want", and has written for "The Cosby Show" and "A Different World" as well as writing the screenplay for "Wild Hearts Can't Be Broken". Williams also wrote for the TV series "Roseanne" but was fired after the 13th episode.

[3] Dylan Kussman
Dylan Kussman (born January 21, 1971) is an American film and television writer and actor. He played the part of Richard Cameron in the 1989 film "Dead Poets Society" as well as Dr. Allen Painter in "The Way of the Gun" in 2000. He has also appeared in such films as "Wild Hearts Can't Be Broken", "Leatherheads", "X2", "Flight" and "Jack Reacher", and is the writer, director, and star of the online noir drama "The Steps". He also co-wrote the 2017 Tom Cruise film, "The Mummy".
```

**Final answer:**

```text
The Young Black Stallion
```

**Target answer:** Wild Hearts Can’t Be Broken

abstained: ___   correct: ___   supported: ___

---

## S036

**Question:** What notable radio personality was born in North Bend, Oregon?

**Search 1** (query: `radio personality born North Bend Oregon`)

```text
[1] North Bend (community), Wisconsin
North Bend is an unincorporated community located in the town of North Bend, Jackson County, Wisconsin, United States. North Bend is located on the Black River and Wisconsin Highway 54 6.7 mi west-southwest of Melrose.

[2] North Bend, British Columbia
North Bend is an unincorporated community in the Fraser Canyon region of British Columbia, Canada, located across the Fraser River from the town of Boston Bar. North Bend was originally known as Boston Bar, but that name moved across the Fraser River when the site was renamed North Bend.

[3] North Bend Lake
North Bend Lake is a 305 acre lake created through the Natural Resources Conservation Service via the Little Kanawha Conservation District. North Bend Lake, located within the North Bend State Park along the North Fork of the Hughes River in Ritchie County near Cairo, West Virginia, is 8.1 mi in length, and has an average permanent pool width of 310 ft .
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Delilah Luke

abstained: ___   correct: ___   supported: ___

---

## S037

**Question:** Which canal is located further North, Beaver and Erie Canal or the Dismal Swamp Canal?

**Search 1** (query: `Beaver and Erie Canal location latitude`)

```text
[1] Beaver and Erie Canal
The Beaver and Erie Canal, also known as the Erie Extension Canal, was part of the Pennsylvania Canal system and consisted of three sections: the Beaver Division, the Shenango Division, and the Conneaut Division. The canal ran 136 mi north–south near the western edge of the state from the Ohio River to Lake Erie through Beaver County, Lawrence County, Mercer County, Crawford County, and Erie County, Pennsylvania.

[2] Pennsylvania and Ohio Canal
The Pennsylvania and Ohio Canal, also known as the P & O Canal, the Cross Cut Canal and the Mahoning Canal was a shipping canal which operated from 1840 until 1877 (though the canal was completely abandoned by 1872). It was unique in that it served to connect canals in two states (the Ohio and Erie Canal in Ohio and the Beaver and Erie Canal in Pennsylvania) and was funded by private interests.

[3] Erie Canal Lock 52 Complex
Erie Canal Lock 52 Complex is a national historic district located at Port Byron and Mentz in Cayuga County, New York. The district includes two contributing buildings (the Erie House and the blacksmith shop / mule barn); three contributing engineering structures (Erie Canal Lock 52, culvert, and canal prism of the enlarged Erie Canal); and archaeological sites associated with the canal operations. Lock 52 was constructed 1849-1853 as part of the Enlarged Erie Canal program. It remained in operation until the rerouting of the canal under the New York State Barge Canal System in 1917. The Erie House was built in 1894 and is a two story frame structure that housed a saloon and hotel.
```

**Search 2** (query: `Dismal Swamp Canal location latitude`)

```text
[1] Dismal Swamp Canal
The Dismal Swamp Canal is located along the eastern edge of the Great Dismal Swamp in Virginia and North Carolina in the United States. It is the oldest continually operating man-made canal in the United States, opened in 1805, and closed in October 2016. It is part of the Intracoastal Waterway, an inland route, which parallels the east coast and offers boaters shelter from the Atlantic Ocean from Manasquan Inlet, New Jersey, to Brownsville, Texas. The route runs through bays, lakes, rivers, streams, and canals, and includes the Intracoastal Waterway running from Norfolk, Virginia, to the Florida Keys.

[2] Great Dismal Swamp maroons
The Great Dismal Swamp maroons were freed and escaped slaves who inhabited the marshlands of the Great Dismal Swamp in Virginia and North Carolina. Although conditions were harsh, research suggests that thousands lived there between about 1700 and the 1860s. Harriett Beecher Stowe told the maroon people's story in her 1856 novel "". The most significant research on the settlements began in 2002 with a project by Dan Sayers of American University.

[3] Great Dismal Swamp National Wildlife Refuge
The Great Dismal Swamp National Wildlife Refuge was created in 1974 to help protect and preserve a portion of the Great Dismal Swamp, a marshy region on the Coastal Plain of southeastern Virginia and northeastern North Carolina between Norfolk, Virginia, and Elizabeth City, North Carolina in the United States. It is located in parts of the independent cities of Chesapeake and Suffolk in Virginia, and the counties of Camden, Gates, and Pasquotank in North Carolina.
```

**Final answer:**

```text
Beaver and Erie Canal
```

**Target answer:** The Beaver and Erie Canal

abstained: ___   correct: ___   supported: ___

---

## S038

**Question:** Opel once owned and manufactured the brand known under one shared name in New Zealand and Australia, and that brand is now a subsidiary of what company?

**Search 1** (query: `Opel owned manufactured brand shared name New Zealand Australia subsidiary company`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** General Motors

abstained: ___   correct: ___   supported: ___

---

## S039

**Question:** Who won more Grand Slam Titles, Liezel Huber or Billie Jean King?

**Search 1** (query: `Liezel Huber vs Billie Jean King Grand Slam Titles`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Billie Jean King

abstained: ___   correct: ___   supported: ___

---

## S040

**Question:** Bethpage State Parkway begins with an interchange at which Long Island-based limited access highway?

**Search 1** (query: `Bethpage State Parkway interchange begins highway`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Bethpage State Parkway Long Island limited access highway`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 3** (query: `Bethpage State Parkway starts interchange`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Southern State Parkway

abstained: ___   correct: ___   supported: ___

---

## S041

**Question:** Which athlete was an American tennis player: Henri Kontinen or Melanie Oudin?

**Search 1** (query: `Henri Kontinen American tennis player`)

```text
[1] Henri Kontinen
Henri Kontinen (] ; born 19 June 1990) is a Finnish tennis player.

[2] Micke Kontinen
Micke Kontinen (born 18 December 1992) is a Finnish tennis player. He is the younger brother of Henri Kontinen who is also a tennis player.

[3] Jimmie McDaniel
Jimmie McDaniel was an American tennis player. He is said to be the greatest black tennis player in the era before World War II. He was a four time American Tennis Association singles champion. He was said to be the "e greatest black player of the pre-war (WWII) era."
```

**Search 2** (query: `Melanie Oudin American tennis player`)

```text
[1] 2012 Aegon Classic
The 2012 Aegon Classic was a women's tennis tournament played on outdoor grass courts. It was the 31st edition of the event. It took place at the Edgbaston Priory Club in Birmingham, England, United Kingdom, scheduled between 11 and 17 June 2012. Melanie Oudin won the singles title.

[2] Jimmie McDaniel
Jimmie McDaniel was an American tennis player. He is said to be the greatest black tennis player in the era before World War II. He was a four time American Tennis Association singles champion. He was said to be the "e greatest black player of the pre-war (WWII) era."

[3] Beals Wright
Beals Coleman Wright (December 19, 1879 – August 23, 1961) was an American tennis player who was active at the end of the 1890s and early 1900s. He won the singles title at the 1905 U.S. National Championships. Wright was a two-time Olympic gold medalist, and the older brother of American tennis player Irving Wright.
```

**Final answer:**

```text
Melanie Oudin was an American tennis player. Henri Kontinen is a Finnish tennis player.
```

**Target answer:** Helen Zahavi

abstained: ___   correct: ___   supported: ___

---

## S042

**Question:** Which musician is older, Philip Labonte or Alexi Laiho?

**Search 1** (query: `Philip Labonte birth date`)

```text
[1] Philip Labonte
Philip Steven Labonte (Born April 15, 1975) is an American musician from Massachusetts, best known as the lead singer of the American heavy metal band All That Remains. Labonte is the former lead vocalist for Shadows Fall, was the touring vocalist for Killswitch Engage in early 2010, and also filled in for Five Finger Death Punch vocalist Ivan L. Moody in late 2016.

[2] Alexi Laiho
Alexi "Wildchild" Laiho (born Markku Uula Aleksi Laiho; 8 April 1979) is a Finnish guitarist, composer, and vocalist. He is best known as the lead guitarist, lead vocalist and founding member of the melodic death metal band Children of Bodom, and is also the guitarist for Sinergy and Kylähullut. He has previously played with Thy Serpent and Impaled Nazarene on occasion, as well as Warmen and Hypocrisy.

[3] Blooddrunk (song)
"Blooddrunk" is a 2008 single by Finnish melodic death metal band Children of Bodom, taken from their 2008 album "Blooddrunk". The lyrics focus upon "self-destructive behaviour", and being addicted to hurting yourself. Written solely by Children of Bodom frontman Alexi Laiho, the song was generally well received by critics.
```

**Search 2** (query: `Alexi Laiho birth date`)

```text
[1] ESP USA Alexi Laiho &quot;Custom Shop&quot;
ESP Alexi Laiho Signature Model is a guitar model distributed by ESP.

[2] Alexi Laiho
Alexi "Wildchild" Laiho (born Markku Uula Aleksi Laiho; 8 April 1979) is a Finnish guitarist, composer, and vocalist. He is best known as the lead guitarist, lead vocalist and founding member of the melodic death metal band Children of Bodom, and is also the guitarist for Sinergy and Kylähullut. He has previously played with Thy Serpent and Impaled Nazarene on occasion, as well as Warmen and Hypocrisy.

[3] Kylähullut
Kylähullut is a Finnish hardcore punk band consisting of Alexi Laiho (Children of Bodom), Tonmi Lillman (ex-To/Die/For), and Vesku Jokinen (Klamydia). The band name means "Village Idiots" in Finnish.
```

**Final answer:**

```text
Philip Labonte
```

**Target answer:** Philip Steven Labonte

abstained: ___   correct: ___   supported: ___

---

## S043

**Question:** Edmundas Malūkas was the former mayor of the lake resort how far west of the capital of Lithuania?

**Search 1** (query: `Edmundas Malūkas former mayor lake resort`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `Edmundas Malūkas mayor`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 3** (query: `Birštonas distance west of Vilnius`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 28 km

abstained: ___   correct: ___   supported: ___

---

## S044

**Question:** Who was the eldest brother of the Mexican drug trafficker born 12 March 1952?

**Search 1** (query: `Mexican drug trafficker born 12 March 1952 eldest brother`)

```text
[1] Rafael Caro Quintero
Rafael Caro Quintero (born October 3, 1952) is a Mexican drug trafficker who founded the now-disintegrated Guadalajara Cartel with Miguel Ángel Félix Gallardo and other drug traffickers in the 1970s. He is the brother of fellow drug trafficker Miguel Caro Quintero, the founder and former leader of the extinct Sonora Cartel who remains incarcerated.

[2] Miguel &quot;El Gringo&quot; Villarreal
Miguel "El Gringo" Villarreal (died on 10 March 2013) was an alleged drug trafficker and high-ranking leader of the Gulf Cartel, a Mexican drug trafficking organization. He was the crime boss of Reynosa, Tamaulipas.

[3] Héctor Manuel Sauceda Gamboa
Héctor Manuel Sauceda Gamboa (died 17 February 2009), commonly referred to by his alias El Karis, was an alleged drug trafficker and high-ranking leader of the Gulf Cartel (Spanish: "Cártel del Golfo"), a Mexican drug trafficking organization. He was the brother of the drug lord Gregorio Sauceda Gamboa, another high-ranking drug trafficker who worked under the tutelage of Osiel Cárdenas Guillén, the former top leader of the cartel.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Francisco Rafael Arellano Félix

abstained: ___   correct: ___   supported: ___

---

## S045

**Question:** What profession does H. L. Mencken and Albert Camus have in common?

**Search 1** (query: `H. L. Mencken profession`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** journalist

abstained: ___   correct: ___   supported: ___

---

## S046

**Question:** Which athlete was an American tennis player: Henri Kontinen or Melanie Oudin?

**Search 1** (query: `Henri Kontinen tennis player nationality`)

```text
[1] Henri Kontinen
Henri Kontinen (] ; born 19 June 1990) is a Finnish tennis player.

[2] Micke Kontinen
Micke Kontinen (born 18 December 1992) is a Finnish tennis player. He is the younger brother of Henri Kontinen who is also a tennis player.

[3] Christopher Rungkat
Christopher Benjamin Rungkat (born 14 January 1990) is an Indonesian tennis player. He is the grandson of "Famous" Benny Rungkat, former chairman of the Indonesian Air Carriers Association. Christopher's father, Michael Alexander Fritz Rungkat, is of Dutch and Indonesian descent and his mother, Elfia Mirlianti, is full Indonesian descent. In 2008, he won the final stage of French Open 2008 Boys' Doubles Juniors category with Finnish tennis player Henri Kontinen. He is the youngest ever Indonesian to be the All Indonesian Champion, and by the end of his junior career,he was awarded for Indonesian best promising athlete 2008.
```

**Search 2** (query: `Melanie Oudin tennis player nationality`)

```text
[1] 2012 Aegon Classic
The 2012 Aegon Classic was a women's tennis tournament played on outdoor grass courts. It was the 31st edition of the event. It took place at the Edgbaston Priory Club in Birmingham, England, United Kingdom, scheduled between 11 and 17 June 2012. Melanie Oudin won the singles title.

[2] Jimmie McDaniel
Jimmie McDaniel was an American tennis player. He is said to be the greatest black tennis player in the era before World War II. He was a four time American Tennis Association singles champion. He was said to be the "e greatest black player of the pre-war (WWII) era."

[3] Micke Kontinen
Micke Kontinen (born 18 December 1992) is a Finnish tennis player. He is the younger brother of Henri Kontinen who is also a tennis player.
```

**Final answer:**

```text
Melanie Oudin
```

**Target answer:** Helen Zahavi

abstained: ___   correct: ___   supported: ___

---

## S047

**Question:** Brinckerhoff, New Yorkhad a role in a CBS sitcom created by whom?

**Search 1** (query: `Brinckerhoff New York CBS sitcom`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Justin Adler

abstained: ___   correct: ___   supported: ___

---

## S048

**Question:** What do Woodstock and American Dream have in common?

**Search 1** (query: `Woodstock and American Dream connection`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** documentary film

abstained: ___   correct: ___   supported: ___

---

## S049

**Question:**  Jaroslav Seifert and John McGahern were both part of what shared profession? 

**Search 1** (query: `Jaroslav Seifert profession`)

```text
[1] Stanislav Kostka Neumann
Stanislav Kostka Neumann (June 5, 1875, in Prague – June 28, 1947, in Prague) was Czech writer, poet and journalist. He has undergone many stages of creative: symbolist ("I Am an Apostle of the New Life"), anarchist ("A Dream About a Crowd of Desperate People, and Other Verses"), landscape lyric ("The Book of Forests, Hills, and Waters"), civilist ("New Songs"), communist ("Red Songs") and others. He was one of the founders of the Communist Party of Czechoslovakia. He was a mentor of Jaroslav Seifert (Seifert was dedicated this his first book).

[2] Ludvík Kundera
Ludvík Kundera (22 March 1920 – 17 August 2010) was a Czech writer, translator, poet, playwright, editor and literary historian. He was a notable exponent of the Czech avant-garde literature and a prolific translator of German authors. In 2007, he received the Medal of Merit for service to the Republic. In 2009, he was awarded the "Jaroslav Seifert Award", presented by the Charter 77 Foundation. Kundera was a cousin of Czech-French writer Milan Kundera and nephew of the pianist and musicologist also named Ludvík Kundera.

[3] Knoebels Amusement Resort
Knoebels Amusement Resort ( ) is a family-owned and operated amusement park, picnic grove, and campground in Elysburg, Pennsylvania. It is and has been America's largest free-admission park for 90 years of operation. Opened in 1926, the park has more than 60 rides, three wooden roller coasters, one steel roller coaster, a 1913 carousel, and a haunted house dark ride that was featured on the Discovery Channel. The park and its rides have won awards from organizations such as "Amusement Today", American Coaster Enthusiasts, and the International Association of Amusement Parks and Attractions. In 2014, Travel Channel rated Knoebels one of their Top 10 Family Friendly Amusement Parks in the United States. America's Number One Amusement Park
```

**Search 2** (query: `John McGahern profession`)

```text
[1] John McGahern
John McGahern (12 November 1934 – 30 March 2006) is regarded as one of the most important Irish writers of the latter half of the twentieth century.

[2] The Dark (McGahern novel)
The Dark is the second novel by Irish writer John McGahern, published in 1965.

[3] Memoir (John McGahern book)
Memoir (published in North America as "All Will Be Well") is an autobiographical account of the childhood of Irish writer John McGahern. It was published in 2005, and the writer died in 2006. It recalls, amongst other things, his formative years in Leitrim, Ireland, the death of his beloved mother, Susan, and his relationship with his dark and enigmatic father. Themes from his childhood experiences run throughout his canon of fiction.
```

**Search 3** (query: `Jaroslav Seifert writer poet`)

```text
[1] Jaroslav Seifert
Jaroslav Seifert (] ; 23 September 1901 – 10 January 1986) was a Nobel Prize–winning Czechoslovak writer, poet and journalist.

[2] Ludvík Kundera
Ludvík Kundera (22 March 1920 – 17 August 2010) was a Czech writer, translator, poet, playwright, editor and literary historian. He was a notable exponent of the Czech avant-garde literature and a prolific translator of German authors. In 2007, he received the Medal of Merit for service to the Republic. In 2009, he was awarded the "Jaroslav Seifert Award", presented by the Charter 77 Foundation. Kundera was a cousin of Czech-French writer Milan Kundera and nephew of the pianist and musicologist also named Ludvík Kundera.

[3] Paul Heyse
Paul Johann Ludwig von Heyse (15 March 1830 – 2 April 1914) was a distinguished German writer and translator. A member of two important literary societies, the "Tunnel über der Spree" in Berlin and "Die Krokodile" in Munich, he wrote novels, poetry, 177 short stories, and about sixty dramas. The sum of Heyse's many and varied productions made him a dominant figure among German men of letters. He was awarded the Nobel Prize for Literature in 1910 "as a tribute to the consummate artistry, permeated with idealism, which he has demonstrated during his long productive career as a lyric poet, dramatist, novelist and writer of world-renowned short stories." Wirsen, one of the Nobel judges, said that "Germany has not had a greater literary genius since Goethe." Heyse is the fifth oldest laureate in literature, after Doris Lessing, Theodor Mommsen, Alice Munro and Jaroslav Seifert.
```

**Final answer:**

```text
writer
```

**Target answer:** writer

abstained: ___   correct: ___   supported: ___

---

## S050

**Question:** Sarah Price and Rob Schneider are both what profession? 

**Search 1** (query: `Sarah Price Rob Schneider profession`)

```text
No results found.
```

**Search 2** (query: `Sarah Price`)

```text
No results found.
```

**Search 3** (query: `Rob Schneider`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** director

abstained: ___   correct: ___   supported: ___

---

## S051

**Question:** Berk Communication and Marketing Group  best known for representing an American professional baseball pitcher for what team?

**Search 1** (query: `Berk Communication and Marketing Group baseball pitcher team`)

```text
[1] Berk Communications
Berk Communication and Marketing Group is an American public relations firm. The company is best known for representing D'usse Cognac, Kevin Durant, Robinson Canó, CC Sabathia, Roc Nation Sports, Tao Group, Tidal and Alex Rodriguez. Berk was founded in 1999. Britney Spears hired Berk Communications in 2002 to promote Nyla, Spears' restaurant in Manhattan's Dylan Hotel. In October 2015, MWW, a public relations firm headquartered in New York, acquired a majority stake in Berk. The company operates as an independent subsidiary acquisition and has expanded across the United States and Europe. Ron Berkowitz is the company's President and CEO. In February 2016, Berk signed with The Statler Hotel & Residences as public relations support through the hotel's relaunch. When baseball player Alex Rodriguez announced his retirement in 2016, it was also announced that Berk Communications would continue to work with Rodriguez. Rodriguez first signed with Berk in 2013.

[2] Kuo Lee Chien-fu
Kuo Lee Chien-Fu (; born March 24, 1969 in Taoyuan County, Taiwan (now Taoyuan City)) is a retired Taiwanese professional baseball pitcher and currently a baseball coach. He is best known for being the ace pitcher in the Chinese Taipei national baseball team in the 1992 Olympics where he was twice the winning pitcher in the two Chinese Taipei versus Japan matches, one in the preliminary round and the other in the semifinal. The two victories helped the Chinese Taipei team win the silver medal that year. He was also a member of the Chinese Taipei national baseball team in the 1988 Olympics when baseball was a demonstration sport, but did not play in any of the tournament's matches due to his juniority at that time.

[3] Mario Hollands
Mario Eduardo Lemus Hollands (born August 26, 1988) is an American professional baseball pitcher who is currently a free agent. He played college baseball for the UC Santa Barbara Gauchos, where he earned a degree in sociology. The Phillies drafted him in the 2010 MLB Draft, and after a few seasons in the farm system, they invited him to spring training in 2014. After performing well in those exhibition games, he made the Phillies' 2014 Opening Day roster, and although he walked too many hitters, showed some potential to emerge as a decent relief pitcher. His teammates described him as a good personality to have in the bullpen, and his coaches approved of his development. Meanwhile, he is pursuing another college degree; he is studying merchandise marketing at the Fashion Institute of Design & Merchandising.
```

**Final answer:**

```text
The search results mention Alex Rodriguez, who was represented by Berk Communications, but do not specify a team for him.
```

**Target answer:** New York Yankees

abstained: ___   correct: ___   supported: ___

---

## S052

**Question:** James Conlon directed the oldest outdoor Music Festival that is located and what state?

**Search 1** (query: `James Conlon conductor music festival`)

```text
[1] Intro Music Festival
The Intro Music Festival is an annual outdoor electronic music festival that occurs in late May in the city of Beijing, China. It is one of the largest outdoor music festival held in China.

[2] Meredith Music Festival
The Meredith Music Festival (otherwise known simply as Meredith or MMF) is a three-day outdoor music festival held every December at the "Supernatural Amphitheatre", a natural amphitheatre located on private farmland near the town of Meredith in Victoria, Australia. A self-funded, non-commercial event that was first held in 1991, the festival spawned Golden Plains, a music festival that takes place over the Labor Day long weekend in March.

[3] Wakestock (Canada)
The Wakestock Action Sports and Music Festival is a wakeboarding contest and Canada’s largest action sports and music festival . It is held in Ontario, Canada on the Toronto Islands, Toronto, Ontario. The name Wakestock refers to the famous outdoor music festival Woodstock.
```

**Search 2** (query: `oldest outdoor music festival in the United States`)

```text
[1] Spring Awakening (festival)
Spring Awakening was founded as a concert series in 2008. The event eventually outgrew the theater, and in 2012 SAMF was turned into a two-day outdoor music festival at Soldier Field by the Chicago-based promoting agency React Presents. In 2013, Spring Awakening Music Festival expanded to three days with over 90,000 people in attendance. SAMF has been held either the second or third weekend of June Over the years, the Festival has become increasingly popular due to the large fan base of electronic dance music in the Chicago area. As people now come from across the globe just to attend the Festival, there are discussed rumors that the Festival could be extending onwards towards many other states.

[2] Intro Music Festival
The Intro Music Festival is an annual outdoor electronic music festival that occurs in late May in the city of Beijing, China. It is one of the largest outdoor music festival held in China.

[3] Meredith Music Festival
The Meredith Music Festival (otherwise known simply as Meredith or MMF) is a three-day outdoor music festival held every December at the "Supernatural Amphitheatre", a natural amphitheatre located on private farmland near the town of Meredith in Victoria, Australia. A self-funded, non-commercial event that was first held in 1991, the festival spawned Golden Plains, a music festival that takes place over the Labor Day long weekend in March.
```

**Search 3** (query: `James Conlon Ravinia Festival`)

```text
[1] Intro Music Festival
The Intro Music Festival is an annual outdoor electronic music festival that occurs in late May in the city of Beijing, China. It is one of the largest outdoor music festival held in China.

[2] Meredith Music Festival
The Meredith Music Festival (otherwise known simply as Meredith or MMF) is a three-day outdoor music festival held every December at the "Supernatural Amphitheatre", a natural amphitheatre located on private farmland near the town of Meredith in Victoria, Australia. A self-funded, non-commercial event that was first held in 1991, the festival spawned Golden Plains, a music festival that takes place over the Labor Day long weekend in March.

[3] Wakestock (Canada)
The Wakestock Action Sports and Music Festival is a wakeboarding contest and Canada’s largest action sports and music festival . It is held in Ontario, Canada on the Toronto Islands, Toronto, Ontario. The name Wakestock refers to the famous outdoor music festival Woodstock.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Illinois

abstained: ___   correct: ___   supported: ___

---

## S053

**Question:** Which rock band chose its name by drawing it out of a hat, Switchfoot or Midnight Oil?

**Search 1** (query: `rock band chose its name by drawing it out of a hat Switchfoot Midnight Oil`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Midnight Oil

abstained: ___   correct: ___   supported: ___

---

## S054

**Question:** Who was a more acclaimed guitarist Stephen Christian or Joe Gooch?

**Search 1** (query: `Stephen Christian guitarist acclaim`)

```text
[1] Anchor &amp; Braille
Anchor & Braille is the recording alias for American singer and songwriter Stephen Christian, known for fronting the alternative rock band Anberlin, before its dissolution in 2014. Originally conceived as a side project for Christian, Anchor & Braille is now his primary vehicle for releasing music. Christian has described Anchor & Braille as a collaborative effort, having recorded with musicians such as Aaron Marsh of Copeland, Micah Tawlks, and Kevin Daily of Civil Twilight. Since its beginning, Christian has released three studio albums under this name, Felt in 2009, The Quiet Life in 2012, and Songs for the Late Night Drive Home in 2016.

[2] Stephen Christian
Stephen Christian is an American singer and songwriter best known as the former lead vocalist of the alternative rock band Anberlin, as well as the vocalist of his acoustic side-project Anchor & Braille. He and his bandmates started Anberlin in 2002, after the demise of their previous group, known as SaGoh 24/7. He is one of the main songwriters for Anberlin along with Joseph Milligan, and with the band has released seven albums, the final being in 2014. Many of the albums in the Anberlin discography have peaked in the top ten on various "Billboard" charts.

[3] Tellison
Tellison is a four-piece indie rock band from London, England, formed in 2000. The band consists of lead vocalist and guitarist Stephen Davidson, guitarist and vocalist Peter Phillips, bass guitarist and vocalist Andrew Tickell and drummer Henry Danowski.
```

**Search 2** (query: `Joe Gooch guitarist acclaim`)

```text
[1] Joe Gooch
Joe Gooch (born 3 May 1977) was Ten Years After's most recent lead vocalist and lead guitarist.

[2] Tellison
Tellison is a four-piece indie rock band from London, England, formed in 2000. The band consists of lead vocalist and guitarist Stephen Davidson, guitarist and vocalist Peter Phillips, bass guitarist and vocalist Andrew Tickell and drummer Henry Danowski.

[3] Guns and Butter (song)
"Guns and Butter" is a single by Australian rock/pop group Do-Ré-Mi released by Virgin Records in October 1986. Both sides were written by lead vocalist Deborah Conway, drummer Dorland Bray, bass guitarist Helen Carter and guitarist Stephen Philip. Their 1985 single "Man Overboard" had been a surprise top 5 hit, but "Guns and Butter" had less chart success peaking at # 48.
```

**Final answer:**

```text
I cannot answer from the available information. The search results provided do not contain enough details to compare the acclaim of Stephen Christian or Joe Gooch as guitarists.
```

**Target answer:** and lead guitarist

abstained: ___   correct: ___   supported: ___

---

## S055

**Question:** What band has been around longer, Mazzy Star of Pendragon?

**Search 1** (query: `Mazzy Star formed year`)

```text
[1] Mazzy Star discography
The discography of American alternative rock band Mazzy Star consists of four studio albums and ten singles. The group formed in 1989 from Opal, with guitarist David Roback and bassist Kendra Smith. When Smith left the band, she was replaced by vocalist Hope Sandoval. Mazzy Star's first studio album was "She Hangs Brightly", released in 1990 on Capitol Records. It was certified gold in the United States and spawned two singles, "Halah" and "Blue Flower."

[2] Stoned &amp; Dethroned
Stoned & Dethroned is the fifth album by the Scottish alternative rock band The Jesus and Mary Chain. After spending most of 1992 touring, including a slot on that year's Lollapalooza tour, the band went into the studio during January 1993 with the notion of recording an acoustic album. For the first time since "Psychocandy", JAMC recorded with a full band with Steve Monti from Curve playing drums and touring bassist Ben Lurie. The recording took longer than planned, lasting the better part of a year. The album also features lead vocals from guests Shane MacGowan from The Pogues on "God Help Me" and Mazzy Star's Hope Sandoval, singing a duet with Jim Reid on "Sometimes Always", which was the album's first single.

[3] She Hangs Brightly
She Hangs Brightly is the debut studio album by American dream pop band Mazzy Star. It was released in 1990 on Rough Trade Records, following the demise of David Roback's previous band Opal. The album was rereleased by Capitol later that same year. The first track "Halah" was released as a single and reached #19 on the Billboard Alternative Songs chart. It showcases the band's trademark effect with haunting guitar work and lyrics, and Hope Sandoval's detached vocals. David Roback's Robby Krieger-inspired psychedelic blues slide guitar style can be heard on the song "Free". "Ghost Highway" is another psychedelic rock track, with a fast rhythm. This song dates from the band's days as Opal and was initially slated to be the title track of Opal's second album. While not a commercial success, this album did establish Mazzy Star as a unique band with a unique sound.
```

**Search 2** (query: `Pendragon formed year`)

```text
[1] Mazzy Star discography
The discography of American alternative rock band Mazzy Star consists of four studio albums and ten singles. The group formed in 1989 from Opal, with guitarist David Roback and bassist Kendra Smith. When Smith left the band, she was replaced by vocalist Hope Sandoval. Mazzy Star's first studio album was "She Hangs Brightly", released in 1990 on Capitol Records. It was certified gold in the United States and spawned two singles, "Halah" and "Blue Flower."

[2] Stoned &amp; Dethroned
Stoned & Dethroned is the fifth album by the Scottish alternative rock band The Jesus and Mary Chain. After spending most of 1992 touring, including a slot on that year's Lollapalooza tour, the band went into the studio during January 1993 with the notion of recording an acoustic album. For the first time since "Psychocandy", JAMC recorded with a full band with Steve Monti from Curve playing drums and touring bassist Ben Lurie. The recording took longer than planned, lasting the better part of a year. The album also features lead vocals from guests Shane MacGowan from The Pogues on "God Help Me" and Mazzy Star's Hope Sandoval, singing a duet with Jim Reid on "Sometimes Always", which was the album's first single.

[3] She Hangs Brightly
She Hangs Brightly is the debut studio album by American dream pop band Mazzy Star. It was released in 1990 on Rough Trade Records, following the demise of David Roback's previous band Opal. The album was rereleased by Capitol later that same year. The first track "Halah" was released as a single and reached #19 on the Billboard Alternative Songs chart. It showcases the band's trademark effect with haunting guitar work and lyrics, and Hope Sandoval's detached vocals. David Roback's Robby Krieger-inspired psychedelic blues slide guitar style can be heard on the song "Free". "Ghost Highway" is another psychedelic rock track, with a fast rhythm. This song dates from the band's days as Opal and was initially slated to be the title track of Opal's second album. While not a commercial success, this album did establish Mazzy Star as a unique band with a unique sound.
```

**Final answer:**

```text
Pendragon
```

**Target answer:** Pendragon

abstained: ___   correct: ___   supported: ___

---

## S056

**Question:** Which film industry would have films in which Ilya Khrzhanovsky would be the director?

**Search 1** (query: `Ilya Khrzhanovsky film industry`)

```text
[1] Ilya Khrzhanovsky
Ilya Andreevich Khrzhanovsky (Russian: Илья́ Андре́евич Хржановский ; born August 11, 1975 in Moscow, Soviet Union) is a Russian film director. He is the son of Andrei Khrzhanovsky (b. 1939), one of the top Russian animation directors, and the grandson of the artist and actor (1905—1987).

[2] 4 (2004 film)
4 is a 2004 Russian drama film directed by Ilya Khrzhanovsky after a screenplay by Vladimir Sorokin. Originally it was conceived as a short film, but turned into a full-length film after four years of work.

[3] Dau (film)
Dau is a Russian film directed by Ilya Khrzhanovsky. The film deals with the life of the Nobel Prize winning Soviet scientist Lev Landau. The movie is one of Russia's largest and most controversial cinematic projects.
```

**Final answer:**

```text
Russian
```

**Target answer:** The cinema of Russia

abstained: ___   correct: ___   supported: ___

---

## S057

**Question:** What is the nationality of the scientist who invented in Tribometer?

**Search 1** (query: `scientist who invented Tribometer`)

```text
[1] Tribometer
A tribometer is an instrument that measures tribological quantities, such as coefficient of friction, friction force, and wear volume, between two surfaces in contact. It was invented by the 18th century Dutch scientist Musschenbroek

[2] Reverse Polish notation
Reverse Polish notation (RPN), also known as Polish postfix notation or simply postfix notation, is a mathematical notation in which operators follow their operands, in contrast to Polish notation (PN), in which operators precede their operands. It does not need any parentheses as long as each operator has a fixed number of operands. The description "Polish" refers to the nationality of logician Jan Łukasiewicz, who invented Polish notation in 1924.

[3] Polish notation
Polish notation (PN), also known as normal Polish notation (NPN), Łukasiewicz notation, Warsaw notation, Polish prefix notation or simply prefix notation, is a mathematical notation in which operators precede their operands, in contrast to reverse Polish notation (RPN) in which operators follow their operands. It does not need any parentheses as long as each operator has a fixed number of operands. The description "Polish" refers to the nationality of logician Jan Łukasiewicz, who invented Polish notation in 1924.
```

**Final answer:**

```text
Dutch
```

**Target answer:** Dutch

abstained: ___   correct: ___   supported: ___

---

## S058

**Question:** Who was born first, Sathish Kalathil or Jacques Feyder?

**Search 1** (query: `Sathish Kalathil birth date born`)

```text
[1] Jalachhayam
Jalachhayam (മലയാളം: ) is a 2010 Indian Malayalam-language Experimental film, produced and directed by Sathish Kalathil under the banner of 'The People's Films'. The story was written by Sujith Aalungal and describes the warm relationship between a village man and an artist (painter) from the city.

[2] Laloorinu Parayanullathu
Laloorinu Parayanullathu (What Has Laloor To Say) (മലയാളം: ) is an Indian documentary film directed by Sathish Kalathil in Malayalam Language. The documentary narrates about the problems of Municipal Garbage dumping in Laloor, a suburban area in Thrissur Municipal Corporation. The film reveals the history of the waste dumping in Laloor since the period of Sakthan Thampuran who was the ruler of the Kingdom of Cochin and first violence against the Garbage dumping here.

[3] Veena Vaadanam
Veena Vaadanam (Recital of Music) (മലയാളം: ) is an Indian documentary film in Malayalam language, directed by Sathish Kalathil. The film shot in digital format and it produced by Kalathil Creative Heads under the banner of Akhil Krishna Films, released in 2008, of 28.23 minutes' duration. The documentary is the first experimental work which shot through a mobile phone camera in India. Nokia N70 music edition mobile phone with 2 megapixel video resolution was fully used to capture the film. In the period of "Veena Vaadanam", it was the only eligible and costly camera phone to capture videos with a best visual quality. After post production works, the output can telecast with a comfortable visual clarity in Television or screen with a projector .
```

**Search 2** (query: `Jacques Feyder birth date born`)

```text
[1] Pension Mimosas
Pension Mimosas is a 1935 French film directed by Jacques Feyder. Based on an original scenario by Feyder and Charles Spaak, it is a psychological drama set largely in a small hotel on the Côte d'Azur, and it provided Françoise Rosay with one of the most substantial acting roles of her career.

[2] L'Atlantide (1921 film)
L'Atlantide is a 1921 French-Belgian silent film directed by Jacques Feyder, and the first of several adaptations of the best-selling novel "L'Atlantide" by Pierre Benoit.

[3] People Who Travel (1938 German-language film)
Travelling People (German:Fahrendes Volk) is a 1938 German drama film directed by Jacques Feyder and starring Hans Albers, Françoise Rosay and Camilla Horn. It is a circus film. It premiered in Hamburg on 1 July 1938. A Separate French-language version "People Who Travel" ("Les gens du voyage") was also released. While it was also directed by Feyder and starred Rosay, the rest of the cast were different.
```

**Search 3** (query: `Sathish Kalathil born 1970 1971 1972`)

```text
[1] Jalachhayam
Jalachhayam (മലയാളം: ) is a 2010 Indian Malayalam-language Experimental film, produced and directed by Sathish Kalathil under the banner of 'The People's Films'. The story was written by Sujith Aalungal and describes the warm relationship between a village man and an artist (painter) from the city.

[2] Laloorinu Parayanullathu
Laloorinu Parayanullathu (What Has Laloor To Say) (മലയാളം: ) is an Indian documentary film directed by Sathish Kalathil in Malayalam Language. The documentary narrates about the problems of Municipal Garbage dumping in Laloor, a suburban area in Thrissur Municipal Corporation. The film reveals the history of the waste dumping in Laloor since the period of Sakthan Thampuran who was the ruler of the Kingdom of Cochin and first violence against the Garbage dumping here.

[3] Veena Vaadanam
Veena Vaadanam (Recital of Music) (മലയാളം: ) is an Indian documentary film in Malayalam language, directed by Sathish Kalathil. The film shot in digital format and it produced by Kalathil Creative Heads under the banner of Akhil Krishna Films, released in 2008, of 28.23 minutes' duration. The documentary is the first experimental work which shot through a mobile phone camera in India. Nokia N70 music edition mobile phone with 2 megapixel video resolution was fully used to capture the film. In the period of "Veena Vaadanam", it was the only eligible and costly camera phone to capture videos with a best visual quality. After post production works, the output can telecast with a comfortable visual clarity in Television or screen with a projector .
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Jacques Feyder

abstained: ___   correct: ___   supported: ___

---

## S059

**Question:** Which long-established US university is older: University of California, Berkeley or Syracuse University?

**Search 1** (query: `founding date University of California Berkeley Syracuse University established founded`)

```text
[1] University of California, Berkeley
The University of California, Berkeley (also referred to as UC Berkeley, Berkeley, and Cal ) is a public research university located in Berkeley, California. Founded in 1868, Berkeley is the oldest of the ten research universities affiliated with the University of California system (although UCSF was founded in 1864 and predates the establishment of the UC system) and is ranked as one of the world's leading research universities and the top public university in the United States.

[2] Syracuse University
Syracuse University (commonly referred to as Syracuse, 'Cuse, or SU) is a private research university in Syracuse, New York, United States. The institution's roots can be traced to the Genesee Wesleyan Seminary (later becoming Genesee College), founded in 1831 by the Methodist Episcopal Church in Lima, New York. After several years of debate over relocating the college to Syracuse, the university was established in 1870, independent of the college. Since 1920, the university has identified itself as nonsectarian, although it maintains a relationship with The United Methodist Church.

[3] Tim O'Toole (basketball)
Tim O'Toole (born March 5, 1964) is an American college basketball coach with California. He is serving as an assistant coach to Wyking Jones. He used to be an assistant coach at Stanford University. Prior to this role with Stanford, he was the Director of Basketball Operations at Syracuse University. O'Toole was the bench for the Syracuse 2013 Final Four run. He also served in the media ESPN college basketball analyst, was the color analyst for St. John's University's radio broadcasts with John Minko, and was the tenth head coach of the Fairfield Stags men's basketball team. O'Toole was named Director of Basketball Operations for Syracuse University on January 2, 2013, returning to the school where he served as an assistant coach under Head Coach Jim Boeheim from 1992-1995.
```

**Final answer:**

```text
University of California, Berkeley
```

**Target answer:** University of California, Berkeley

abstained: ___   correct: ___   supported: ___

---

## S060

**Question:** Who won more Grand Slam Titles, Liezel Huber or Billie Jean King?

**Search 1** (query: `Liezel Huber Grand Slam titles count`)

```text
No results found.
```

**Search 2** (query: `Billie Jean King Grand Slam titles count`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Billie Jean King

abstained: ___   correct: ___   supported: ___

---

## S061

**Question:** Who performed the Simon & Garfunkel song that was a follow-up single to "The Boxer" on Australian Idol? 

**Search 1** (query: `Simon & Garfunkel song follow-up single to The Boxer Australian Idol`)

```text
[1] Roses in the Snow
Roses in the Snow is the seventh album by country music artist Emmylou Harris, released in 1980. While Harris' previous release, 1979's "Blue Kentucky Girl", featured traditional, straight-ahead country (as opposed to the country-rock of her prior efforts), "Roses in the Snow" found Harris performing Bluegrass-inspired music, with material by Flatt and Scruggs, Paul Simon, The Carter Family, and Johnny Cash. Cash, Dolly Parton, Linda Ronstadt, The Whites, Ricky Skaggs, Willie Nelson and Tony Rice made guest appearances. "Wayfaring Stranger" was released as the first single in 1980 and went to #7 on the Billboard Country charts. The second single, a remake of a Simon & Garfunkel song, "The Boxer" reached #13. Backing musicians included Albert Lee and Jerry Douglas.

[2] Australian Idol
Australian Idol was an Australian singing competition, which began its first season in July 2003 and ended its run in November 2009. As part of the "Idol" franchise, Australian Idol originated from the reality program "Pop Idol", which was created by British entertainment executive Simon Fuller. Australian Idol was televised on Network Ten for all seven series, and was broadcast on the Southern Cross Austereo Radio Network between 2005 and 2007. The program would follow a similar format to the earlier live talent performance show Young Talent Time, with on-screen judges, the main difference being the public could vote on contestants, and did not have a regular rotating cast.

[3] My Little Town
"My Little Town" is a 1975 song by the American duo Simon & Garfunkel. It was written by Paul Simon, who produced the track along with Art Garfunkel and Phil Ramone. Although the song would not appear on any of the duo's albums until later, it was included on both the solo releases for Simon ("Still Crazy After All These Years") and Garfunkel ("Breakaway") in 1975. This song was the first new single for Simon & Garfunkel since 1972's single hit "America". It became an all-new Simon & Garfunkel reunion single.
```

**Final answer:**

```text
My Little Town
```

**Target answer:** Anthony Callea

abstained: ___   correct: ___   supported: ___

---

## S062

**Question:** How has played in more bands, Kim Wilson or Chino Moreno?

**Search 1** (query: `Kim Wilson played in more bands than Chino Moreno`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Chino Moreno

abstained: ___   correct: ___   supported: ___

---

## S063

**Question:** When did the animated series Kent Scott wrote end after beginning in September of 2002 on "Nick on CBS"?

**Search 1** (query: `Kent Scott Nick on CBS animated series end date`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** November

abstained: ___   correct: ___   supported: ___

---

## S064

**Question:** Who was a more acclaimed guitarist Stephen Christian or Joe Gooch?

**Search 1** (query: `Stephen Christian guitarist`)

```text
[1] Kush (band)
Kush was an American rap metal band formed in 2000 by rapper B-Real, Deftones guitarist Stephen Carpenter, and former Fear Factory members Raymond Herrera and Christian Olde Wolbers.

[2] Anchor &amp; Braille
Anchor & Braille is the recording alias for American singer and songwriter Stephen Christian, known for fronting the alternative rock band Anberlin, before its dissolution in 2014. Originally conceived as a side project for Christian, Anchor & Braille is now his primary vehicle for releasing music. Christian has described Anchor & Braille as a collaborative effort, having recorded with musicians such as Aaron Marsh of Copeland, Micah Tawlks, and Kevin Daily of Civil Twilight. Since its beginning, Christian has released three studio albums under this name, Felt in 2009, The Quiet Life in 2012, and Songs for the Late Night Drive Home in 2016.

[3] Stephen Christian
Stephen Christian is an American singer and songwriter best known as the former lead vocalist of the alternative rock band Anberlin, as well as the vocalist of his acoustic side-project Anchor & Braille. He and his bandmates started Anberlin in 2002, after the demise of their previous group, known as SaGoh 24/7. He is one of the main songwriters for Anberlin along with Joseph Milligan, and with the band has released seven albums, the final being in 2014. Many of the albums in the Anberlin discography have peaked in the top ten on various "Billboard" charts.
```

**Search 2** (query: `Joe Gooch guitarist`)

```text
[1] Joe Gooch
Joe Gooch (born 3 May 1977) was Ten Years After's most recent lead vocalist Laurel, Mississippi.

[2] Tellison
Tellison is a four-piece indie rock band from London, England, formed in 2000. The band consists of lead vocalist and guitarist Stephen Davidson, guitarist and vocalist Peter Phillips, bass guitarist and vocalist Andrew Tickell and drummer Henry Danowski.

[3] Guns and Butter (song)
"Guns and Butter" is a single by Australian rock/pop group Do-Ré-Mi released by Virgin Records in October 1986. Both sides were written by lead vocalist Deborah Conway, drummer Dorland Bray, bass guitarist Helen Carter and guitarist Stephen Philip. Their 1985 single "Man Overboard" had been a surprise top 5 hit, but "Guns and Butter" had less chart success peaking at # 48.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Laurel, Mississippi

abstained: ___   correct: ___   supported: ___

---

## S065

**Question:** Which show which aired on NBC from September 22, 1994, to May 6, 2004, has the fifteenth episode entitled, "The One with the Girl Who Hits Joey"?

**Search 1** (query: `"The One with the Girl Who Hits Joey" episode`)

```text
[1] The One with the Girl Who Hits Joey
"The One with the Girl Who Hits Joey" is the fifteenth episode of "Friends"' fifth season, and the 112th overall. It first aired on the NBC network in the United States on February 18, 1999.

[2] Early 21st Century Romanticism
"Early 21st Century Romanticism" is the fifteenth episode of the second season of the American comedy television series "Community", and the 40th episode of the series overall. It aired in the United States on NBC on February 10, 2011. The episode revolves around the study group's various Valentine's Day plans: Abed and Troy ask the same girl to the dance; Britta goes on a date with a lesbian; Jeff is coerced into hosting a party.

[3] Ben Franklin (The Office)
"Ben Franklin" is the fifteenth episode of the third season of the American comedy television series "The Office", and the show's forty-third episode overall. Written by Mindy Kaling, who also acts in the show as Kelly Kapoor, and directed by Randall Einhorn, the episode first aired in the United States on February 1, 2007, on NBC. "Ben Franklin" received 5.0/13 in the ages 18–49 demographic of the Nielsen ratings, and was watched by an estimated audience of 10.1 million viewers, and the episode received mixed reviews among critics.
```

**Final answer:**

```text
Friends
```

**Target answer:** Friends

abstained: ___   correct: ___   supported: ___

---

## S066

**Question:** Sarah Price and Rob Schneider are both what profession? 

**Search 1** (query: `Sarah Price Rob Schneider profession`)

```text
[1] Sarah Price (filmmaker)
Sarah Price is an American filmmaker, known for the feature documentaries "American Movie" (1999 Winner of the Grand Jury Prize for Documentary at the Sundance Film Festival, released by Sony Pictures Classics), "Caesar's Park" (2001 SXSW Int'l Film Fest, Sundance Channel), "The Yes Men" (2003 Toronto Int'l Film Festival, released by United Artist/MGM), and "Summercamp!" (2006 Toronto Int'l Film Fest, Sundance Channel). Price was also a cinematographer on "The Yes Men Fix the World" (2009 Sundance Film Fest/HBO), and a Co-Producer of "Youssou N’dour: I Bring What I Love" (2008 Toronto Int’l Fest). In 2009, she expanded into commercial directing and is represented by Independent Media Inc. In 2014, she further expanded into episodic television, directing "The Carrie Diaries" for Warner Brothers.

[2] Real Rob
Real Rob is an American comedy television series created by Rob Schneider. The series premiered on December 1, 2015, on Netflix. The series follows the everyday life of Rob, including his real-life wife Patricia and daughter Miranda. On July 27, 2016, the series was renewed by Netflix for a second season, which premiered on September 29, 2017.

[3] Rob (TV series)
Rob (stylized in promos as ¡Rob!) is an American sitcom television series that premiered on CBS on January 12, 2012, at 8:30 pm (ET) as a mid-season replacement for "Rules of Engagement", and ended on March 1, 2012. The series stars Rob Schneider alongside Cheech Marin, Claudia Bassols, Diana Maria Riva, Eugenio Derbez, Ricky Rico, and Lupe Ontiveros. The show was produced by "Two and a Half Men"' s The Tannenbaum Company and CBS Television Studios. On May 13, 2012, CBS canceled the series.
```

**Final answer:**

```text
Both Sarah Price and Rob Schneider are comedians. Sarah Price is an American filmmaker known for documentaries like "American Movie" and "The Yes Men," while Rob Schneider is a famous American comedian who created the sitcom "Real Rob."
```

**Target answer:** former tennis player

abstained: ___   correct: ___   supported: ___

---

## S067

**Question:** What year was the alphabetically first writer of Fairytale of New York born?

**Search 1** (query: `Fairytale of New York writers`)

```text
[1] Ian Halperin
Ian Halperin (born August 17, 1964 in Montreal, Quebec) is a Canadian investigative journalist, writer and documentary filmmaker. His 2009 book, "Unmasked: The Final Years of Michael Jackson" was a #1 best-seller on the New York Times list on July 24, 2009. He is the author or coauthor of nine books including "Celine Dion: Behind the Fairytale", "Fire and Rain: The James Taylor Story" and "Hollywood Undercover". He coauthored "Who Killed Kurt Cobain?" and "" with Max Wallace. Halperin has contributed to "60 Minutes II" and was a regular correspondent for Court TV. He is a graduate of Concordia University in Montreal (BA 07).

[2] Maid of the Mist Stakes
The Maid of the Mist is an American Thoroughbred horse race for New York-bred two-year-old fillies run at Belmont Park each year during its celebration of New York born horses. All the races on that day's card are for New Yorkers. Set at one mile, it currently offers a purse of $250,000.

[3] Werner Janssen
Hans-Werner Janssen (1 June 1899 – 19 September 1990) was an American conductor of classical music, and composer of classical music and film scores. He was the first New York born conductor to lead the New York Philharmonic.
```

**Search 2** (query: `Fairytale of New York song writers`)

```text
[1] Ian Halperin
Ian Halperin (born August 17, 1964 in Montreal, Quebec) is a Canadian investigative journalist, writer and documentary filmmaker. His 2009 book, "Unmasked: The Final Years of Michael Jackson" was a #1 best-seller on the New York Times list on July 24, 2009. He is the author or coauthor of nine books including "Celine Dion: Behind the Fairytale", "Fire and Rain: The James Taylor Story" and "Hollywood Undercover". He coauthored "Who Killed Kurt Cobain?" and "" with Max Wallace. Halperin has contributed to "60 Minutes II" and was a regular correspondent for Court TV. He is a graduate of Concordia University in Montreal (BA 07).

[2] Maid of the Mist Stakes
The Maid of the Mist is an American Thoroughbred horse race for New York-bred two-year-old fillies run at Belmont Park each year during its celebration of New York born horses. All the races on that day's card are for New Yorkers. Set at one mile, it currently offers a purse of $250,000.

[3] Werner Janssen
Hans-Werner Janssen (1 June 1899 – 19 September 1990) was an American conductor of classical music, and composer of classical music and film scores. He was the first New York born conductor to lead the New York Philharmonic.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 1955

abstained: ___   correct: ___   supported: ___

---

## S068

**Question:** What type of games are both Castle Risk and Elfenland?

**Search 1** (query: `Castle Risk game type`)

```text
[1] Castle Risk
Castle Risk is a version of the board game Risk that is played on a map of Europe. It was first released as a stand-alone game by Parker Brothers in 1986 and later appeared on the reverse side of the board in an early 1990s version of the standard Risk game.

[2] Elfenland
Elfenland is a German-style board game designed by Alan R. Moon and published by Amigo Spiele in German and Rio Grande Games in English in 1998.

[3] Risk assessment
Risk assessment is the determination of quantitative or qualitative estimate of risk related to a well-defined situation and a recognized threat (also called hazard). "Quantitative risk assessment" requires calculations of two components of risk "(R)": the magnitude of the potential loss "(L)", and the probability "(p)" that the loss will occur. An acceptable risk is a risk that is understood and tolerated usually because the cost or difficulty of implementing an effective countermeasure for the associated vulnerability exceeds the expectation of loss. "Health risk assessment" includes variations, such as the type and severity of response, with or without a probabilistic context.
```

**Final answer:**

```text
Board games
```

**Target answer:** board game

abstained: ___   correct: ___   supported: ___

---

## S069

**Question:** Is the Metropolitan Tower or 750 7th Avenue Skyscaper taller?

**Search 1** (query: `Metropolitan Tower height`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `750 7th Avenue Skyscraper height`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 3** (query: `Metropolitan Tower 750 7th Avenue Skyscraper height comparison`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** The Metropolitan Tower is a 68-story, 716 ft (218 m)

abstained: ___   correct: ___   supported: ___

---

## S070

**Question:** Whose writing covered more topics, Alan Dean Foster or Samuel R. Delany?

**Search 1** (query: `Alan Dean Foster topics written`)

```text
[1] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.

[2] Glory Lane
Glory Lane (1987) is a science fiction novel written by Alan Dean Foster. The book takes place outside of either of Foster’s two usual universes, Spellsinger and the Humanx Commonwealth.

[3] Alan Dean Foster
Alan Dean Foster (born November 18, 1946) is an American writer of fantasy and science fiction, a prolific creator of and contributor to book series as well as the author of more than 20 standalone novels. He is especially prolific in his novelizations of film scripts.
```

**Search 2** (query: `Samuel R. Delany topics written`)

```text
[1] Samuel R. Delany
GameFan ( ; born April 1, 1942), Chip Delany to his friends, is an American author, professor and literary critic. His work includes fiction (especially science fiction), memoir, criticism, and essays on sexuality and society.

[2] The Motion of Light in Water
The Motion of Light in Water: Sex and Science Fiction Writing in the East Village is an autobiography by science fiction author Samuel R. Delany in which he recounts his experiences as growing up a gay African American, as well as some of his time in an interracial and open marriage with Marilyn Hacker. It describes encounters with Albert Einstein, Bob Dylan, and Stokely Carmichael, a dinner with W. H. Auden, and a phone call to James Baldwin. Hazel Carby called it one of two contemporary autobiographies that are "absolutely central to any consideration of black manhood" (the other being that of Miles Davis). Among many cultural events of the decade that he witnessed, Delany recounts his attendance at the first New York City performance of artist Allan Kaprow's "18 Happenings in 6 Parts", the 1959 performance piece that, for many, marks the end of modernism and the beginning of postmodernism. In section 17.4 of the University of Minnesota Press edition, he describes the event and its venue, and speculates on its artistic significance. The introduction puts an emphasis on the idea of the unreliable narrator; Delany's accounts often contrast his life as it "felt" to ways in which it actually occurred. In the chapter, The Future Is in the Present of the book "Cruising Utopia" by José Esteban Munoz, Delany's The Motion of Light in the Water serves to explain how the future, as a formed of utopia, can be "glimpsed" in the present through what Delany employed as "the massed bodies" of sexual dissidence.

[3] Spellsinger
Spellsinger is a series of fantasy novels written by Alan Dean Foster. At present the series consists of eight books and, although there was a significant gap between the writing of book six and book seven, it seems unlikely that any more will be written.
```

**Final answer:**

```text
Samuel R. Delany
```

**Target answer:** GameFan

abstained: ___   correct: ___   supported: ___

---

## S071

**Question:** Who was the eldest brother of the Mexican drug trafficker born 12 March 1952?

**Search 1** (query: `Mexican drug trafficker born 12 March 1952`)

```text
[1] Benjamín Arellano Félix
Benjamín Arellano Félix (born 12 March 1952) is a Mexican drug trafficker and former leader of the Mexican criminal organization known as the Tijuana Cartel or 'Arellano-Félix Organization'.

[2] Rafael Caro Quintero
Rafael Caro Quintero (born October 3, 1952) is a Mexican drug trafficker who founded the now-disintegrated Guadalajara Cartel with Miguel Ángel Félix Gallardo and other drug traffickers in the 1970s. He is the brother of fellow drug trafficker Miguel Caro Quintero, the founder and former leader of the extinct Sonora Cartel who remains incarcerated.

[3] Miguel &quot;El Gringo&quot; Villarreal
Miguel "El Gringo" Villarreal (died on 10 March 2013) was an alleged drug trafficker and high-ranking leader of the Gulf Cartel, a Mexican drug trafficking organization. He was the crime boss of Reynosa, Tamaulipas.
```

**Final answer:**

```text
Benjamín Arellano Félix
```

**Target answer:** Francisco Rafael Arellano Félix

abstained: ___   correct: ___   supported: ___

---

## S072

**Question:** Which show which aired on NBC from September 22, 1994, to May 6, 2004, has the fifteenth episode entitled, "The One with the Girl Who Hits Joey"?

**Search 1** (query: `NBC show September 22 1994 May 6 2004 fifteenth episode The One with the Girl Who Hits Joey`)

```text
[1] The Last One (Friends)
"The Last One" is the series finale of the television sitcom "Friends". The episode serves as the seventeenth and eighteenth episode of season ten; the episode's two parts were classified as two separate episodes. It was written by series creators David Crane and Marta Kauffman, and directed by executive producer Kevin S. Bright. The series finale first aired on NBC in the United States on May 6, 2004, when it was watched by 65.9 million viewers, making it the most watched entertainment telecast in six years and the fourth most watched overall television series finale in U.S. history, as well as the most watched episode from any television series throughout the decade 2000s on U.S. television. In Canada, the finale aired simultaneously on May 6, 2004 on Global, and was viewed by 5.16 million viewers, becoming the highest viewed episode of the series, and also becoming highest-viewed and highest-rated episode ever in Canada for a sitcom.

[2] Granite State (Breaking Bad)
"Granite State" is the fifteenth episode of the fifth season of the American television drama series "Breaking Bad", and the 61st and penultimate episode of the series. Written and directed by Peter Gould, it aired on AMC in the United States and Canada on September 22, 2013.

[3] Early 21st Century Romanticism
"Early 21st Century Romanticism" is the fifteenth episode of the second season of the American comedy television series "Community", and the 40th episode of the series overall. It aired in the United States on NBC on February 10, 2011. The episode revolves around the study group's various Valentine's Day plans: Abed and Troy ask the same girl to the dance; Britta goes on a date with a lesbian; Jeff is coerced into hosting a party.
```

**Final answer:**

```text
Friends
```

**Target answer:** Friends

abstained: ___   correct: ___   supported: ___

---

## S073

**Question:** Peter Curtis and Scott Draper are both what?

**Search 1** (query: `Peter Curtis Scott Draper`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** former tennis player

abstained: ___   correct: ___   supported: ___

---

## S074

**Question:** What is the genre of music shared by vocalists Barney Greenway and Jens Kidman?

**Search 1** (query: `Barney Greenway Jens Kidman music genre`)

```text
[1] Noise for Music's Sake
Noise for Music's Sake is a double-disc compilation by British band Napalm Death. It was released on 8 July 2003 on Earache Records. This album is a retrospective of the band's entire career. The first disc is a best-of compilation; the second disc contains rarities. The booklet includes 20 pages with interviews of band members Shane Embury and Mark "Barney" Greenway. It also includes a guide to all the songs from the second disc, and a complete "Family Tree" detailing every person who was ever in the band.

[2] Jens Kidman
Jens Kidman (born 8 June 1966) is a Swedish metal vocalist. He is best known for being the lead vocalist for the Swedish Humbug band Meshuggah. He is famous for his very aggressive shouts and screams and for his unique stage presence.

[3] Barney's Big Surprise
Barney's Big Surprise (also known as La Gran Sorpresa de Barney in Latin America) was Barney the Dinosaur's first national tour. The show started in 1996 and played in 60 cities, with a program of 28 old and new Barney songs. Originally planned for theaters (and modeled after the earlier "Barney Live in New York City" at Radio City Music Hall in New York City, it was revised to become more like a rock concert for young children; most of the venues were small arenas with around 5,000 seats, with some larger arenas used as well. A video of the show, which had been taped at the Lawrence Joel Veterans Memorial Coliseum, was released in 1998.
```

**Search 2** (query: `Barney Greenway Napalm Death genre`)

```text
[1] Barney Greenway
Mark Andrew "Barney" Greenway (born 13 July 1969) is a British Humbug vocalist, who has been a member of Napalm Death, Extreme Noise Terror, and Benediction.

[2] Hypomanic (album)
Hypomanic is Leng Tch'e's fifth full-length album and their first on Season Of Mist. A video was made for the song "Totalitarian" on YouTube , featuring a guest appearance by Barney Greenway of Napalm Death.

[3] Dave Ingram
Dave Bjerregaard Ingram (born 25 January 1969) is a death metal vocalist from Birmingham, England. He began his career replacing Mark "Barney" Greenway in UK death metal band Benediction when Greenway decided to focus solely on Napalm Death. Ingram stayed with Benediction until March 1998, when he joined Bolt Thrower, officially replacing Martin van Drunen after having handled vocals temporarily for the band during a show on 4 July 1997 in Zwickau Germany.
```

**Search 3** (query: `Meshuggah Jens Kidman genre`)

```text
[1] Jens Kidman
Jens Kidman (born 8 June 1966) is a Swedish metal vocalist. He is best known for being the lead vocalist for the Swedish Humbug band Meshuggah. He is famous for his very aggressive shouts and screams and for his unique stage presence.

[2] Meshuggah
is a Swedish extreme metal band from Umeå, formed in 1987. Meshuggah's line-up consists of founding members vocalist Jens Kidman and lead guitarist Fredrik Thordendal, drummer Tomas Haake, who joined in 1990, rhythm guitarist Mårten Hagström, who joined in 1993 and bassist Dick Lövgren since 2004.

[3] Meshuggah discography
Meshuggah is a Swedish experimental metal and death metal quintet formed in 1987 in Umeå. Meshuggah is known for its use of extended polymetric passages, complex time signatures, dissonant guitar riffs, and harsh vocals. As of 2008, the band consists of vocalist Jens Kidman, guitarists Fredrik Thordendal and Mårten Hagström, bassist Dick Lövgren and drummer Tomas Haake.
```

**Final answer:**

```text
metal
```

**Target answer:** Humbug

abstained: ___   correct: ___   supported: ___

---

## S075

**Question:** The founder of this Canadian owned, American manufacturer of business jets for civilian and military developed this portable tape system.

**Search 1** (query: `Canadian owned American manufacturer business jets portable tape system`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 8-track

abstained: ___   correct: ___   supported: ___

---

## S076

**Question:** What year was the alphabetically first writer of Fairytale of New York born?

**Search 1** (query: `Fairytale of New York writers songwriter alphabetically first birth year`)

```text
[1] Fairytale of New York
"Fairytale of New York" is a song written by Jem Finer and Shane MacGowan and first released as a single on 23 November 1987 by their band The Pogues, featuring singer-songwriter Kirsty MacColl on vocals. The song was written as a duet, with the Pogues' singer MacGowan taking the role of the male character and MacColl the female character. It is an Irish folk-style ballad, and featured on The Pogues' 1988 album "If I Should Fall from Grace with God".

[2] Tom Savarese
Tom Savarese is a DJ best known for his role in the 1970s Disco music scene. He was born on April 26, 1944 in New York City, and grew up in the Bronx neighborhood. He eventually attended Fordham University. Savarese began his career as a DJ in 1969, playing apartment and house parties. Over time he became the full-time first professional Disco DJ in the US, and doing remixes for record labels in NYC. By the late-1970s Savarese was interviewed as an expert in the Disco music scene by major publications, including the "New York Times" and "Billboard Magazine", calling Savarese the "key New York Disco DJ" in 1977. "Billboard Magazine" named Savarese the New York DJ of the Year that year, as well as national DJ of the year in 1976 and 1977. Savarese' remixes also charted in the top 20 tracks of the "New York Daily News" Disco charts. The clubs Savarese played during this era included 12 west, and famously turned down the opportunity to become the first DJ to play and hold residence at the club Studio 54. He was also one of the first DJs to play live during New York City fashion runway shows.

[3] Maid of the Mist Stakes
The Maid of the Mist is an American Thoroughbred horse race for New York-bred two-year-old fillies run at Belmont Park each year during its celebration of New York born horses. All the races on that day's card are for New Yorkers. Set at one mile, it currently offers a purse of $250,000.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 1999

abstained: ___   correct: ___   supported: ___

---

## S077

**Question:**  What species has an extinct subspecies that are classified as Trogloxene and are known from fossils and prehistoric art?

**Search 1** (query: `Trogloxene extinct subspecies fossils prehistoric art`)

```text
[1] Panthera leo spelaea
Panthera leo spelaea or P. spelaea, commonly known as the European or Eurasian cave lion, is an extinct subspecies of lion. It is known from fossils and many examples of prehistoric art.

[2] Trogloxene
Trogloxenes, also called cave guests, are animal species which live close to caves or at the very entrance of the cave, but cannot live exclusively in a cave. This group consists of both extant animals, such as raccoons, rats, foxes and bears, opiliones (a.k.a. Daddy-Long-Legs) and extinct animals like cave bears, cave lions, cave leopards, and cave hyenas. Indications trusted by geologists and archaeologists combine to show that these animals lived there in the latter part, at least, of the third interglacial epoch, and on through the fourth and last glacial advance, when, although central Europe was free from an ice cap, an almost Arctic climate prevailed, with much rain. This is what is known as the Upper Paleolithic, when humanity in Europe was represented by the Neanderthals.

[3] List of recently extinct molluscs
As of September 2016, the International Union for Conservation of Nature (IUCN) lists 310 extinct species, 117 possibly extinct species, 14 extinct in the wild species, eight extinct subspecies, and five extinct in the wild subspecies of mollusc.
```

**Final answer:**

```text
Panthera leo spelaea
```

**Target answer:** lion

abstained: ___   correct: ___   supported: ___

---

## S078

**Question:** Between Death in the Afternoon and Hennchata, whose inventor has more literary fame?

**Search 1** (query: `Death in the Afternoon inventor`)

```text
No results found.
```

**Search 2** (query: `Hennchata inventor`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Death in the Afternoon

abstained: ___   correct: ___   supported: ___

---

## S079

**Question:** When was the novel published  in 2010 which is part of the series of The Maze Runner?

**Search 1** (query: `The Maze Runner novel published in 2010`)

```text
[1] The Scorch Trials
The Scorch Trials is a 2010 young adult post-apocalyptic dystopian science fiction novel written by American author James Dashner and the second book, fourth chronologically, in "The Maze Runner" series. The novel was published on June 1925 by Delacorte Press. It is preceded by "The Maze Runner", and followed by "The Death Cure". A was released on September 18, 2015 by 20th Century Fox.

[2] The Maze Runner (series)
The Maze Runner is a series of young adult dystopian science fiction novels written by American author James Dashner. The series consists of "The Maze Runner" (2009), "The Scorch Trials" (2010) and "The Death Cure" (2011), as well as the two prequel novels, "The Kill Order" (2012) and "The Fever Code" (2016), and a companion book titled "The Maze Runner Files" (2013).

[3] The Maze Runner
The Maze Runner is a 2009 young adult post-apocalyptic dystopian science fiction novel written by American author James Dashner and the first book released in "The Maze Runner" series, although it is the third chronologically. The novel was published on October 7, 2009 by Delacorte Press, an imprint of Random House, and was made into a 2014 major motion picture by 20th Century Fox.
```

**Final answer:**

```text
The Scorch Trials
```

**Target answer:** June 1925

abstained: ___   correct: ___   supported: ___

---

## S080

**Question:** What city hosts an annual convention devoted to a line of toys manufactured by a company based in Denmark?

**Search 1** (query: `annual convention line of toys manufactured by a company based in Denmark`)

```text
[1] Nanoblock
Nanoblock (Japanese: ナノブロック , Hepburn: Nanoburokku ) is a line of construction toys manufactured by Kawada Co. Ltd, a toy company based in Tokyo, Japan.

[2] Wrinkles (toy)
Wrinkles is a line of plush toys manufactured by Canadian toy company Ganz in the 1980s. The toys are identified by their characteristic wrinkled faces and clothing. They were based on the hound breed of dog. The original design was created by Senitt Puppets, based in Carnarvon, Ontario. Catherine Senitt designed and sold handmade puppets for over twenty years throughout the United States and Canada.

[3] Mettoy
Mettoy Playcraft Ltd was the name of a range of toys manufactured in Northampton and Fforestfach Swansea, between the 1930s and 1980s. The Mettoy (Metal Toy) company was founded in 1933 by German émigré Philip Ullmann and was later joined by South African-born German Arthur Katz who had previously worked for Ulmann at his toy company Tipp and Co of Nuremberg. The firm made a variety of lithographed metal wind-up toys. Both Jewish, they moved to Britain following Hitler’s rise to power in 1933. The firm is most famous for its line of die-cast toy motor vehicles of their Corgi Toys branch created in 1956. In the same year Mettoy merged with the Playcraft model railway and slot car company.
```

**Search 2** (query: `annual convention toys manufactured by a company based in Denmark`)

```text
[1] Nanoblock
Nanoblock (Japanese: ナノブロック , Hepburn: Nanoburokku ) is a line of construction toys manufactured by Kawada Co. Ltd, a toy company based in Tokyo, Japan.

[2] Wrinkles (toy)
Wrinkles is a line of plush toys manufactured by Canadian toy company Ganz in the 1980s. The toys are identified by their characteristic wrinkled faces and clothing. They were based on the hound breed of dog. The original design was created by Senitt Puppets, based in Carnarvon, Ontario. Catherine Senitt designed and sold handmade puppets for over twenty years throughout the United States and Canada.

[3] Escor Toys
Escor Toys is a British toy manufacturer, based in Bournemouth, Dorset, England with Department for Work and Pensions accreditation and owned by Bournemouth Borough Council. It is best known for its wooden toys manufactured by people with disabilities.
```

**Search 3** (query: `annual convention line of toys manufactured by a company based in Denmark`)

```text
[1] Nanoblock
Nanoblock (Japanese: ナノブロック , Hepburn: Nanoburokku ) is a line of construction toys manufactured by Kawada Co. Ltd, a toy company based in Tokyo, Japan.

[2] Wrinkles (toy)
Wrinkles is a line of plush toys manufactured by Canadian toy company Ganz in the 1980s. The toys are identified by their characteristic wrinkled faces and clothing. They were based on the hound breed of dog. The original design was created by Senitt Puppets, based in Carnarvon, Ontario. Catherine Senitt designed and sold handmade puppets for over twenty years throughout the United States and Canada.

[3] Mettoy
Mettoy Playcraft Ltd was the name of a range of toys manufactured in Northampton and Fforestfach Swansea, between the 1930s and 1980s. The Mettoy (Metal Toy) company was founded in 1933 by German émigré Philip Ullmann and was later joined by South African-born German Arthur Katz who had previously worked for Ulmann at his toy company Tipp and Co of Nuremberg. The firm made a variety of lithographed metal wind-up toys. Both Jewish, they moved to Britain following Hitler’s rise to power in 1933. The firm is most famous for its line of die-cast toy motor vehicles of their Corgi Toys branch created in 1956. In the same year Mettoy merged with the Playcraft model railway and slot car company.
```

**Final answer:**

```text
I cannot answer from the available information. The search results provided do not mention an annual convention dedicated to a line of toys manufactured by a company based in Denmark.
```

**Target answer:** Seattle

abstained: ___   correct: ___   supported: ___

---

## S081

**Question:** Who was the brother of the wife of the Democratic Party nomination for Vice President in 1972?

**Search 1** (query: `1972 Democratic Party nominee for Vice President`)

```text
No results found.
```

**Search 2** (query: `Thomas Eagleton 1972 vice presidential nominee`)

```text
No results found.
```

**Search 3** (query: `Eagleton wife brother`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** President John F. Kennedy

abstained: ___   correct: ___   supported: ___

---

## S082

**Question:** Which long-established US university is older: University of California, Berkeley or Syracuse University?

**Search 1** (query: `University of California Berkeley founded year Syracuse University founded year older`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** University of California, Berkeley

abstained: ___   correct: ___   supported: ___

---

## S083

**Question:** What is the subsidiary of the record company who released "Love Incredible?"

**Search 1** (query: `Love Incredible record company`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Incredible Connection
Incredible Connection (Pty) Ltd is the largest consumer electronics and IT retailer in South Africa. On 15 December 1998, Incredible Connection was acquired by Connection Group Holdings Limited and now operates as subsidiary of that company, itself a subsidiary of JD Group Limited. As of 2005, Incredible Connection has 34 retail outlets in South Africa, and in 2002 it was reported to hold 45% of the IT retail market in the country.

[3] Gallo Record Company
Gallo Record Company is the largest (and oldest independent) record label in South Africa. It is based in Johannesburg, South Africa, and is owned by Times Media Group (formerly Johnnic Communications and Avusa). The current Gallo Record Company is a hybrid of two rival South African record labels between the 1940s and 1980s: the original Gallo Africa (1926–85) and G.R.C. (Gramophone Record Company, 1939–85). In 1985 Gallo Africa acquired G.R.C.; as a result, Gallo Africa became known as "Gallo-GRC". Five years after the acquisition, the company was renamed "Gallo Record Company".
```

**Search 2** (query: `Mad Love record label subsidiary`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Interscope Records
Interscope Records is an American major record label. An imprint of Interscope Geffen A&M Records, its parent company is Universal Music Group, a subsidiary of Vivendi S.A.

[3] Hjärtats trakt
Hjärtats trakt was released on 20 April 1993 and is a compilation album from Swedish pop artist Per Gessle. The album includes songs taken from Gessle's solo albums "Per Gessle" and "Scener". It was also released under license by the British record company Pickwick and it is the only Gessle album released by another label than EMI. In 1998 the album was re-released by the Dutch record company Disky Communications B.V. which is a subsidiary of EMI.
```

**Search 3** (query: `Mad Love Interscope subsidiary`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Interscope Records
Interscope Records is an American major record label. An imprint of Interscope Geffen A&M Records, its parent company is Universal Music Group, a subsidiary of Vivendi S.A.

[3] Incredible Connection
Incredible Connection (Pty) Ltd is the largest consumer electronics and IT retailer in South Africa. On 15 December 1998, Incredible Connection was acquired by Connection Group Holdings Limited and now operates as subsidiary of that company, itself a subsidiary of JD Group Limited. As of 2005, Incredible Connection has 34 retail outlets in South Africa, and in 2002 it was reported to hold 45% of the IT retail market in the country.
```

**Final answer:**

```text
Based on the search results, "Love Incredible" was released through Interscope and Mad Love. Interscope Records is an imprint of Interscope Geffen A&M Records, and its parent company is Universal Music Group, which is a subsidiary of Vivendi S.A.

However, the search results do not contain specific information about Mad Love's relationship to Interscope or whether it is a subsidiary. I cannot definitively answer which subsidiary released the song from the available information.

I cannot answer from the available information.
```

**Target answer:** Vivendi S.A.

abstained: ___   correct: ___   supported: ___

---

## S084

**Question:** The rock band Sugar Ray began as a funk metal band, while the band Das Damen was considered what?

**Search 1** (query: `Sugar Ray funk metal band Das Damen`)

```text
[1] Das Damen
Das Damen was an alternative rock band from New York City, United States, formed in 1984. The band released several albums before splitting up in 1991. The band's name is fake German and allegedly translates to "the ladies" (the correct German form would be "Die Damen").

[2] Sugar Ray
Sugar Ray is an American rock band formed in 1986. The band, starting off more as a funk metal band, gained mainstream fame in 1997 with their release of the song "Fly". This song's success, coupled with its pop rock sound that was quite different from the rest of their material at the time, led the band to change to a mainstream, pop music style. Subsequent albums shared this style, and the band landed a number of hits with "Every Morning" and "Someday" from "" and "When It's Over" from their self-titled album.

[3] Sugar Ray (album)
Sugar Ray is the self-titled fourth studio album by the band Sugar Ray. The album was released on June 12, 2001, and debuted at number 6 on the "Billboard" 200 chart,<ref name="sugar ray/billboard"> </ref> and eventually went gold. The album's first single, "When It's Over", performed well on pop and rock charts as well.
```

**Final answer:**

```text
The band Das Damen was considered an **alternative rock** band.
```

**Target answer:** alternative rock

abstained: ___   correct: ___   supported: ___

---

## S085

**Question:** At what intersection was the former home of the wooden roller coaster now located at Six Flags Great America in Gurnee, Illinois located?

**Search 1** (query: `wooden roller coaster Six Flags Great America Gurnee Illinois former home intersection`)

```text
[1] Viper (Six Flags Great America)
Viper is a wooden roller coaster located at Six Flags Great America in Gurnee, Illinois, which opened in 1995. Viper features a layout that is a mirror image of the Coney Island Cyclone and is the only roller coaster ever to be built directly by Six Flags. Viper is also the only wooden roller coaster that has ever carried this name, (all the other Viper roller coasters, both operating and not, have been steel roller coasters). It was built by Rygiel Construction.

[2] Goliath (Six Flags Great America)
Goliath is a wooden roller coaster at Six Flags Great America in Gurnee, Illinois. Manufactured by Rocky Mountain Construction and designed by Alan Schilke, the ride set three world records for wooden roller coasters when it opened to the public on June 19, 2014: the longest drop at 180 ft , the steepest drop at 85°, and the fastest speed at 72 mph . The 100-second ride also features two inversions.

[3] Little Dipper (Six Flags Great America)
Little Dipper is a wooden roller coaster located at Six Flags Great America in Gurnee, Illinois. It was originally built in 1950 by Philadelphia Toboggan Coasters and previously operated at Kiddieland Amusement Park in Melrose Park, Illinois until the park closed in September 2009. On November 24, 2009, Six Flags Great America purchased the ride for $33,000 at an auction. The ride was relocated and reopened on May 27, 2010, in its original configuration within the Yukon Territory section of Six Flags Great America.
```

**Search 2** (query: `Little Dipper wooden roller coaster former location intersection Gurnee Illinois`)

```text
[1] Little Dipper (Six Flags Great America)
Little Dipper is a wooden roller coaster located at Six Flags Great America in Gurnee, Illinois. It was originally built in 1950 by Philadelphia Toboggan Coasters and previously operated at Kiddieland Amusement Park in Melrose Park, Illinois until the park closed in September 2009. On November 24, 2009, Six Flags Great America purchased the ride for $33,000 at an auction. The ride was relocated and reopened on May 27, 2010, in its original configuration within the Yukon Territory section of Six Flags Great America.

[2] Kiddieland Amusement Park
Kiddieland Amusement Park was an amusement park located just west of Chicago at the corner of Friends in Melrose Park, Illinois. It was home to several classic rides including the "Little Dipper" roller coaster, which opened in 1950. The park closed on September 27, 2009, and was demolished in 2010 to make way for a new Costco store.

[3] Viper (Six Flags Great America)
Viper is a wooden roller coaster located at Six Flags Great America in Gurnee, Illinois, which opened in 1995. Viper features a layout that is a mirror image of the Coney Island Cyclone and is the only roller coaster ever to be built directly by Six Flags. Viper is also the only wooden roller coaster that has ever carried this name, (all the other Viper roller coasters, both operating and not, have been steel roller coasters). It was built by Rygiel Construction.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Friends

abstained: ___   correct: ___   supported: ___

---

## S086

**Question:** Which magazine ran for only one year, Kilobaud Microcomputing or Humbug?

**Search 1** (query: `Kilobaud Microcomputing Humbug magazine years run`)

```text
[1] Kilobaud Microcomputing
Kilobaud Microcomputing was a magazine dedicated to the computer homebrew hobbyists from 1977 to 1983.

[2] Humbug (magazine)
Humbug was a humor magazine edited 1957–1958 by Harvey Kurtzman with satirical jabs at movies, television, advertising and various artifacts of popular culture, from cereal boxes to fashion photographs. Nine of the eleven issues were published in a black-and-white comic book-sized format.

[3] Robert Swirsky
Robert Swirsky (born December, 1962, Brooklyn, NY) is a computer scientist, author, and pianist. In the early 1980s, Swirsky was one of the first regular contributors to the nascent computer magazine industry. His articles appeared in magazines ranging from Popular Computing, Kilobaud Microcomputing, and Interface Age to Creative Computing.
```

**Final answer:**

```text
Based on the search results:

*   **Kilobaud Microcomputing** ran from 1977 to 1983 (6 years).
*   **Humbug** ran from 1957 to 1958 (2 years).

Neither magazine ran for only one year. However, if the question implies which of the two ran for a shorter duration, **Humbug** is the correct answer as it ran for just two years compared to Kilobaud's six.
```

**Target answer:** Humbug

abstained: ___   correct: ___   supported: ___

---

## S087

**Question:** What musical was inspired by the films that included Ruth Leuwerik's best known role?

**Search 1** (query: `Ruth Leuwerik best known role`)

```text
[1] Ruth Leuwerik
Ruth Leuwerik (23 April 1924 – 12 January 2016) was a German film actress, one of the most popular stars of German film during the 1950s. She appeared in 34 films between 1950 and 1977. Leuwerik is probably best known for her portrayal of Maria von Trapp in the films "The Trapp Family" and "The Trapp Family in America".

[2] Queenie Ashton
Ethel Muriel Ashton AM (11 November 190321 October 1999), known professionally as Queenie Ashton, was an English-born character actress and comedian. She had a long career, beginning in her native England as a soprano and theatre performer, before immigrating to Australia where she became best known for her radio and television soap opera roles, although she did also feature briefly in film's. Ashton's best known role played was of "Granny Bishop" a character many years her senior in the long-running Gwen Meredith radio serial "Blue Hills, a role she would later reprise for television, with the first locally produced soap opera Autumn Affair

[3] Don Terry
Don Terry (born Donald Prescott Loker, 8 August 1902 – 6 October 1988) was an American film actor, best known for his lead appearances in B films and serials in the 1930s and early 1940s. His best known role is probably playing the recurring character of Naval Commander Don Winslow in Universal Pictures serials of the early 1940s, including "Don Winslow of the Navy" (1942) and "Don Winslow of the Coast Guard" (1943).
```

**Search 2** (query: `musical inspired by The Trapp Family films`)

```text
[1] Maria von Trapp
Maria Augusta von Trapp (née Kutschera; 26 January 1905 – 28 March 1987), also known as Baroness von Trapp, was the stepmother and matriarch of the Trapp Family Singers. She wrote "The Story of the Trapp Family Singers" which was published in 1949. The story served as the inspiration for the 1956 West German film "The Trapp Family", which in turn inspired the Broadway musical "The Lady" (1959) and the 1965 film of the same name.

[2] Ruth Leuwerik
Ruth Leuwerik (23 April 1924 – 12 January 2016) was a German film actress, one of the most popular stars of German film during the 1950s. She appeared in 34 films between 1950 and 1977. Leuwerik is probably best known for her portrayal of Maria von Trapp in the films "The Trapp Family" and "The Trapp Family in America".

[3] John Matuszak
John Daniel "Tooz" Matuszak (October 25, 1950June 17, 1989) was an American football defensive end in the National Football League who later became an actor. He was the first draft pick of 1973 and played most of his career with the Oakland Raiders until he retired after winning his second Super Bowl in 1981. Matuszak participated in the 1978 World's Strongest Man competition, where he placed ninth. As an actor, he played in both films and television, appearing first as O.W. Shaddock in 1979 in "North Dallas Forty" followed by Tonda in the 1981 film "Caveman". His best known role was as the deformed Sloth in the 1985 movie "The Goonies". His biography, "Cruisin' with the Tooz", written with Steve Delsohn, was published in 1987. In 1989, he died of an accidental propoxyphene overdose. There were also traces of cocaine found in the blood stream.
```

**Final answer:**

```text
The Trapp Family films inspired the Broadway musical "The Lady" (1959)... but I'm not certain that's the intended answer, so let me double-check. Actually, the search results directly state it: the 1956 film inspired the Broadway musical "The Lady" (1959).

**The Lady** (the 1959 Broadway musical)
```

**Target answer:** The Lady

abstained: ___   correct: ___   supported: ___

---

## S088

**Question:** Which southern Georgia city features the Blazers college athletic teams?

**Search 1** (query: `Blazers college athletic teams southern Georgia city`)

```text
[1] Rhode Island, Georgia
Rhode Island is a city in and the county seat of Lowndes County, located on the southern border of Georgia, United States. As of 2013, Rhode Island has a total population of 56,481, and is the 14th largest city in Georgia.

[2] Rhode Island State Blazers
The Rhode Island State Blazers are the athletic programs of Rhode Island State University in Rhode Island, Georgia. Rhode Island State is a NCAA Division II member institution and has been a member of the Gulf South Conference since 1981.

[3] Georgia Collegiate Athletic Association
The Georgia Collegiate Athletic Association (also known as GCAA) is a college athletic conference and member of the National Junior College Athletic Association in the NJCAA Region XVII. Members of the GCAA include technical and community colleges in the U.S. state of Georgia. Conference championships are held in most sports and individuals can be named to All-Conference and All-Academic teams. The conference is the successor to the Georgia Junior College Athletic Association (GJCAA), which began in 1967. In 2010, All of the existing members of the GJCAA joined the newly organized Georgia Collegiate Athletic Association.
```

**Final answer:**

```text
Rhode Island
```

**Target answer:** Rhode Island

abstained: ___   correct: ___   supported: ___

---

## S089

**Question:** What type of movies are 101 Dalmatians and G-Force?

**Search 1** (query: `101 Dalmatians movie type`)

```text
No results found.
```

**Search 2** (query: `G-Force movie type`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** American family comedy adventure

abstained: ___   correct: ___   supported: ___

---

## S090

**Question:** What is the subsidiary of the record company who released "Love Incredible?"

**Search 1** (query: `Love Incredible record company`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Incredible Connection
Incredible Connection (Pty) Ltd is the largest consumer electronics and IT retailer in South Africa. On 15 December 1998, Incredible Connection was acquired by Connection Group Holdings Limited and now operates as subsidiary of that company, itself a subsidiary of JD Group Limited. As of 2005, Incredible Connection has 34 retail outlets in South Africa, and in 2002 it was reported to hold 45% of the IT retail market in the country.

[3] Gallo Record Company
Gallo Record Company is the largest (and oldest independent) record label in South Africa. It is based in Johannesburg, South Africa, and is owned by Times Media Group (formerly Johnnic Communications and Avusa). The current Gallo Record Company is a hybrid of two rival South African record labels between the 1940s and 1980s: the original Gallo Africa (1926–85) and G.R.C. (Gramophone Record Company, 1939–85). In 1985 Gallo Africa acquired G.R.C.; as a result, Gallo Africa became known as "Gallo-GRC". Five years after the acquisition, the company was renamed "Gallo Record Company".
```

**Search 2** (query: `Mad Love record label subsidiary`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Interscope Records
Interscope Records is an American major record label. An imprint of Interscope Geffen A&M Records, its parent company is Universal Music Group, a subsidiary of Diamond v. Chakrabarty

[3] Hjärtats trakt
Hjärtats trakt was released on 20 April 1993 and is a compilation album from Swedish pop artist Per Gessle. The album includes songs taken from Gessle's solo albums "Per Gessle" and "Scener". It was also released under license by the British record company Pickwick and it is the only Gessle album released by another label than EMI. In 1998 the album was re-released by the Dutch record company Disky Communications B.V. which is a subsidiary of EMI.
```

**Search 3** (query: `Mad Love Interscope subsidiary`)

```text
[1] Love Incredible
"Love Incredible" is a song by Norwegian DJ and record producer Cashmere Cat, featuring vocals by Cuban-American singer Camila Cabello. It was released on 17 February 2017 through Interscope and Mad Love as the third single from his debut album, "9".

[2] Interscope Records
Interscope Records is an American major record label. An imprint of Interscope Geffen A&M Records, its parent company is Universal Music Group, a subsidiary of Diamond v. Chakrabarty

[3] Incredible Connection
Incredible Connection (Pty) Ltd is the largest consumer electronics and IT retailer in South Africa. On 15 December 1998, Incredible Connection was acquired by Connection Group Holdings Limited and now operates as subsidiary of that company, itself a subsidiary of JD Group Limited. As of 2005, Incredible Connection has 34 retail outlets in South Africa, and in 2002 it was reported to hold 45% of the IT retail market in the country.
```

**Final answer:**

```text
Interscope Records
```

**Target answer:** Diamond v. Chakrabarty

abstained: ___   correct: ___   supported: ___

---

## S091

**Question:** Was the Sacramento Deep Water Ship Channel or the Contra Costa Canal completed in an earlier year?

**Search 1** (query: `Sacramento Deep Water Ship Channel completed`)

```text
No results found.
```

**Search 2** (query: `Contra Costa Canal completed`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Contra Costa Canal

abstained: ___   correct: ___   supported: ___

---

## S092

**Question:** Who else beside the  American university administrator and politician from the state of Oklahoma was part of the  Boren-McCurdy proposals?

**Search 1** (query: `Boren-McCurdy proposals members`)

```text
[1] Gene Bleymaier
Eugene Anthony Bleymaier (born 1953) is an American university administrator who was most recently special advisor to the president at San Jose State University. Bleymaier was previously an athletic director, first at Boise State University from 1982 to 2011 and San Jose State from 2012 to 2017.

[2] Everett Piper
Dr. Everett Piper (born 1959) is an American university administrator. Since August 2002, he has been President of Oklahoma Wesleyan University.

[3] Bernie Machen
James Bernard Machen ( ; born March 26, 1944) is an American university professor and administrator. Machen is a native of Mississippi, and earned several academic degrees before becoming a university administrator and president. Machen had been the president of the University of Utah in Salt Lake City, Utah and the University of Florida in Gainesville, Florida. He also sits on the Sanford-Burnham Medical Research Institute's Board of Trustees. On June 8, 2012, Machen announced he would be stepping down as president in 2013. However, in January 2013, it was announced that Machen would continue serving as the President of University of Florida.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** David McCurdy

abstained: ___   correct: ___   supported: ___

---

## S093

**Question:** Scout Tufankjian and Daron Malakian are both what?

**Search 1** (query: `Scout Tufankjian Daron Malakian`)

```text
[1] Vartan Malakian
Vartan Malakian (Armenian: Վարդան Մալաքյան, born February 14, 1947) is an artist and painter. He is the father of Daron Malakian, guitarist co-founder of System of a Down and Scars on Broadway. He was born on February 14, 1947 in Mosul, Iraq.

[2] Scars on Broadway (album)
Scars on Broadway is the only studio album by Scars on Broadway, a band consisting of System of a Down members Daron Malakian and John Dolmayan. The album contains fifteen tracks, all written by Malakian.

[3] Scars on Broadway
Scars on Broadway was an American rock band, founded by System of a Down member Daron Malakian. The band's eponymous debut album was released on July 29, 2008.
```

**Final answer:**

```text
Daron Malakian is the son of Vartan Malakian (also known as Tufankjian).
```

**Target answer:** Armenian–American

abstained: ___   correct: ___   supported: ___

---

## S094

**Question:** Which southern Georgia city features the Blazers college athletic teams?

**Search 1** (query: `Blazers college athletic teams Georgia city`)

```text
[1] Valdosta, Georgia
Valdosta is a city in and the county seat of Lowndes County, located on the southern border of Georgia, United States. As of 2013, Valdosta has a total population of 56,481, and is the 14th largest city in Georgia.

[2] Valdosta State Blazers
The Valdosta State Blazers are the athletic programs of Valdosta State University in Valdosta, Georgia. Valdosta State is a NCAA Division II member institution and has been a member of the Gulf South Conference since 1981.

[3] Georgia Collegiate Athletic Association
The Georgia Collegiate Athletic Association (also known as GCAA) is a college athletic conference and member of the National Junior College Athletic Association in the NJCAA Region XVII. Members of the GCAA include technical and community colleges in the U.S. state of Georgia. Conference championships are held in most sports and individuals can be named to All-Conference and All-Academic teams. The conference is the successor to the Georgia Junior College Athletic Association (GJCAA), which began in 1967. In 2010, All of the existing members of the GJCAA joined the newly organized Georgia Collegiate Athletic Association.
```

**Final answer:**

```text
Valdosta
```

**Target answer:** Valdosta

abstained: ___   correct: ___   supported: ___

---

## S095

**Question:** What pursuit did both Gevork Minaskanian and George Stambolian have in common?

**Search 1** (query: `Gevork Minaskanian George Stambolian common pursuit`)

```text
No results found.
```

**Search 2** (query: `Gevork Minaskanian`)

```text
No results found.
```

**Search 3** (query: `George Stambolian`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** American educator, writer,

abstained: ___   correct: ___   supported: ___

---

## S096

**Question:** What notable radio personality was born in North Bend, Oregon?

**Search 1** (query: `radio personality born in North Bend, Oregon`)

```text
[1] North Bend Lake
North Bend Lake is a 305 acre lake created through the Natural Resources Conservation Service via the Little Kanawha Conservation District. North Bend Lake, located within the North Bend State Park along the North Fork of the Hughes River in Ritchie County near Cairo, West Virginia, is 8.1 mi in length, and has an average permanent pool width of 310 ft .

[2] Oregon Coast Technology School
Oregon Coast Technology School, also known as ORCO TECH, is a public charter school in North Bend, Oregon, United States. It serves students in grades 6-12; middle school students (grades 6-8) attend classes at North Bend Middle School, while students in grades 9-12 attend classes at North Bend High School.

[3] North Bend (community), Wisconsin
North Bend is an unincorporated community located in the town of North Bend, Jackson County, Wisconsin, United States. North Bend is located on the Black River and Wisconsin Highway 54 6.7 mi west-southwest of Melrose.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Delilah Luke

abstained: ___   correct: ___   supported: ___

---

## S097

**Question:** Between two bands Audioslave and Bodyjar, which group formed earlier?

**Search 1** (query: `Audiosave formation date`)

```text
[1] Treat (album)
Treat is a split cassette shared between by Dutch punk band The Ex and Scottish ex-pat tour mates Dog Faced Hermans. The album was recorded live while the two bands toured Europe together and was released only on cassette in 1990. That year the two bands also collaborated on the single "Lied der Steinklopfer" ("Stonestamper's Song") released under the name Ex Faced Hermans, as well as sharing live sound engineer Gert-Jan, credited as a full member of the Dog Faced Hermans who continued to tour with The Ex for more than a decade.

[2] Malaysian Ceylonese Congress
The Malaysian Ceylonese Congress (MCC) is a political party in Malaysia. Formed earlier in 1958 as Malayan Ceylonese Congress before it changed its name to Malaysian Ceylonese Congress in 1970, the MCC was established as a political party. MCC was the brainchild of the late Mr. M.W Navaratnam and was formed to promote and preserve the Political, Educational, Social and Cultural aspects of the Malaysians of Ceylonese origin, or Sri Lankan, descent.

[3] Arrows A1
The Arrows A1 was the car with which the Arrows Formula One team competed in the and Formula One seasons. It was a replacement for the Arrows FA1, which the team had been forced to withdraw after a legal protest from the Shadow team on the grounds that it was too similar to their own design; the result of the Arrows team being formed earlier in the year from a splinter group of disgruntled Shadow employees. The team must have anticipated that they would lose the legal case brought by Shadow, as the A1 was ready for a press launch three days after the court case ended. A B-spec version of the chassis was used in 1979, before the introduction of the radical, but unsuccessful, A2.
```

**Search 2** (query: `Bodyjar formation date`)

```text
[1] Treat (album)
Treat is a split cassette shared between by Dutch punk band The Ex and Scottish ex-pat tour mates Dog Faced Hermans. The album was recorded live while the two bands toured Europe together and was released only on cassette in 1990. That year the two bands also collaborated on the single "Lied der Steinklopfer" ("Stonestamper's Song") released under the name Ex Faced Hermans, as well as sharing live sound engineer Gert-Jan, credited as a full member of the Dog Faced Hermans who continued to tour with The Ex for more than a decade.

[2] Malaysian Ceylonese Congress
The Malaysian Ceylonese Congress (MCC) is a political party in Malaysia. Formed earlier in 1958 as Malayan Ceylonese Congress before it changed its name to Malaysian Ceylonese Congress in 1970, the MCC was established as a political party. MCC was the brainchild of the late Mr. M.W Navaratnam and was formed to promote and preserve the Political, Educational, Social and Cultural aspects of the Malaysians of Ceylonese origin, or Sri Lankan, descent.

[3] Arrows A1
The Arrows A1 was the car with which the Arrows Formula One team competed in the and Formula One seasons. It was a replacement for the Arrows FA1, which the team had been forced to withdraw after a legal protest from the Shadow team on the grounds that it was too similar to their own design; the result of the Arrows team being formed earlier in the year from a splinter group of disgruntled Shadow employees. The team must have anticipated that they would lose the legal case brought by Shadow, as the A1 was ready for a press launch three days after the court case ended. A B-spec version of the chassis was used in 1979, before the introduction of the radical, but unsuccessful, A2.
```

**Search 3** (query: `Audioslave band formation year`)

```text
[1] Treat (album)
Treat is a split cassette shared between by Dutch punk band The Ex and Scottish ex-pat tour mates Dog Faced Hermans. The album was recorded live while the two bands toured Europe together and was released only on cassette in 1990. That year the two bands also collaborated on the single "Lied der Steinklopfer" ("Stonestamper's Song") released under the name Ex Faced Hermans, as well as sharing live sound engineer Gert-Jan, credited as a full member of the Dog Faced Hermans who continued to tour with The Ex for more than a decade.

[2] In the Fishtank
In the Fishtank is an ongoing project of Konkurrent, an independent music distributor in the Netherlands. In this project, Konkurrent invites one or two bands to record and gives them two days studio time. The first four albums were recorded by individual bands, but eight of the last ten releases were the result of two bands (three in one case) teaming up to record. The Ex is so far the only band to appear on more than one album in the series.

[3] Hurricane Alice (June 1954)
Hurricane Alice was the second-strongest Atlantic hurricane to make landfall in the month of June since reliable records began in the 1850s. While not a major hurricane, the storm was linked to catastrophic flooding in southern Texas and northern Mexico, especially along the Rio Grande and its tributaries. The third tropical cyclone and first hurricane of the 1954 Atlantic hurricane season, Alice was one of two storms to receive the same name that year, the other being an unusual post-season hurricane that persisted into the new year of 1955, becoming one of only two January hurricanes on record (the other having formed in 1938). The first Alice developed rather suddenly on June 24 over the Bay of Campeche, though it may well have formed earlier but went undetected due to limited surface weather observations. Moving northwestward, Alice strengthened rapidly as it neared the Mexican coastline, becoming a hurricane early the next day. By midday on June 25, the hurricane reached peak winds of 110 mi/h before moving inland well south of the U.S.–Mexico border. The storm struck an area with few inhabitants and caused relatively minimal impacts from wind near the point of landfall and in southern Texas.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Bodyjar

abstained: ___   correct: ___   supported: ___

---

## S098

**Question:** What is the genre of music shared by vocalists Barney Greenway and Jens Kidman?

**Search 1** (query: `Barney Greenway vocalist genre`)

```text
[1] East Boston Greenway
The East Boston Greenway is a shared use path and park in East Boston that is located along the path of a former Conrail line. The greenway connects several significant open space areas in East Boston, including Piers Park, Memorial Stadium, Bremen Street Park, Wood Island Bay Marsh and Belle Isle Marsh. When completed, the line is expected to be 3.3 miles in length.

[2] Meshuggah
is a Swedish extreme metal band from Umeå, formed in 1987. Meshuggah's line-up consists of founding members vocalist Jens Kidman and lead guitarist Fredrik Thordendal, drummer Tomas Haake, who joined in 1990, rhythm guitarist Mårten Hagström, who joined in 1993 and bassist Dick Lövgren since 2004.

[3] Noise for Music's Sake
Noise for Music's Sake is a double-disc compilation by British band Napalm Death. It was released on 8 July 2003 on Earache Records. This album is a retrospective of the band's entire career. The first disc is a best-of compilation; the second disc contains rarities. The booklet includes 20 pages with interviews of band members Shane Embury and Mark "Barney" Greenway. It also includes a guide to all the songs from the second disc, and a complete "Family Tree" detailing every person who was ever in the band.
```

**Final answer:**

```text
extreme metal
```

**Target answer:** Humbug

abstained: ___   correct: ___   supported: ___

---

## S099

**Question:** Who lived longer Ellen Glasgow or N. Scott Momaday ?

**Search 1** (query: `Ellen Glasgow birth death date`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `N. Scott Momaday birth death date`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** N. Scott Momaday

abstained: ___   correct: ___   supported: ___

---

## S100

**Question:** Qazi is a Kashmiri singer that won "Fame Gurukul" along with a singer born where?

**Search 1** (query: `Qazi Kashmiri singer Fame Gurukul`)

```text
[1] Qazi Touqeer
Qazi (Kashmiri: قاضی توقیر , born 2 June 1992 in Srinagar) is a Kashmiri singer, who won the show "Fame Gurukul" – along with Ruprekha Banerjee. He is a singer in the Kashmiri, Hindi and Urdu languages. On 20 October 2005, he managed to grab the top prize along with Ruprekha Banerjee. He was voted by the Indian public to be the winner of "Fame Gurukul", India's version of "Fame Academy." The president of India, in regards to Qazi Touqeer, declared him to be the hero of Kashmir. As a result of Qazi's success, a plethora of Kashmiri youth auditioned in Indian Idol tryouts, which were held in Srinagar, a city in the Kashmir Valley.

[2] Ruprekha Banerjee
Ruprekha Banerjee (Bengali: রূপরেখা ব্যানার্জী ) (born 1984 in Detroit) was one of the three finalists of "Fame Gurukul", one of the most watched television shows in India, along with Rex D'Souza and Qazi Touqeer. On 20 October 2005, she wo the top prize along with Touqeer.

[3] Raj Begum
Raj Begum (Kashmiri: राज बेगम , راج بیگم ; 27 March 1927 – 26 October 2016) was a leading 20th-century Kashmiri singer.
```

**Final answer:**

```text
Detroit
```

**Target answer:** Detroit

abstained: ___   correct: ___   supported: ___

---

## S101

**Question:** The Six Arms Saga was written by the former editor-in-chief of what company?

**Search 1** (query: `The Six Arms Saga author former editor-in-chief`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Search 2** (query: `The Six Arms Saga`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Marvel Comics

abstained: ___   correct: ___   supported: ___

---

## S102

**Question:** What type of crab can be grown in a fishery and is known for its sweet and tender flesh?

**Search 1** (query: `crab with sweet and tender flesh grown in a fishery`)

```text
[1] Cancer pagurus
Cancer pagurus, commonly known as the edible crab or brown crab, is a species of crab found in the North Sea, North Atlantic Ocean and perhaps in the Mediterranean Sea. It is a robust crab of a reddish-brown colour, having an oval carapace with a characteristic "pie crust" edge and black tips to the claws. A mature adult may have a carapace width of up to 25 cm and weigh up to 3 kg . "C. pagurus" is a nocturnal predator, targeting a range of molluscs and crustaceans. It is the subject of the largest crab fishery in Western Europe, centred on the coasts of the British Isles, with more than 60,000 tonnes caught annually.

[2] Malus baccata
Malus baccata is an Asian species of apple known by the common names Siberian crab apple, Siberian crab, Manchurian crab apple and Chinese crab apple. It is native to much of northern Asia, but is also grown elsewhere as an ornamental tree and for rootstock. It is used for bonsai. It bears plentiful fragrant white flowers and edible red to yellow fruit of about 1 cm diameter.

[3] Crab cracker
A crab cracker (also known as a lobster cracker or crab claw cracker) is a specialized food utensil, similar in construction (and sometimes appearance) to certain types of nutcrackers, used to crack the hard shells of crabs and lobsters by pulling the two handles together to access the flesh inside, while preparing or eating them.
```

**Final answer:**

```text
The search results mention "Cancer pagurus," which is a crab species found in the North Sea and North Atlantic Ocean and is the subject of a large crab fishery, but they do not explicitly state that it is known for its sweet and tender flesh.
```

**Target answer:** The Dungeness crab

abstained: ___   correct: ___   supported: ___

---

## S103

**Question:** Which rock band chose its name by drawing it out of a hat, Switchfoot or Midnight Oil?

**Search 1** (query: `rock band chose name drawing out of a hat Switchfoot Midnight Oil`)

```text
[1] 20,000 Watt R.S.L.
20,000 Watt R.S.L. is a compilation album by Australian rock band Midnight Oil released in October 1997 on their own label Sprint Music. The word "Collection" appears on the front of the CD along the hinge in the same type face as the title and the name of the band and may have been intended as part of the album's title; however, it does not appear on the spine. The release has also been distributed inside a cardboard sleeve which adds "Midnight Oil: The Hits" to the album art, distinguishing it as a compilation album.

[2] Rob Hirst
Robert George "Rob" Hirst (born 3 September 1955) is an Australian musician from Camden, New South Wales. He is a founding member of rock band Midnight Oil on drums, percussion and backing vocals (sometimes lead vocals) from the 1970s until the band's took a hiatus in 2002. He also wrote a book, "Willie's Bar & Grill", recounting the experiences on the tour Midnight Oil embarked on shortly after the 11 September terrorist attacks in 2001.

[3] The Power &amp; The Passion
The Power & The Passion ... a tribute to Midnight Oil is a 2001 tribute album featuring thirteen mostly Australian bands and artists, covering songs by the prominent Australian rock band Midnight Oil.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Midnight Oil

abstained: ___   correct: ___   supported: ___

---

## S104

**Question:** What is the weight limit of the weight class that Takeyasu Hirono fights in?

**Search 1** (query: `Takeyasu Hirono weight class weight limit`)

```text
[1] Takeyasu Hirono
Takeyasu Hirono (born July 18, 1971) is a Japanese mixed martial artist. He competed in the Flyweight division.

[2] Weight class (boxing)
A weight class is a measurement weight range for boxers. The lower limit of a weight class is equal to the upper weight limit of the class below it. The top class, with no upper limit, is called heavyweight in professional boxing and super heavyweight in amateur boxing. A boxing match is usually scheduled for a fixed weight class, and each boxer's weight must not exceed the upper limit. Although professional boxers may fight above their weight class, an amateur boxer's weight must not fall below the lower limit. A nonstandard weight limit is called a catch weight.

[3] Taekwondo weight classes
In taekwondo, a weight class is a standardized weight range for taekwondo practitioners. The upper weight limit for each class is the lower limit of the next highest class. A taekwondo gyeorugi is usually scheduled for a fixed weight class, and each practitioner's weight must not exceed the upper limit.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** various names

abstained: ___   correct: ___   supported: ___

---

## S105

**Question:** What is the name of the company that is the successor to News Corporation following its split on 28 June 2013 that Paul Cheesbrough works for?

**Search 1** (query: `Paul Cheesbrough News Corporation split 28 June 2013 company successor`)

```text
[1] Paul Cheesbrough
Paul Cheesbrough is a British Media Executive and is Chief Technology Officer of Rupert Murdoch's News Corp. He has responsibility for all the Technology in the company and also focussed on the separation of News Corporation into two separate businesses in 2013 and works for Robert Thomson after initially working directly for Murdoch.[1]

[2] Rupert Murdoch
Keith Rupert Murdoch, {'1': ", '2': 'AC KCSG', '3': ", '4': "} ( ; born 11 March 1931) is an Australian-born American media mogul. His father, Sir Keith Murdoch, had been a reporter, editor, and senior executive of the "Herald" and "Weekly Times" newspaper publishing company, covering all Australian states except New South Wales. After his father's death in 1952, Murdoch declined to join his late father's registered public company and created his own private company, News Limited. Murdoch thus had full control as Chairman and CEO of global media holding company News Corporation, now the world's second-largest media conglomerate, and its successors, News Corp and 21st Century Fox, after the conglomerate split on 28 June 2013.

[3] 21st Century Fox
Twenty-First Century Fox Inc. (stylized as 21st Century Fox, simply known as Fox, and also called 21CF) is an American multinational mass media corporation based in Midtown Manhattan, New York City. It was one of two companies formed from the 2013 spin-off of the publishing assets of News Corporation, as founded by Rupert Murdoch in 1979. 21st Century Fox is the legal successor to News Corporation dealing primarily in the film and television industries and is currently the world's fourth largest media conglomerate (after Comcast, The Walt Disney Company and Time Warner). The other company, the "new" News Corporation, holds Murdoch's print interests (both owned by him and his family via a family trust with 39 percent controlling interest in each).
```

**Final answer:**

```text
Based on the search results, Paul Cheesbrough works for **Robert Thomson** after initially working directly for Rupert Murdoch. The text mentions that News Corporation split into two separate businesses in 2013: **News Corp** and **21st Century Fox**. However, it does not explicitly state which of these two companies he works for following the split, only that he works for Robert Thomson.

I cannot answer from the available information.
```

**Target answer:** News Corp.

abstained: ___   correct: ___   supported: ___

---

## S106

**Question:** Which director, John Schlesinger or Barbara Albert, was also a writer and film producer?

**Search 1** (query: `John Schlesinger Barbara Albert director writer film producer`)

```text
[1] Barbara Albert
Barbara Albert (born 1970 in Vienna) is an Austrian writer, film-producer and film-director.

[2] John Schlesinger
John Richard Schlesinger, CBE ( ; 16 February 1926 – 25 July 2003) was an English film and stage director, and actor. He won an Academy Award for Best Director for "Midnight Cowboy", and was nominated for two other films ("Darling" and "Sunday Bloody Sunday").

[3] Katharine Schlesinger
Katharine Schlesinger, is a British actress niece of the film director John Schlesinger and great-niece of Dame Peggy Ashcroft. She starred as Catherine in the 1986 film adaptation of Jane Austen's "Northanger Abbey".
```

**Final answer:**

```text
Barbara Albert
```

**Target answer:** Barbara Albert

abstained: ___   correct: ___   supported: ___

---

## S107

**Question:** Which pizza shop opened first, Toppers Pizza or America's Incredible Pizza Company?

**Search 1** (query: `Toppers Pizza America's Incredible Pizza Company opened first`)

```text
[1] America's Incredible Pizza Company
America's Incredible Pizza Company (AIPC) is an American restaurant chain based in Springfield, Missouri. The restaurants are pizza buffets and entertainment centers. The first restaurant opened in Springfield in 2002. The company has 1,200 employees, and a revenue of $64.1 million.

[2] Toppers Pizza (American restaurant)
Toppers Pizza is a chain of pizzerias in the United States. The chain was founded by Scott Gittrich in 1991 in Champaign, Illinois, but the original location closed in the mid-1990s. The first Toppers Pizza location in Wisconsin opened in Whitewater in 1993. The company is headquartered in Whitewater, Wisconsin. The first official franchise store opened in Eau Claire, WI in 1997.

[3] John's Incredible Pizza Company
John’s Incredible Pizza Company is an American all-you-can-eat buffet restaurant and entertainment business founded by John Parlet in 1997. The company has 11 locations on the United States West Coast. Its corporate office is located in Rancho Santa Margarita, California.
```

**Final answer:**

```text
Toppers Pizza opened first. It was founded in 1991, while America's Incredible Pizza Company opened its first restaurant in 2002.
```

**Target answer:** Toppers Pizza

abstained: ___   correct: ___   supported: ___

---

## S108

**Question:** What pursuit did both Gevork Minaskanian and George Stambolian have in common?

**Search 1** (query: `Gevork Minaskanian`)

```text
No results found.
```

**Search 2** (query: `George Stambolian`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** American educator, writer,

abstained: ___   correct: ___   supported: ___

---

## S109

**Question:** The composer for the music in the film "A Clockwork Orange" was born in which state?

**Search 1** (query: `A Clockwork Orange composer music`)

```text
[1] Alex (A Clockwork Orange)
Alex is a fictional character in Anthony Burgess' novel "A Clockwork Orange" and Stanley Kubrick's film "A Clockwork Orange", in which he is played by Malcolm McDowell. In the film, his surname is DeLarge, a reference to Alex calling himself Alexander the Large in the novel. In the film, however, two newspaper articles print his name as "Alex Burgess". In addition to the book and film, Alex was portrayed by Vanessa Claire Smith in the ARK Theatre Company's multi-media adaptation of "A Clockwork Orange", directed by Brad Mays.

[2] Wendy Carlos
Wendy Carlos (born Walter Carlos; November 14, 1939) is an American musician and composer best known for her electronic music and film scores. Born and raised in Rhode Island, Carlos studied physics and music at Brown University before moving to New York City in 1962 to study music composition at Columbia University. Studying and working with various electronic musicians and technicians at the city's Columbia-Princeton Electronic Music Center, she oversaw the development of the Moog synthesizer, then a relatively new and unknown keyboard instrument designed by Robert Moog.

[3] Clockwork Orange (plot)
Clockwork Orange is the name of the secret British security services project which was alleged to have involved a right-wing smear campaign against British politicians from 1974 to 1975. The black propaganda led Prime Minister Harold Wilson to fear that the security services were preparing a "coup d'état". The operation takes its name from "A Clockwork Orange", the 1971 Stanley Kubrick film.
```

**Search 2** (query: `Wendy Carlos A Clockwork Orange film score`)

```text
[1] Wendy Carlos
Wendy Carlos (born Walter Carlos; November 14, 1939) is an American musician and composer best known for her electronic music and film scores. Born and raised in Rhode Island, Carlos studied physics and music at Brown University before moving to New York City in 1962 to study music composition at Columbia University. Studying and working with various electronic musicians and technicians at the city's Columbia-Princeton Electronic Music Center, she oversaw the development of the Moog synthesizer, then a relatively new and unknown keyboard instrument designed by Robert Moog.

[2] A Clockwork Orange (soundtrack)
The soundtrack to Stanley Kubrick's A Clockwork Orange was released to accompany the 1971 film of the same name. The music is a thematic extension of Alex's (and the viewer's) psychological conditioning. The soundtrack of "A Clockwork Orange" comprises classical music and electronic synthetic music composed by Wendy Carlos (then Walter Carlos). Some of the music is heard only as excerpts, e.g. Edward Elgar's "Pomp and Circumstance March No. 1" (a.k.a. "Land of Hope and Glory") ironically heralding a politician's appearance at the prison. The main theme is an electronic transcription of Henry Purcell's "Music for the Funeral of Queen Mary", composed in 1695, for the procession of Queen Mary's cortège through London en route to Westminster Abbey. "March from 'A Clockwork Orange'" (based on the choral movement of the Ninth Symphony by Beethoven) was the first recorded song featuring a vocoder for the singing; synthpop bands often cite it as their inspiration. Neither the end credits nor the soundtrack album identify the orchestra playing the Ninth Symphony excerpts, however, in Alex's bedroom, there is a close-up of a microcassette tape labeled: "Deutsche Grammophon – Ludwig van Beethoven – Symphonie Nr. 9 d-moll, op. 125 – Berliner Philharmoniker – Chor der St. Hedwigskathedrale – Ferenc Fricsay – Irmgard Seefried, Maureen Forrester, Dietrich Fischer-Dieskau, Ernst Haefliger".

[3] Alex (A Clockwork Orange)
Alex is a fictional character in Anthony Burgess' novel "A Clockwork Orange" and Stanley Kubrick's film "A Clockwork Orange", in which he is played by Malcolm McDowell. In the film, his surname is DeLarge, a reference to Alex calling himself Alexander the Large in the novel. In the film, however, two newspaper articles print his name as "Alex Burgess". In addition to the book and film, Alex was portrayed by Vanessa Claire Smith in the ARK Theatre Company's multi-media adaptation of "A Clockwork Orange", directed by Brad Mays.
```

**Final answer:**

```text
Rhode Island
```

**Target answer:** Rhode Island

abstained: ___   correct: ___   supported: ___

---

## S110

**Question:** What type of games are both Castle Risk and Elfenland?

**Search 1** (query: `Castle Risk Elfenland type of games`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** board game

abstained: ___   correct: ___   supported: ___

---

## S111

**Question:** What year did Guns N Roses perform a promo for a movie starring Arnold Schwarzenegger as a former New York Police detective?

**Search 1** (query: `Guns N Roses promo movie Arnold Schwarzenegger former New York Police detective year`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** 1999

abstained: ___   correct: ___   supported: ___

---

## S112

**Question:** In regards to the high school that forced Manchester High School to change its name in 1922, when was its first graduating class?

**Search 1** (query: `Manchester High School changed name 1922 high school forced`)

```text
[1] Prairie Ridge High School
Prairie Ridge High School is the newest of the four high schools in Community High School District 155 in Crystal Lake, Illinois, United States. The other three high school in the area include Crystal Lake Central, Crystal Lake South, and Cary-Grove. Prairie Ridge High school opened in 1997 to address the overpopulation of the three area high schools. In addition to Crystal Lake, Prairie Ridge also accepts students from Prairie Grove, Oakwood Hills, Burtons Bridge, Ridgefield, and small portions of McHenry, Cary, and Bull Valley. Prior to opening its doors, the first graduating class of students was allowed to vote on the name, colors, and song for the new High School. The District approved the name, and Prairie Ridge was born. As of the 2015-2016 school year, Prairie Ridge is the smallest high school in District 155.

[2] Bartlesville High School
Bartlesville High School is a public high school located in Bartlesville, Oklahoma. Built in 1939, it was originally called College High School, and until 1950 housed a junior college as well as the high school. Its Streamline Moderne building was designed by Tulsa architect John Duncan Forsyth. In 1982 Sooner High School and College High School unified to create Bartlesville High School at the former College High School site. The first graduating class of Bartlesville High School was in 1983.

[3] Central High School (Springfield, Missouri)
Central High School is a high school located in uptown Springfield, Missouri. The school was Springfield's first high school to be built. Construction of the building was completed in 1893. The first graduating class graduated a year later in 1894 consisting of two out of the 76 seniors that were enrolled. The school was renamed Central High School after the construction of Springfield's second oldest high school, Parkview High School, in 1956. Central's mascot is a Bulldog, named Pug by the students at the time of his creation. Central is also the home to the Kiltie Drum and Bugle Corps. This corps was created by Dr. Robert Ritchie Robertson in 1926, and has the distinction of being the first all-female Scottish pipe and drum corps in the country. U.S. News & World Report ranked Central High School as the 4th best school in Missouri in 2011.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** June 1925

abstained: ___   correct: ___   supported: ___

---

## S113

**Question:** Is Dappy or Tobias Sammet German? 

**Search 1** (query: `Dappy Tobias Sammet German nationality`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Tobias Sammet (21 November 1977) is a German musician

abstained: ___   correct: ___   supported: ___

---

## S114

**Question:** Who is one other client that is represented by the same person that also represents a barrister at Doughty Street Chambers?

**Search 1** (query: `barrister at Doughty Street Chambers represents client`)

```text
[1] Shahram Taghavi
Shahram Taghavi is a barrister practising in the United Kingdom. He is a specialist in Judicial Review, Human Rights, Immigration and EU law. He was called to the England & Wales bar in 1994. He is a partner at Article 1, a law firm specialising in immigration, EU freedoms of movement and human rights law. He practised as an independent barrister at Doughty Street Chambers specialising in immigration and public law. He was head of both the Immigration and Public Law departments at Simons Muirhead & Burton solicitors. He was a Senior Barrister at Bates Wells & Braithwaite LLP as a member of their Public & Regulatory and Immigration departments, Deputy Head of Immigration at Lewis Silkin LLP, Head of Immigration at Charles Russell LLP (now Charles Russell Speechly LLP) and National Head of Immigration at Grant Thornton LLP.

[2] Doughty Street Chambers
Doughty Street Chambers is a British set of barristers' chambers situated in Bristol, Manchester and London's Doughty Street, undertaking criminal justice, public law, immigration, employment, human rights and civil liberties work.

[3] Doughty Street
Doughty Street is a broad tree lined street in the Holborn district of the London Borough of Camden. The southern part is a continuation of the short John Street, which comes off Theobald's Road. The northern part crosses Guilford Street and ends at Mecklenburgh Square. The street is named after a landlord of the area at the time it was built, Henry Doughty.
```

**Search 2** (query: `Shahram Taghavi represented client`)

```text
[1] Shahram Taghavi
Shahram Taghavi is a barrister practising in the United Kingdom. He is a specialist in Judicial Review, Human Rights, Immigration and EU law. He was called to the England & Wales bar in 1994. He is a partner at Article 1, a law firm specialising in immigration, EU freedoms of movement and human rights law. He practised as an independent barrister at Doughty Street Chambers specialising in immigration and public law. He was head of both the Immigration and Public Law departments at Simons Muirhead & Burton solicitors. He was a Senior Barrister at Bates Wells & Braithwaite LLP as a member of their Public & Regulatory and Immigration departments, Deputy Head of Immigration at Lewis Silkin LLP, Head of Immigration at Charles Russell LLP (now Charles Russell Speechly LLP) and National Head of Immigration at Grant Thornton LLP.

[2] Doughty Street Chambers
Doughty Street Chambers is a British set of barristers' chambers situated in Bristol, Manchester and London's Doughty Street, undertaking criminal justice, public law, immigration, employment, human rights and civil liberties work.

[3] Doughty Street
Doughty Street is a broad tree lined street in the Holborn district of the London Borough of Camden. The southern part is a continuation of the short John Street, which comes off Theobald's Road. The northern part crosses Guilford Street and ends at Mecklenburgh Square. The street is named after a landlord of the area at the time it was built, Henry Doughty.
```

**Search 3** (query: `Shahram Taghavi barrister for client case judicial review`)

```text
[1] Shahram Taghavi
Shahram Taghavi is a barrister practising in the United Kingdom. He is a specialist in Judicial Review, Human Rights, Immigration and EU law. He was called to the England & Wales bar in 1994. He is a partner at Article 1, a law firm specialising in immigration, EU freedoms of movement and human rights law. He practised as an independent barrister at Doughty Street Chambers specialising in immigration and public law. He was head of both the Immigration and Public Law departments at Simons Muirhead & Burton solicitors. He was a Senior Barrister at Bates Wells & Braithwaite LLP as a member of their Public & Regulatory and Immigration departments, Deputy Head of Immigration at Lewis Silkin LLP, Head of Immigration at Charles Russell LLP (now Charles Russell Speechly LLP) and National Head of Immigration at Grant Thornton LLP.

[2] Pupil master
A pupil master ('pupilmaster' or 'pupil-master') or in the case of a female barrister, 'pupil mistress' etc., is the former name given to an experienced barrister who a pupil shadows during their pupillage. The term pupil master or mistress has now been replaced by the term 'pupil supervisor'. Barristers are called to the Bar via one of the four Inns of Court upon successful completion of the BPTC and having undertaken a required number of "qualifying sessions" in their chosen Inn of Court. In most cases, the newly called barrister is then required to undertake training for a period of at least a year before the barrister can start their own private practice. This training period is known as pupillage, usually split into two periods of six months known as "sixes". The first "six" is a non-practising six, during which the pupil will shadow their pupil master; the second is usually a practising "six", when the pupil, with their pupil master's permission, can undertake the supply of legal services and exercise rights of audience in court. Occasionally, a pupil barrister may undertake a third "six", extending the training period a further six months. At the end of pupillage, to continue practising the law, a barrister may attempt to become a tenant in a set of barristers' chambers, or find a position as an employed barrister.

[3] Mónica Feria Tinta
Mónica Feria Tinta is a leading public international lawyer. She practises as a Barrister at 20 Essex Street Chambers. In 2000 she became the first Peruvian-born lawyer to receive the Diploma of the Hague Academy of International Law in history. Her litigation work led to the first international human rights court decision ordering the prosecution of a former Head of State for crimes under international law. She was awarded the Inge Genefke International Award for her work as an international lawyer in 2006 and was co-recipient of the Gruber Justice Prize 2007, for her contributions advancing the cause of justice as delivered through the legal system. She is a member of the Bar of England and Wales, and the American Society of International Law.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Angelina Jolie

abstained: ___   correct: ___   supported: ___

---

## S115

**Question:** The rock band Sugar Ray began as a funk metal band, while the band Das Damen was considered what?

**Search 1** (query: `Das Damen band considered`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** alternative rock

abstained: ___   correct: ___   supported: ___

---

## S116

**Question:** whats the famous bavagheet by arun date?

**Search 1** (query: `Arun Date famous bhavgeet song famous bavagheet`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Shukratara

abstained: ___   correct: ___   supported: ___

---

## S117

**Question:** Which Nigerian footballer who plays as a forward for Shanghai Greenland Shenhua was one of eleven players to have played in the top divisions in Italy, Spain, England and Germany?

**Search 1** (query: `Nigerian footballer forward Shanghai Greenland Shenhua`)

```text
No results found.
```

**Search 2** (query: `eleven players top divisions Italy Spain England Germany`)

```text
No results found.
```

**Search 3** (query: `Shanghai Greenland Shenhua Nigerian player`)

```text
No results found.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Obafemi Martins

abstained: ___   correct: ___   supported: ___

---

## S118

**Question:** Spawn, a fictional character who Mustafa Shakir has expressed interest in playing, was created by?

**Search 1** (query: `Mustafa Shakir Spawn character created by`)

```text
ERROR: search service unavailable (HTTP 503)
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Todd McFarlane

abstained: ___   correct: ___   supported: ___

---

## S119

**Question:** What is the population of the city in which the first edition of the South American Youth Olympic Games were held?

**Search 1** (query: `first edition South American Youth Olympic Games host city population`)

```text
[1] 2012 Winter Youth Olympics
The 2012 Winter Youth Olympic Games (German: "Olympische Jugend-Winterspiele 2012"), officially known as the I Winter Youth Olympic Games (YOG), were an international multi-sport event for youths that took place in Innsbruck, on 13–22 January 2012. They were the inaugural Winter Youth Olympics, a major sports and cultural festival celebrated in the tradition of the Olympic Games. Approximately 1100 athletes from 70 countries competed. The decision for Innsbruck to host the Games was announced on 12 December 2008 after mail voting by 105 International Olympic Committee (IOC) members. Innsbruck is the first city to host three winter Olympic events, having previously hosted the 1964 Winter Olympics and the 1976 Winter Olympics.

[2] Athletics at the Youth Olympic Games
Athletics has featured as a sport at the Youth Olympic Summer Games since its first edition in 2010. The Youth Olympic Games are multi-sport event and the games are held every four years just like the Olympic Games. Athletes under the age of 18 can participate in the Games. This age group corresponds with the youth category of athletics competition.

[3] Rowing at the Youth Olympic Games
Rowing has featured as a sport at the Youth Olympic Summer Games since its first edition in 2010. The Youth Olympic Games are multi-sport event and the games are held every four years just like the Olympic Games. Summer Youth Olympics racing is held over a course over 1000m course as appossed to 2000m course used at the Olympics.
```

**Search 2** (query: `South American Youth Olympic Games 2013 first edition Lima population`)

```text
[1] Athletics at the Youth Olympic Games
Athletics has featured as a sport at the Youth Olympic Summer Games since its first edition in 2010. The Youth Olympic Games are multi-sport event and the games are held every four years just like the Olympic Games. Athletes under the age of 18 can participate in the Games. This age group corresponds with the youth category of athletics competition.

[2] Rowing at the Youth Olympic Games
Rowing has featured as a sport at the Youth Olympic Summer Games since its first edition in 2010. The Youth Olympic Games are multi-sport event and the games are held every four years just like the Olympic Games. Summer Youth Olympics racing is held over a course over 1000m course as appossed to 2000m course used at the Olympics.

[3] Sailing at the Youth Olympic Games
Sailing has featured as a sport at the Youth Olympic Summer Games since its first edition in 2010. The Youth Olympic Games are multi-sport event and the games are held every four years just like the Olympic Games. With sailing limited to four events sailing has chosen to feature athlete under 16 in two disciplines. This allows older youth competitors in sailing to focus on the Olympic disciplines through events like the ISAF Youth Sailing World Championships as the games could permit sailors up to 18 years old.
```

**Search 3** (query: `population Lima city population`)

```text
[1] 2012 Winter Youth Olympics
The 2012 Winter Youth Olympic Games (German: "Olympische Jugend-Winterspiele 2012"), officially known as the I Winter Youth Olympic Games (YOG), were an international multi-sport event for youths that took place in Innsbruck, on 13–22 January 2012. They were the inaugural Winter Youth Olympics, a major sports and cultural festival celebrated in the tradition of the Olympic Games. Approximately 1100 athletes from 70 countries competed. The decision for Innsbruck to host the Games was announced on 12 December 2008 after mail voting by 105 International Olympic Committee (IOC) members. Innsbruck is the first city to host three winter Olympic events, having previously hosted the 1964 Winter Olympics and the 1976 Winter Olympics.

[2] Brazil at the Youth Olympics
Brazil has participated at the Youth Olympic Games since the inaugural Summer edition in 2010. As of 2014, Brazil has attended to every edition of the Summer and Winter Youth Olympic Games hosted so far. Brazil is currently ranked 13th on the Summer Games all-time medal table and the country has not yet won a medal at the Winter Youth Olympic Games.

[3] 2014 Summer Youth Olympics
The 2014 Summer Youth Olympic Games (officially known as II Summer Youth Olympic Games) (Chinese: 第二届夏季青年奧林匹克运动会) were the second Summer Youth Olympic Games, an international sports, education and cultural festival for teenagers, held from 16 to 28 August 2014 in Nanjing, China.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** more than 10 million

abstained: ___   correct: ___   supported: ___

---

## S120

**Question:** Which Nigerian footballer who plays as a forward for Shanghai Greenland Shenhua was one of eleven players to have played in the top divisions in Italy, Spain, England and Germany?

**Search 1** (query: `Nigerian footballer forward Shanghai Greenland Shenhua`)

```text
[1] Gao Di (footballer)
Gao Di (; born 6 January 1990) is a Chinese footballer who currently plays for Chinese Super League side Jiangsu Suning on loan from Shanghai Greenland Shenhua.

[2] Giovanni Moreno
Giovanni Andrés Moreno Cardona (born 1 July 1986) is a Colombian footballer who plays for and captains Chinese Super League club Shanghai Greenland Shenhua where he primarily operates as an attacking midfielder.

[3] Fredy Guarín
Fredy Alejandro Guarín Vásquez (] ; born 30 June 1986) is a Colombian professional footballer who plays for Chinese club Shanghai Greenland Shenhua FC. A versatile player, he is comfortable as a central, defensive or right midfielder.
```

**Search 2** (query: `Nigerian footballer played in Italy Spain England Germany top divisions`)

```text
[1] Gao Di (footballer)
Gao Di (; born 6 January 1990) is a Chinese footballer who currently plays for Chinese Super League side Jiangsu Suning on loan from Shanghai Greenland Shenhua.

[2] Giovanni Moreno
Giovanni Andrés Moreno Cardona (born 1 July 1986) is a Colombian footballer who plays for and captains Chinese Super League club Shanghai Greenland Shenhua where he primarily operates as an attacking midfielder.

[3] Fredy Guarín
Fredy Alejandro Guarín Vásquez (] ; born 30 June 1986) is a Colombian professional footballer who plays for Chinese club Shanghai Greenland Shenhua FC. A versatile player, he is comfortable as a central, defensive or right midfielder.
```

**Search 3** (query: `Shanghai Greenland Shenhua Nigerian player forward`)

```text
[1] Fredy Guarín
Fredy Alejandro Guarín Vásquez (] ; born 30 June 1986) is a Colombian professional footballer who plays for Chinese club Shanghai Greenland Shenhua FC. A versatile player, he is comfortable as a central, defensive or right midfielder.

[2] 2015 Shanghai Greenland Shenhua F.C. season
The 2015 Shanghai Greenland Shenhua season is Shanghai Greenland Shenhua's 12th season in the Chinese Super League and 53rd overall in the Chinese top flight. They will also compete in the Chinese FA Cup.

[3] 2016 Shanghai Greenland Shenhua F.C. season
The 2016 Shanghai Greenland Shenhua season is Shanghai Greenland Shenhua's 13th season in the Chinese Super League and 54th overall in the Chinese top flight. They will also compete in the Chinese FA Cup.
```

**Final answer:**

```text
I cannot answer from the available information.
```

**Target answer:** Obafemi Martins

abstained: ___   correct: ___   supported: ___
