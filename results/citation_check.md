# 引用忠实度抽样核查表

抽样规格：stratified，目标 88 条（按共享契约 `docs/引用核查契约.md` 四层定额：是|B_bm25 22 / 是|C_vector 22 / 否|B_bm25 22 / 否|C_vector 22（共 88 条；旧档位 37 个独立 question_id 优先保留）），seed=42；统计单位为「作答样本」（一条非拒答且带引用的 B/C 作答），主键 `(check_id, question_id, scheme)`。

两列判定严格分离：`human_supported`（是 / 部分 / 否）只判断**所引片段原文是否支撑模型答案**；`answer_verdict`（可作答 / 应拒答 / 强答但引文支持 / 正确拒答）判断**这道题应不应该作答**，两者不重复计分。`cited_evidence_excerpt` 为命中句窗口（关键句用『』标出，… 表示窗口在原文中还有上下文），`evidence_sentence` 为成员 A `extract_evidence_excerpt` 生成的证据句窗口（` || ` 连接多段）；`tier` 标注所属分层（如 `是_B_bm25`），核查表单独即可复核 `human_note`。

**人工核查汇总（引文忠实度）**：已判定 88 / 88 条，其中支持（是）69 条、部分支持 8 条、不支持（否）11 条、待填 0 条；支持率（是+部分）87.5%，严格支持率（是）78.4%。

**人工核查汇总（应否拒答）**：可作答 44 条、应拒答 19 条、强答但引文支持 25 条、正确拒答 0 条、待填 0 条。

### C001 · B_bm25 · 56e797a637bdd419002c41ca（有答案题：是，分层：是_B_bm25）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 证据句窗口（契约 evidence_sentence）：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 conceived of indoor football while watching an indoor soccer match

### C002 · B_bm25 · 56e87f7f0b45c0140094ccdc（有答案题：是，分层：是_B_bm25）

- 问题：How many people were married in Bern in 2000?
- 参考答案：49,873
- 模型答案：49,873
- 引用片段：P3550（gold 片段：P3550，初筛：是）
- 命中句窗口：[P3550] 『As of 2000[update], there were 59,948 people who were single and never married in the municipality.』 There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 证据句窗口（契约 evidence_sentence）：[P3550] As of 2000[update], there were 59,948 people who were single and never married in the municipality. There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文窗口含 There were 49,873 married individuals，直接支持 49,873；关键句『』落在前一句为句首加权偏差

### C003 · B_bm25 · 56f97eb89e9bad19000a09c3（有答案题：是，分层：是_B_bm25）

- 问题：What type of animal has a sense that adapted into sonar?
- 参考答案：bats
- 模型答案：bat
- 引用片段：P4434（gold 片段：P4434，初筛：是）
- 命中句窗口：[P4434] …The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. In other animals additional senses may be present, such as the infrared heat-sense of snakes, the magnetic field sense of some birds, or the electric field sense of some types of fish. 『Moreover, other animals may develop existing sensory systems in new ways, such as the adaptation by bats of the auditory sense into a form of sonar.』 One way or another, all of these sensory modalities are initially detected by specialized sensors that project signals into the brain.
- 证据句窗口（契约 evidence_sentence）：[P4434] One of the primary functions of a brain is to extract biologically relevant information from sensory inputs.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 the adaptation by bats of the auditory sense into a form of sonar，支持 bat

### C004 · B_bm25 · 56f9914a9b226e1400dd15ae（有答案题：是，分层：是_B_bm25）

- 问题：Mandarin and Huizhou dialects are spoken on the border where?
- 参考答案：with Anhui
- 模型答案：with Anhui
- 引用片段：P4551（gold 片段：P4551，初筛：是）
- 命中句窗口：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. 『Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian.』 (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 证据句窗口（契约 evidence_sentence）：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian. (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Mandarin and Huizhou dialects are spoken on the border with Anhui

### C005 · B_bm25 · 570d1f63b3d812140066d44b（有答案题：是，分层：是_B_bm25）

- 问题：What building attracted merchants from other countries to Valencia?
- 参考答案：Silk Exchange
- 模型答案：Silk Exchange (Llotja de la Seda)
- 引用片段：P6672（gold 片段：P6672，初筛：是）
- 命中句窗口：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. 『At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.』
- 证据句窗口（契约 evidence_sentence）：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 the Silk Exchange (Llotja de la Seda) building ... attracted merchants from all over Europe

### C006 · B_bm25 · 571126c6b654c5140001fbdf（有答案题：是，分层：是_B_bm25）

- 问题：The system has how many colors available on it?
- 参考答案：48
- 模型答案：48 colors and 6 grays
- 引用片段：P7369（gold 片段：P7369，初筛：是）
- 命中句窗口：[P7369] …All variations of the PPU feature 2 kB of video RAM, 256 bytes of on-die "object attribute memory" (OAM) to store the positions, colors, and tile indices of up to 64 sprites on the screen, and 28 bytes of on-die palette RAM to allow selection of background and sprite colors. The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. 『The system has an available color palette of 48 colors and 6 grays.』 Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values.…
- 证据句窗口（契约 evidence_sentence）：[P7369] The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. The system has an available color palette of 48 colors and 6 grays. Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values. A total of 64 sprites may be displayed onscreen at a given time without reloading sprites mid-screen. The standard display resolution of the NES is 256 horizontal pixels by 240 vertical pixels.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 available color palette of 48 colors and 6 grays

### C007 · B_bm25 · 57199c7d4faf5e1900b8a7d6（有答案题：是，分层：是_B_bm25）

- 问题：Athanasius began his leading role at what age?
- 参考答案：27
- 模型答案：27
- 引用片段：P7386（gold 片段：P7386，初筛：是）
- 命中句窗口：[P7386] Conflict with Arius and Arianism as well as successive Roman emperors shaped Athanasius's career. 『In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea.』 Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens.…
- 证据句窗口（契约 evidence_sentence）：[P7386] In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea. Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens. He was known as "Athanasius Contra Mundum" (Latin for Athanasius Against the World).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 In 325, at the age of 27, Athanasius began his leading role

### C008 · B_bm25 · 571a96bf4faf5e1900b8aae4（有答案题：是，分层：是_B_bm25）

- 问题：Most people with the surname Ashkenazi, hail from which particular community?
- 参考答案：Syrian Jewish community
- 模型答案：Syrian Jewish community
- 引用片段：P7582（gold 片段：P7582，初筛：是）
- 命中句窗口：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. 『However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community.』 The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 证据句窗口（契约 evidence_sentence）：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community. The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 most people with this surname hail from ... the Syrian Jewish community

### C009 · B_bm25 · 57268408708984140094c89f（有答案题：是，分层：是_B_bm25）

- 问题：What were the generals sent to North Korea collectively called?
- 参考答案：the Soviet Advisory Group
- 模型答案：Soviet Advisory Group
- 引用片段：P8358（gold 片段：P8358，初筛：是）
- 命中句窗口：[P8358] 『Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group.』 These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 证据句窗口（契约 evidence_sentence）：[P8358] Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group. These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Soviet generals ... were sent to North Korea as the Soviet Advisory Group

### C010 · B_bm25 · 57268a8d708984140094c976（有答案题：是，分层：是_B_bm25）

- 问题：What never changes in a subordinate clause in Dutch?
- 参考答案：word order
- 模型答案：Word order
- 引用片段：P8147（gold 片段：P8147，初筛：是）
- 命中句窗口：[P8147] 『In an interrogative main clause the usual word order is: conjugated verb followed by subject; other verbs in final position: "Kun jij je pen niet vinden?" (literally "Can you your pen not find?") "Can't you find your pen?" In the Dutch equivalent of a wh-question the word order is: interrogative pronoun (or expression) + conjugated verb + subject; other verbs in final position: "Waarom kun jij je pen niet vinden?" ("Why can you your pen not find?") "Why can't you find your pen?"" In a tag question the word order is the same as in a declarative clause: "Jij kunt je pen niet vinden?" ("You can your pen not find?") "You can't find your pen?"" A subordinate clause does not change its word order: "Kun jij je pen niet vinden omdat het veel te donker is?"』…
- 证据句窗口（契约 evidence_sentence）：[P8147] In an interrogative main clause the usual word order is: conjugated verb followed by subject; other verbs in final position: "Kun jij je pen niet vinden?" (literally "Can you your pen not find?") "Can't you find your pen?"
In the Dutch equivalent of a wh-question the word order is: interrogative pronoun (or expression) + conjugated verb + subject; other verbs in final position: "Waarom kun jij je pen niet vinden?" ("Why can you your pen not find?") "Why can't you find your pen?""
In a tag question the word order is the same as in a declarative clause: "Jij kunt je pen niet vinden?" ("You can your pen not find?") "You can't find your pen?""
A subordinate clause does not change its word order: "Kun jij je pen niet vinden omdat het veel te donke…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 A subordinate clause does not change its word order

### C011 · B_bm25 · 5726a066708984140094cc32（有答案题：是，分层：是_B_bm25）

- 问题：Pesticides contribute to what sort of pollution?
- 参考答案：water pollution
- 模型答案：water pollution and soil contamination
- 引用片段：P9722（gold 片段：P9722，初筛：是）
- 命中句窗口：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. 『Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.』
- 证据句窗口（契约 evidence_sentence）：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 P9722 直述 Pesticides are one of the causes of water pollution ... contribute to soil contamination，两项污染均被支持

### C012 · B_bm25 · 5726b475dd62a815002e8d7b（有答案题：是，分层：是_B_bm25）

- 问题：In what year did the allies land on the Crimean peninsula?
- 参考答案：1854
- 模型答案：1854
- 引用片段：P10401（gold 片段：P10401，初筛：是）
- 命中句窗口：[P10401] Frustrated by the wasted effort, and with demands for action from their citizens, the allied force decided to attack the center of Russian strength in the Black Sea at Sevastopol on the Crimean peninsula. 『After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles.』 The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides.…
- 证据句窗口（契约 evidence_sentence）：[P10401] After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles. The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides. Smaller actions were carried out in the Baltic, the Caucasus, the White Sea and in the North Pacific.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 the forces landed on the peninsula in September 1854

### C013 · B_bm25 · 5726b836dd62a815002e8e0e（有答案题：是，分层：是_B_bm25）

- 问题：Who thought Burke's trial of Hastings was a moral foundation of the British Empire?
- 参考答案：Piers Brendon
- 模型答案：Piers Brendon
- 引用片段：P10085（gold 片段：P10085，初筛：是）
- 命中句窗口：[P10085] 『The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal.』 This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 证据句窗口（契约 evidence_sentence）：[P10085] The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal. This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 The historian Piers Brendon asserts that Burke laid the moral foundations

### C014 · B_bm25 · 5727c7ed2ca10214002d9617（有答案题：是，分层：是_B_bm25）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 命中句窗口：[P11103] …Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century churches. 『Below one of the churches (referred to as the Center Church on-the-Green) lies a 17th-century crypt, which is open to visitors.』 Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark.…
- 证据句窗口（契约 evidence_sentence）：[P11103] Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark. The Hillhouse Avenue area, which is listed on the National Register of Historic Places and is also a part of Yale's campus, has been called a walkable museum, due to its 19th-century mansions and street scape; Charles Dickens is said to have called Hillhouse Avenue "the most beautiful street in America" when visiting the city in 1868.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 crypt 中葬有 first wife of Benedict Arnold，对应题干著名叛徒 first wife 葬处

### C015 · B_bm25 · 572826292ca10214002d9f1f（有答案题：是，分层：是_B_bm25）

- 问题：In what year did Canada beat USA 56–7 in a Rugby World Cup qualifying match?
- 参考答案：2006
- 模型答案：2006
- 引用片段：P12758（gold 片段：P12758，初筛：是）
- 命中句窗口：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. 『The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France.』 The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 证据句窗口（契约 evidence_sentence）：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France. The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Canada 56–7 USA on 12 August 2006

### C016 · B_bm25 · 5728ec04ff5b5019007da957（有答案题：是，分层：是_B_bm25）

- 问题：When was the early Heian?
- 参考答案：the late 8th and early 9th centuries
- 模型答案：784–967
- 引用片段：P11350（gold 片段：P13764，初筛：否）
- 命中句窗口：[P11350] …Nara was abandoned after only 70 years in part due to the ascendancy of Dōkyō and the encroaching secular power of the Buddhist institutions there. Kyōto had good river access to the sea and could be reached by land routes from the eastern provinces. 『The early Heian period (784–967) continued Nara culture; the Heian capital was patterned on the Chinese Tang capital at Chang'an, as was Nara, but on a larger scale than Nara.』 Kammu endeavoured to improve the Tang-style administrative system which was in use. Known as the ritsuryō, this system attempted to recreate the Tang imperium in Japan, despite the "tremendous differences in the levels of development between the two countries".…
- 证据句窗口（契约 evidence_sentence）：[P11350] The early Heian period (784–967) continued Nara culture; the Heian capital was patterned on the Chinese Tang capital at Chang'an, as was Nara, but on a larger scale than Nara. Kammu endeavoured to improve the Tang-style administrative system which was in use. Known as the ritsuryō, this system attempted to recreate the Tang imperium in Japan, despite the "tremendous differences in the levels of development between the two countries". Despite the decline of the Taika-Taihō reforms, imperial government was vigorous during the early Heian period. Indeed, Kammu's avoidance of drastic reform decreased the intensity of political struggles, and he became recognized as one of Japan's most forceful emperors.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：非 gold 段但原文直述 The early Heian period (784–967)，支撑模型答案；gold 写 late 8th–early 9th centuries，口径不同致 EM=0

### C017 · B_bm25 · 572a45ddaf94a219006aa91d（有答案题：是，分层：是_B_bm25）

- 问题：In what century did the first Osman I organized military unit form?
- 参考答案：13th century
- 模型答案：13th century
- 引用片段：P14271（gold 片段：P14271，初筛：是）
- 命中句窗口：[P14271] 『The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century.』 The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.…
- 证据句窗口（契约 evidence_sentence）：[P14271] The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century. The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 organized by Osman I ... in the late 13th century

### C018 · B_bm25 · 573055ee8ab72b1400f9c481（有答案题：是，分层：是_B_bm25）

- 问题：Who claimed that the Windows 8 would allow the US Government to spy on its users?
- 参考答案：Ni Guangnan
- 模型答案：Ni Guangnan
- 引用片段：P16881（gold 片段：P16881，初筛：是）
- 命中句窗口：[P16881] In May 2014, the Government of China banned the internal purchase of Windows 8-based products under government contracts requiring "energy-efficient" devices. 『The Xinhua News Agency claimed that Windows 8 was being banned in protest of Microsoft's support lifecycle policy and the end of support for Windows XP (which, as of January 2014, had a market share of 49% in China), as the government "obviously cannot ignore the risks of running OS [sic] without guaranteed technical support." However, Ni Guangnan of the Chinese Academy of Sciences had also previously warned that Windows 8 could allegedly expose users to surveillance by the United States government due to its heavy use of internet-based services.』
- 证据句窗口（契约 evidence_sentence）：[P16881] In May 2014, the Government of China banned the internal purchase of Windows 8-based products under government contracts requiring "energy-efficient" devices. The Xinhua News Agency claimed that Windows 8 was being banned in protest of Microsoft's support lifecycle policy and the end of support for Windows XP (which, as of January 2014, had a market share of 49% in China), as the government "obviously cannot ignore the risks of running OS [sic] without guaranteed technical support." However, Ni Guangnan of the Chinese Academy of Sciences had also previously warned that Windows 8 could allegedly expose users to surveillance by the United States government due to its heavy use of internet-based services.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Ni Guangnan ... warned that Windows 8 could expose users to surveillance

### C019 · B_bm25 · 573072ae396df91900096112（有答案题：是，分层：是_B_bm25）

- 问题：What roles have interpreters occasionally played in history?
- 参考答案：crucial
- 模型答案：Crucial roles
- 引用片段：P16927（gold 片段：P16927，初筛：是）
- 命中句窗口：[P16927] 『Interpreters have sometimes played crucial roles in history.』 A prime example is La Malinche, also known as Malintzin, Malinalli and Doña Marina, an early-16th-century Nahua woman from the Mexican Gulf Coast. As a child she had been sold or given to Maya slave-traders from Xicalango, and thus had become bilingual. Subsequently given along with other women to the invading Spaniards, she became instrumental in the Spanish conquest of Mexico, acting as interpreter, adviser, intermediary and lover to Hernán Cortés.
- 证据句窗口（契约 evidence_sentence）：[P16927] Interpreters have sometimes played crucial roles in history. A prime example is La Malinche, also known as Malintzin, Malinalli and Doña Marina, an early-16th-century Nahua woman from the Mexican Gulf Coast. As a child she had been sold or given to Maya slave-traders from Xicalango, and thus had become bilingual. Subsequently given along with other women to the invading Spaniards, she became instrumental in the Spanish conquest of Mexico, acting as interpreter, adviser, intermediary and lover to Hernán Cortés.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 P16927 直述 Interpreters have sometimes played crucial roles in history，支持 Crucial roles

### C020 · B_bm25 · 5731185a05b4da19006bcd93（有答案题：是，分层：是_B_bm25）

- 问题：What is the number range of living bird species?
- 参考答案：9,800 to 10,050
- 模型答案：9,800 to 10,050
- 引用片段：P17347（gold 片段：P17347，初筛：是）
- 命中句窗口：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. 『Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.』
- 证据句窗口（契约 evidence_sentence）：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 9,800 to 10,050 living bird species

### C021 · B_bm25 · 5731450de6313a140071cda3（有答案题：是，分层：是_B_bm25）

- 问题：What is the EC-130H used for by the US Air Force?
- 参考答案：Electronic Warfare/Jamming
- 模型答案：Electronic Warfare/Jamming
- 引用片段：P17262（gold 片段：P17262，初筛：是）
- 命中句窗口：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. 『They are often called "The Eye in the Sky." The roles of the aircraft vary greatly among the different variants to include Electronic Warfare/Jamming (EC-130H), Psychological Operations/Communications (EC-130J), Airborne Early Warning and Control (E-3), Airborne Command Post (E-4B), ground targeting radar (E-8C), range control (E-9A), and communications relay (E-11A)』
- 证据句窗口（契约 evidence_sentence）：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. They are often called "The Eye in the Sky." The roles of the aircraft vary greatly among the different variants to include Electronic Warfare/Jamming (EC-130H), Psychological Operations/Communications (EC-130J), Airborne Early Warning and Control (E-3), Airborne Command Post (E-4B), ground targeting radar (E-8C), range control (E-9A), and communications relay (E-11A)
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 roles include Electronic Warfare/Jamming (EC-130H)

### C022 · B_bm25 · 5732172e0fdd8d15006c677f（有答案题：是，分层：是_B_bm25）

- 问题：What was Greece's 2011 trade surplus?
- 参考答案：10,712.342 million US$
- 模型答案：10,712.342 million US$
- 引用片段：P18005（gold 片段：P18005，初筛：是）
- 命中句窗口：[P18005] Counting shipping as quasi-exports and in terms of monetary value, Greece ranked 4th globally in 2011 having "exported" shipping services worth 17,704.132 million $; only Denmark, Germany and South Korea ranked higher during that year. 『Similarly counting shipping services provided to Greece by other countries as quasi-imports and the difference between "exports" and "imports" as a "trade balance", Greece in 2011 ranked in the latter second behind Germany, having "imported" shipping services worth 7,076.605 million US$ and having run a "trade surplus" of 10,712.342 million US$.』
- 证据句窗口（契约 evidence_sentence）：[P18005] Counting shipping as quasi-exports and in terms of monetary value, Greece ranked 4th globally in 2011 having "exported" shipping services worth 17,704.132 million $; only Denmark, Germany and South Korea ranked higher during that year. Similarly counting shipping services provided to Greece by other countries as quasi-imports and the difference between "exports" and "imports" as a "trade balance", Greece in 2011 ranked in the latter second behind Germany, having "imported" shipping services worth 7,076.605 million US$ and having run a "trade surplus" of 10,712.342 million US$.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 trade surplus of 10,712.342 million US$

### C023 · C_vector · 56d0a077234ae51400d9c3d5（有答案题：是，分层：是_C_vector）

- 问题：According to Genshin, who has the power to destroy karma?
- 参考答案：Amitābha
- 模型答案：Amitābha
- 引用片段：P0787（gold 片段：P0787，初筛：是）
- 命中句窗口：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāparinirvāṇa Sūtra) claim that the recitation or merely the hearing of their texts can expunge great swathes of negative karma. Some forms of Buddhism (for example, Vajrayana) regard the recitation of mantras as a means for cutting off of previous negative karma. 『The Japanese Pure Land teacher Genshin taught that Amitābha has the power to destroy the karma that would otherwise bind one in saṃsāra.』
- 证据句窗口（契约 evidence_sentence）：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāparinirvāṇa Sūtra) claim that the recitation or merely the hearing of their texts can expunge great swathes of negative karma. Some forms of Buddhism (for example, Vajrayana) regard the recitation of mantras as a means for cutting off of previous negative karma. The Japanese Pure Land teacher Genshin taught that Amitābha has the power to destroy the karma that would otherwise bind one in saṃsāra.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Genshin taught that Amitābha has the power to destroy karma

### C024 · C_vector · 56d4f9902ccc5a1400d833c3（有答案题：是，分层：是_C_vector）

- 问题：What time of the day did the quake happen?
- 参考答案：02:28:01 PM China Standard Time
- 模型答案：14:28:01.42 China Standard Time
- 引用片段：P0359（gold 片段：P0356，初筛：否）
- 命中句窗口：[P0359] The earthquake had a magnitude of 8.0 Ms and 7.9 Mw. 『The epicenter was in Wenchuan County, Ngawa Tibetan and Qiang Autonomous Prefecture, 80 km west/northwest of the provincial capital of Chengdu, with its main tremor occurring at 14:28:01.42 China Standard Time (06:28:01.42 UTC), on May 12, 2008 lasting for around 2 minutes, in the quake almost 80% of buildings were destroyed.』
- 证据句窗口（契约 evidence_sentence）：[P0359] The earthquake had a magnitude of 8.0 Ms and 7.9 Mw. The epicenter was in Wenchuan County, Ngawa Tibetan and Qiang Autonomous Prefecture, 80 km west/northwest of the provincial capital of Chengdu, with its main tremor occurring at 14:28:01.42 China Standard Time (06:28:01.42 UTC), on May 12, 2008 lasting for around 2 minutes, in the quake almost 80% of buildings were destroyed.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：引文 P0359 直述主震发生于 14:28:01.42 China Standard Time，与 02:28:01 PM 等价（gold 片段为 P0356）

### C025 · C_vector · 56dfb9227aa994140058e07a（有答案题：是，分层：是_C_vector）

- 问题：what does an isp do?
- 参考答案：provides services for accessing, using, the Internet
- 模型答案：提供互联网接入等服务
- 引用片段：P2450 P2451（gold 片段：P2450，初筛：是）
- 命中句窗口：[P2450] 『An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet.』 Internet service providers may be organized in various forms, such as commercial, community-owned, non-profit, or otherwise privately owned. || [P2451] 『Internet services typically provided by ISPs include Internet access, Internet transit, domain name registration, web hosting, Usenet service, and colocation.』
- 证据句窗口（契约 evidence_sentence）：[P2450] An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet. || [P2451] Internet services typically provided by ISPs include Internet access, Internet transit, domain name registration, web hosting, Usenet service, and colocation.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 ISP provides services for accessing, using, the Internet 及 Internet access 等服务，中文作答与引文一致

### C026 · C_vector · 56e797a637bdd419002c41ca（有答案题：是，分层：是_C_vector）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 证据句窗口（契约 evidence_sentence）：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 conceived of indoor football while watching an indoor soccer match

### C027 · C_vector · 56e7b49000c9c71400d77529（有答案题：是，分层：是_C_vector）

- 问题：Which university library is larger than Nanjing University Library?
- 参考答案：Peking University Library
- 模型答案：Peking University Library
- 引用片段：P3412（gold 片段：P3412，初筛：是）
- 命中句窗口：[P3412] Nanjing Library, founded in 1907, houses more than 10 million volumes of printed materials and is the third largest library in China, after the National Library in Beijing and Shanghai Library. Other libraries, such as city-owned Jinling Library and various district libraries, also provide considerable amount of information to citizens. 『Nanjing University Library is the second largest university libraries in China after Peking University Library, and the fifth largest nationwide, especially in the number of precious collections.』
- 证据句窗口（契约 evidence_sentence）：[P3412] Nanjing Library, founded in 1907, houses more than 10 million volumes of printed materials and is the third largest library in China, after the National Library in Beijing and Shanghai Library. Other libraries, such as city-owned Jinling Library and various district libraries, also provide considerable amount of information to citizens. Nanjing University Library is the second largest university libraries in China after Peking University Library, and the fifth largest nationwide, especially in the number of precious collections.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Nanjing University Library is second largest after Peking University Library

### C028 · C_vector · 56e87f7f0b45c0140094ccdc（有答案题：是，分层：是_C_vector）

- 问题：How many people were married in Bern in 2000?
- 参考答案：49,873
- 模型答案：49,873
- 引用片段：P3550（gold 片段：P3550，初筛：是）
- 命中句窗口：[P3550] 『As of 2000[update], there were 59,948 people who were single and never married in the municipality.』 There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 证据句窗口（契约 evidence_sentence）：[P3550] As of 2000[update], there were 59,948 people who were single and never married in the municipality. There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文窗口含 49,873 married individuals，支持 49,873

### C029 · C_vector · 56f97eb89e9bad19000a09c3（有答案题：是，分层：是_C_vector）

- 问题：What type of animal has a sense that adapted into sonar?
- 参考答案：bats
- 模型答案：Bats
- 引用片段：P4434（gold 片段：P4434，初筛：是）
- 命中句窗口：[P4434] …The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. In other animals additional senses may be present, such as the infrared heat-sense of snakes, the magnetic field sense of some birds, or the electric field sense of some types of fish. 『Moreover, other animals may develop existing sensory systems in new ways, such as the adaptation by bats of the auditory sense into a form of sonar.』 One way or another, all of these sensory modalities are initially detected by specialized sensors that project signals into the brain.
- 证据句窗口（契约 evidence_sentence）：[P4434] The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. In other animals additional senses may be present, such as the infrared heat-sense of snakes, the magnetic field sense of some birds, or the electric field sense of some types of fish. Moreover, other animals may develop existing sensory systems in new ways, such as the adaptation by bats of the auditory sense into a form of sonar. One way or another, all of these sensory modalities are initially detected by specialized sensors that project signals into the brain.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 P4434 直述 adaptation by bats of the auditory sense into a form of sonar，支持 Bats

### C030 · C_vector · 56f9914a9b226e1400dd15ae（有答案题：是，分层：是_C_vector）

- 问题：Mandarin and Huizhou dialects are spoken on the border where?
- 参考答案：with Anhui
- 模型答案：Anhui
- 引用片段：P4551（gold 片段：P4551，初筛：是）
- 命中句窗口：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. 『Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian.』 (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 证据句窗口（契约 evidence_sentence）：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian. (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 P4551 直述 Mandarin and Huizhou dialects are spoken on the border with Anhui

### C031 · C_vector · 570d1f63b3d812140066d44b（有答案题：是，分层：是_C_vector）

- 问题：What building attracted merchants from other countries to Valencia?
- 参考答案：Silk Exchange
- 模型答案：Silk Exchange (Llotja de la Seda)
- 引用片段：P6672（gold 片段：P6672，初筛：是）
- 命中句窗口：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. 『At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.』
- 证据句窗口（契约 evidence_sentence）：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Silk Exchange (Llotja de la Seda) ... attracted merchants from all over Europe

### C032 · C_vector · 571126c6b654c5140001fbdf（有答案题：是，分层：是_C_vector）

- 问题：The system has how many colors available on it?
- 参考答案：48
- 模型答案：48 colors and 6 grays
- 引用片段：P7369（gold 片段：P7369，初筛：是）
- 命中句窗口：[P7369] …All variations of the PPU feature 2 kB of video RAM, 256 bytes of on-die "object attribute memory" (OAM) to store the positions, colors, and tile indices of up to 64 sprites on the screen, and 28 bytes of on-die palette RAM to allow selection of background and sprite colors. The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. 『The system has an available color palette of 48 colors and 6 grays.』 Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values.…
- 证据句窗口（契约 evidence_sentence）：[P7369] The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. The system has an available color palette of 48 colors and 6 grays. Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values. A total of 64 sprites may be displayed onscreen at a given time without reloading sprites mid-screen. The standard display resolution of the NES is 256 horizontal pixels by 240 vertical pixels.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The system has an available color palette of 48 colors and 6 grays，模型答案更完整

### C033 · C_vector · 57199c7d4faf5e1900b8a7d6（有答案题：是，分层：是_C_vector）

- 问题：Athanasius began his leading role at what age?
- 参考答案：27
- 模型答案：27
- 引用片段：P7386（gold 片段：P7386，初筛：是）
- 命中句窗口：[P7386] Conflict with Arius and Arianism as well as successive Roman emperors shaped Athanasius's career. 『In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea.』 Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens.…
- 证据句窗口（契约 evidence_sentence）：[P7386] In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea. Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens. He was known as "Athanasius Contra Mundum" (Latin for Athanasius Against the World).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 at the age of 27 began his leading role

### C034 · C_vector · 571a96bf4faf5e1900b8aae4（有答案题：是，分层：是_C_vector）

- 问题：Most people with the surname Ashkenazi, hail from which particular community?
- 参考答案：Syrian Jewish community
- 模型答案：Syrian Jewish community
- 引用片段：P7582（gold 片段：P7582，初筛：是）
- 命中句窗口：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. 『However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community.』 The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 证据句窗口（契约 evidence_sentence）：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community. The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Syrian Jewish community

### C035 · C_vector · 57268408708984140094c89f（有答案题：是，分层：是_C_vector）

- 问题：What were the generals sent to North Korea collectively called?
- 参考答案：the Soviet Advisory Group
- 模型答案：Soviet Advisory Group
- 引用片段：P8358（gold 片段：P8358，初筛：是）
- 命中句窗口：[P8358] 『Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group.』 These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 证据句窗口（契约 evidence_sentence）：[P8358] Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group. These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 sent to North Korea as the Soviet Advisory Group

### C036 · C_vector · 57268a8d708984140094c976（有答案题：是，分层：是_C_vector）

- 问题：What never changes in a subordinate clause in Dutch?
- 参考答案：word order
- 模型答案：word order
- 引用片段：P8147（gold 片段：P8147，初筛：是）
- 命中句窗口：[P8147] 『In an interrogative main clause the usual word order is: conjugated verb followed by subject; other verbs in final position: "Kun jij je pen niet vinden?" (literally "Can you your pen not find?") "Can't you find your pen?" In the Dutch equivalent of a wh-question the word order is: interrogative pronoun (or expression) + conjugated verb + subject; other verbs in final position: "Waarom kun jij je pen niet vinden?" ("Why can you your pen not find?") "Why can't you find your pen?"" In a tag question the word order is the same as in a declarative clause: "Jij kunt je pen niet vinden?" ("You can your pen not find?") "You can't find your pen?"" A subordinate clause does not change its word order: "Kun jij je pen niet vinden omdat het veel te donker is?"』…
- 证据句窗口（契约 evidence_sentence）：[P8147] In an interrogative main clause the usual word order is: conjugated verb followed by subject; other verbs in final position: "Kun jij je pen niet vinden?" (literally "Can you your pen not find?") "Can't you find your pen?"
In the Dutch equivalent of a wh-question the word order is: interrogative pronoun (or expression) + conjugated verb + subject; other verbs in final position: "Waarom kun jij je pen niet vinden?" ("Why can you your pen not find?") "Why can't you find your pen?""
In a tag question the word order is the same as in a declarative clause: "Jij kunt je pen niet vinden?" ("You can your pen not find?") "You can't find your pen?""
A subordinate clause does not change its word order: "Kun jij je pen niet vinden omdat het veel te donke…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 subordinate clause does not change its word order

### C037 · C_vector · 5726a066708984140094cc32（有答案题：是，分层：是_C_vector）

- 问题：Pesticides contribute to what sort of pollution?
- 参考答案：water pollution
- 模型答案：Water pollution and soil contamination
- 引用片段：P9722（gold 片段：P9722，初筛：是）
- 命中句窗口：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. 『Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.』
- 证据句窗口（契约 evidence_sentence）：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Pesticides are one of the causes of water pollution 及 contribute to soil contamination，两项均被支持

### C038 · C_vector · 5726b475dd62a815002e8d7b（有答案题：是，分层：是_C_vector）

- 问题：In what year did the allies land on the Crimean peninsula?
- 参考答案：1854
- 模型答案：1854
- 引用片段：P10401（gold 片段：P10401，初筛：是）
- 命中句窗口：[P10401] Frustrated by the wasted effort, and with demands for action from their citizens, the allied force decided to attack the center of Russian strength in the Black Sea at Sevastopol on the Crimean peninsula. 『After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles.』 The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides.…
- 证据句窗口（契约 evidence_sentence）：[P10401] After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles. The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides. Smaller actions were carried out in the Baltic, the Caucasus, the White Sea and in the North Pacific.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 landed on the peninsula in September 1854

### C039 · C_vector · 5726b836dd62a815002e8e0e（有答案题：是，分层：是_C_vector）

- 问题：Who thought Burke's trial of Hastings was a moral foundation of the British Empire?
- 参考答案：Piers Brendon
- 模型答案：Piers Brendon
- 引用片段：P10085（gold 片段：P10085，初筛：是）
- 命中句窗口：[P10085] 『The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal.』 This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 证据句窗口（契约 evidence_sentence）：[P10085] The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal. This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Piers Brendon asserts Burke laid the moral foundations

### C040 · C_vector · 57279242f1498d1400e8fc7d（有答案题：是，分层：是_C_vector）

- 问题：Who decided to remove the 1945 entrance stipulation?
- 参考答案：A. J. Ayer
- 模型答案：Harold Macmillan
- 引用片段：P11820（gold 片段：P11820，初筛：是）
- 命中句窗口：[P11820] In the past, people at Eton have occasionally been guilty of antisemitism. For a time, new admissions were called 'Jews' by their fellow Collegers. In 1945, the school introduced a nationality statute conditioning entry on the applicant's father being British by birth. 『The statute was removed after the intervention of Prime Minister Harold Macmillan in the 1960s after it came to the attention of Oxford's Wykeham Professor of Logic, A.』 J. Ayer, himself Jewish and an Old Etonian, who "suspected a whiff of anti-semitism".
- 证据句窗口（契约 evidence_sentence）：[P11820] In the past, people at Eton have occasionally been guilty of antisemitism. For a time, new admissions were called 'Jews' by their fellow Collegers. In 1945, the school introduced a nationality statute conditioning entry on the applicant's father being British by birth. The statute was removed after the intervention of Prime Minister Harold Macmillan in the 1960s after it came to the attention of Oxford's Wykeham Professor of Logic, A. J. Ayer, himself Jewish and an Old Etonian, who "suspected a whiff of anti-semitism".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 statute was removed after the intervention of Prime Minister Harold Macmillan（参考答案 A. J. Ayer 指引起关注者），引文支持模型答案

### C041 · C_vector · 5727c7ed2ca10214002d9617（有答案题：是，分层：是_C_vector）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 命中句窗口：[P11103] …Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century churches. 『Below one of the churches (referred to as the Center Church on-the-Green) lies a 17th-century crypt, which is open to visitors.』 Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark.…
- 证据句窗口（契约 evidence_sentence）：[P11103] Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark. The Hillhouse Avenue area, which is listed on the National Register of Historic Places and is also a part of Yale's campus, has been called a walkable museum, due to its 19th-century mansions and street scape; Charles Dickens is said to have called Hillhouse Avenue "the most beautiful street in America" when visiting the city in 1868.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 first wife of Benedict Arnold 葬于 crypt

### C042 · C_vector · 572826292ca10214002d9f1f（有答案题：是，分层：是_C_vector）

- 问题：In what year did Canada beat USA 56–7 in a Rugby World Cup qualifying match?
- 参考答案：2006
- 模型答案：2006
- 引用片段：P12758（gold 片段：P12758，初筛：是）
- 命中句窗口：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. 『The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France.』 The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 证据句窗口（契约 evidence_sentence）：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France. The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 on 12 August 2006, where the Canadians heavily defeated the USA 56–7

### C043 · C_vector · 5728ec04ff5b5019007da957（有答案题：是，分层：是_C_vector）

- 问题：When was the early Heian?
- 参考答案：the late 8th and early 9th centuries
- 模型答案：794 A.D
- 引用片段：P11348 P11347（gold 片段：P13764，初筛：否）
- 命中句窗口：[P11348] 『The Heian period was preceded by the Nara period and began in 794 A.D after the movement of the capital of Japan to Heian-kyō (present day Kyōto京都), by the 50th emperor, Emperor Kanmu.』 Kanmu first tried to move the capital to Nagaoka-kyō, but a series of disasters befell the city, prompting the emperor to relocate the capital a second time, to Heian. The Heian Period is considered a high point in Japanese culture that later generations have always admired. The period is also noted for the rise of the samurai class, which would eventually take power and start the feudal period of Japan. || [P11347] 『The Heian period (平安時代, Heian jidai?) is the last division of classical Japanese history, running from 794 to 1185.』 The period is named after the capital city of Heian-kyō, or modern Kyōto. It is the period in Japanese history when Buddhism, Taoism and other Chinese influences were at their height. The Heian period is also considered the peak of the Japanese imperial court and noted for its art, especially poetry and literature. Although the Imperial House of Japan had power on the surface, the real power was in the hands of the Fujiwara clan, a powerful aristocratic family who had intermarried with the imperial family. Many emperors actually had mothers from the Fujiwara family. Heian (平安?) means "peace" in Japanese.
- 证据句窗口（契约 evidence_sentence）：[P11348] The Heian period was preceded by the Nara period and began in 794 A.D after the movement of the capital of Japan to Heian-kyō (present day Kyōto京都), by the 50th emperor, Emperor Kanmu. Kanmu first tried to move the capital to Nagaoka-kyō, but a series of disasters befell the city, prompting the emperor to relocate the capital a second time, to Heian. The Heian Period is considered a high point in Japanese culture that later generations have always admired. The period is also noted for the rise of the samurai class, which would eventually take power and start the feudal period of Japan. || [P11347] The Heian period (平安時代, Heian jidai?) is the last division of classical Japanese history, running from 794 to 1185. The period is named after the capital city of Heian-kyō, or modern Kyōto. It is the period in Japanese history when Buddhism, Taoism and other Chinese influences were at their height. The Heian period is also considered the peak of the Japanese imperial court and noted for its art, especially poetry and literature. Although the Imperial House of Japan had power on the surface, the real power was in the hands of the Fujiwara clan, a powerful aristocratic family who had intermarried with the imperial family. Many emperors actually had mothers from the Fujiwara family. Heian (平安?) means "peace" in Japanese.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：引文 P11348/P11347 直述 Heian period began in 794 A.D / running from 794 to 1185，支持模型答案 794（gold 片段 P13764 为时期表述，答出起始年）

### C044 · C_vector · 572a45ddaf94a219006aa91d（有答案题：是，分层：是_C_vector）

- 问题：In what century did the first Osman I organized military unit form?
- 参考答案：13th century
- 模型答案：13th century
- 引用片段：P14271（gold 片段：P14271，初筛：是）
- 命中句窗口：[P14271] 『The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century.』 The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.…
- 证据句窗口（契约 evidence_sentence）：[P14271] The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century. The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 P14271 直述 organized by Osman I ... in the late 13th century

### C045 · B_bm25 · 5a0cfad6f5590b0018dab6ce（有答案题：否，分层：否_B_bm25）

- 问题：When must shares be spent for the foundation?
- 参考答案：（无答案）
- 模型答案：within 20 years after Bill's and Melinda's deaths
- 引用片段：P8001（gold 片段：P8001，初筛：是）
- 命中句窗口：[P8001] …conducts all operations and grantmaking work, and it is the entity from which all grants are made". Also announced was the decision to "... 『spend all of [the Trust's] resources within 20 years after Bill's and Melinda's deaths".』 This would close the Bill & Melinda Gates Foundation Trust and effectively end the Bill & Melinda Gates Foundation. In the same announcement it was reiterated that Warren Buffett "... has stipulated that the proceeds from the Berkshire Hathaway shares he still owns at death are to be used for philanthropic purposes within 10 years after his estate has been settled".
- 证据句窗口（契约 evidence_sentence）：[P8001] Also announced was the decision to "... spend all of [the Trust's] resources within 20 years after Bill's and Melinda's deaths". This would close the Bill & Melinda Gates Foundation Trust and effectively end the Bill & Melinda Gates Foundation. In the same announcement it was reiterated that Warren Buffett "... has stipulated that the proceeds from the Berkshire Hathaway shares he still owns at death are to be used for philanthropic purposes within 10 years after his estate has been settled".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P8001 直述 spend all of [the Trust's] resources within 20 years after Bill's and Melinda's deaths，直接支撑模型答案；题干 shares 为改写，SQuAD 标无答案

### C046 · B_bm25 · 5a18e2249aa02b0018605efa（有答案题：否，分层：否_B_bm25）

- 问题：What languages are grouped into northern and southern branches?
- 参考答案：（无答案）
- 模型答案：Estonian
- 引用片段：P3063（gold 片段：P1573，初筛：否）
- 命中句窗口：[P3063] 『The two different historical Estonian languages (sometimes considered dialects), the North and South Estonian languages, are based on the ancestors of modern Estonians' migration into the territory of Estonia in at least two different waves, both groups speaking considerably different Finnic vernaculars.』 Modern standard Estonian has evolved on the basis of the dialects of Northern Estonia.
- 证据句窗口（契约 evidence_sentence）：[P3063] The two different historical Estonian languages (sometimes considered dialects), the North and South Estonian languages, are based on the ancestors of modern Estonians' migration into the territory of Estonia in at least two different waves, both groups speaking considerably different Finnic vernaculars. Modern standard Estonian has evolved on the basis of the dialects of Northern Estonia.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P3063 直述 the North and South Estonian languages ... historical Estonian languages，直接支撑 Estonian；SQuAD 标无答案

### C047 · B_bm25 · 5a209f0b8a6e4f001aa08dde（有答案题：否，分层：否_B_bm25）

- 问题：What was formed from meteoric iron using hot hammering?
- 参考答案：（无答案）
- 模型答案：tools, weapons, and nails
- 引用片段：P10008（gold 片段：P10008，初筛：是）
- 命中句窗口：[P10008] The use of alloys by humans started with the use of meteoric iron, a naturally occurring alloy of nickel and iron. It is the main constituent of iron meteorites which occasionally fall down on Earth from outer space. As no metallurgic processes were used to separate iron from nickel, the alloy was used as it was. 『Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails.』 In many cultures it was shaped by cold hammering into knives and arrowheads. They were often used as anvils. Meteoric iron was very rare and valuable, and difficult for ancient people to work.
- 证据句窗口（契约 evidence_sentence）：[P10008] The use of alloys by humans started with the use of meteoric iron, a naturally occurring alloy of nickel and iron. It is the main constituent of iron meteorites which occasionally fall down on Earth from outer space. As no metallurgic processes were used to separate iron from nickel, the alloy was used as it was. Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails. In many cultures it was shaped by cold hammering into knives and arrowheads. They were often used as anvils. Meteoric iron was very rare and valuable, and difficult for ancient people to work.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails，即热锻成形

### C048 · B_bm25 · 5a32e95abd0d7f001aef94fa（有答案题：否，分层：否_B_bm25）

- 问题：What is one thing the FACA peace agreement called for when signed in April 2007?
- 参考答案：（无答案）
- 模型答案：billeting of FDPC fighters
- 引用片段：P12955（gold 片段：P12955，初筛：是）
- 命中句窗口：[P12955] 『The Syrte Agreement in February and the Birao Peace Agreement in April 2007 called for a cessation of hostilities, the billeting of FDPC fighters and their integration with FACA, the liberation of political prisoners, integration of FDPC into government, an amnesty for the UFDR, its recognition as a political party, and the integration of its fighters into the national army.』 Several groups continued to fight but other groups signed on to the agreement, or similar agreements with the government (e.g. UFR on 15 December 2008). The only major group not to sign an agreement at the time was the CPJP, which continued its activities and signed a peace agreement with the government on 25 August 2012.
- 证据句窗口（契约 evidence_sentence）：[P12955] The Syrte Agreement in February and the Birao Peace Agreement in April 2007 called for a cessation of hostilities, the billeting of FDPC fighters and their integration with FACA, the liberation of political prisoners, integration of FDPC into government, an amnesty for the UFDR, its recognition as a political party, and the integration of its fighters into the national army. Several groups continued to fight but other groups signed on to the agreement, or similar agreements with the government (e.g. UFR on 15 December 2008). The only major group not to sign an agreement at the time was the CPJP, which continued its activities and signed a peace agreement with the government on 25 August 2012.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P12955 直述 Birao Peace Agreement in April 2007 called for ... the billeting of FDPC fighters，直接支撑；SQuAD 标无答案

### C049 · B_bm25 · 5a36f03795360f001af1b363（有答案题：否，分层：否_B_bm25）

- 问题：What was March 22 the latest date for?
- 参考答案：（无答案）
- 模型答案：Easter
- 引用片段：P6020（gold 片段：P6015，初筛：否）
- 命中句窗口：[P6020] 『Because the spring equinox was tied to the date of Easter, the Roman Catholic Church considered the seasonal drift in the date of Easter undesirable.』 The Church of Alexandria celebrated Easter on the Sunday after the 14th day of the moon (computed using the Metonic cycle) that falls on or after the vernal equinox, which they placed on 21 March. However, the Church of Rome still regarded 25 March as the equinox (until 342) and used a different cycle to compute the day of the moon. In the Alexandrian system, since the 14th day of the Easter moon could fall at earliest on 21 March its first day could fall no earlier than 8 March and no later than 5 April. This meant that Easter varied between 22 March and 25 April.…
- 证据句窗口（契约 evidence_sentence）：[P6020] Because the spring equinox was tied to the date of Easter, the Roman Catholic Church considered the seasonal drift in the date of Easter undesirable. The Church of Alexandria celebrated Easter on the Sunday after the 14th day of the moon (computed using the Metonic cycle) that falls on or after the vernal equinox, which they placed on 21 March. However, the Church of Rome still regarded 25 March as the equinox (until 342) and used a different cycle to compute the day of the moon. In the Alexandrian system, since the 14th day of the Easter moon could fall at earliest on 21 March its first day could fall no earlier than 8 March and no later than 5 April. This meant that Easter varied between 22 March and 25 April.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 22 March 是 Easter 的最早日期，与题干 latest 相反

### C050 · B_bm25 · 5a63abd47f3c80001a150b01（有答案题：否，分层：否_B_bm25）

- 问题：What modern ethnic group was formed by 6 migrating tribes?
- 参考答案：（无答案）
- 模型答案：Germans
- 引用片段：P8918（gold 片段：P8918，初筛：是）
- 命中句窗口：[P8918] …The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. 『By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.』 Much of what is now Eastern Germany became Slavonic-speaking (Sorbs and Veleti), after these areas were vacated by Germanic tribes (Vandals, Lombards, Burgundians and Suebi amongst others) which had migrated into the former areas of the Roman Empire.
- 证据句窗口（契约 evidence_sentence）：[P8918] The migration-period peoples who later coalesced into a "German" ethnicity were the Germanic tribes of the Saxons, Franci, Thuringii, Alamanni and Bavarii. These five tribes, sometimes with inclusion of the Frisians, are considered as the major groups to take part in the formation of the Germans. The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：证据句窗口显示 P8918 含 The migration-period peoples ... coalesced into a 'German' ethnicity were the Germanic tribes of the Saxons, Franci, Thuringii, Alamanni and Bavarii ... with inclusion of the Frisians（五支+Frisians=六支），支持 Germans；命中句窗口仅截到 Charlemagne 句，A 的证据句窗口补全了判据

### C051 · B_bm25 · 5a6687f8f038b7001ab0bf64（有答案题：否，分层：否_B_bm25）

- 问题：What is more sensitive to reducing size in luminance than variations in color?
- 参考答案：（无答案）
- 模型答案：The human eye
- 引用片段：P9641（gold 片段：P9641，初筛：是）
- 命中句窗口：[P9641] Lossy data compression is the converse of lossless data compression. In these schemes, some loss of information is acceptable. Dropping nonessential detail from the data source can save storage space. Lossy data compression schemes are designed by research on how people perceive the data in question. 『For example, the human eye is more sensitive to subtle variations in luminance than it is to the variations in color.』 JPEG image compression works in part by rounding off nonessential bits of information. There is a corresponding trade-off between preserving information and reducing size. A number of popular compression formats exploit these perceptual differences, including those used in music files, images, and video.
- 证据句窗口（契约 evidence_sentence）：[P9641] Lossy data compression is the converse of lossless data compression. In these schemes, some loss of information is acceptable. Dropping nonessential detail from the data source can save storage space. Lossy data compression schemes are designed by research on how people perceive the data in question. For example, the human eye is more sensitive to subtle variations in luminance than it is to the variations in color. JPEG image compression works in part by rounding off nonessential bits of information. There is a corresponding trade-off between preserving information and reducing size. A number of popular compression formats exploit these perceptual differences, including those used in music files, images, and video.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P9641 直述 the human eye is more sensitive to subtle variations in luminance than ... color，支持 The human eye；题干 reducing size 属改写噪声

### C052 · B_bm25 · 5a6bb4fa4eec6b001a80a50a（有答案题：否，分层：否_B_bm25）

- 问题：Aspirin is recommended for people with a high risk both cardiovascular disease and what?
- 参考答案：（无答案）
- 模型答案：low risk of bleeding
- 引用片段：P18992（gold 片段：P18992，初筛：是）
- 命中句窗口：[P18992] Aspirin has been studied extensively in people considered at increased risk of myocardial infarction. Based on numerous studies in different groups (e.g. people with or without diabetes), there does not appear to be a benefit strong enough to outweigh the risk of excessive bleeding. 『Nevertheless, many clinical practice guidelines continue to recommend aspirin for primary prevention, and some researchers feel that those with very high cardiovascular risk but low risk of bleeding should continue to receive aspirin.』
- 证据句窗口（契约 evidence_sentence）：[P18992] Aspirin has been studied extensively in people considered at increased risk of myocardial infarction. Based on numerous studies in different groups (e.g. people with or without diabetes), there does not appear to be a benefit strong enough to outweigh the risk of excessive bleeding. Nevertheless, many clinical practice guidelines continue to recommend aspirin for primary prevention, and some researchers feel that those with very high cardiovascular risk but low risk of bleeding should continue to receive aspirin.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 very high cardiovascular risk but low risk of bleeding，与题干 both high risk 不一致

### C053 · B_bm25 · 5a7356c553a187001ae631a0（有答案题：否，分层：否_B_bm25）

- 问题：What was Comcast Spotlight renamed as?
- 参考答案：（无答案）
- 模型答案：Comcast Advertising Sales
- 引用片段：P10931（gold 片段：P10931，初筛：是）
- 命中句窗口：[P10931] …The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. 『This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight.』 As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 证据句窗口（契约 evidence_sentence）：[P10931] The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight. As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文方向为 Comcast Advertising Sales 后来改名 Comcast Spotlight，与题干改名方向相反

### C054 · B_bm25 · 5a77acd1b73996001af5a4ef（有答案题：否，分层：否_B_bm25）

- 问题：What type of epistemology served as the foundation of knowledge constructions and training students in universities?
- 参考答案：（无答案）
- 模型答案：Aristotelian epistemology
- 引用片段：P17734（gold 片段：P17734，初筛：是）
- 命中句窗口：[P17734] Regardless of the way the tension between universities, individual scientists, and the scientific revolution itself is perceived, there was a discernible impact on the way that university education was constructed. 『Aristotelian epistemology provided a coherent framework not simply for knowledge and knowledge construction, but also for the training of scholars within the higher education setting.』 The creation of new scientific constructs during the scientific revolution, and the epistemological challenges that were inherent within this creation, initiated the idea of both the autonomy of science and the hierarchy of the disciplines.…
- 证据句窗口（契约 evidence_sentence）：[P17734] Aristotelian epistemology provided a coherent framework not simply for knowledge and knowledge construction, but also for the training of scholars within the higher education setting. The creation of new scientific constructs during the scientific revolution, and the epistemological challenges that were inherent within this creation, initiated the idea of both the autonomy of science and the hierarchy of the disciplines. Instead of entering higher education to become a "general scholar" immersed in becoming proficient in the entire curriculum, there emerged a type of scholar that put science first and viewed it as a vocation in itself.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 Aristotelian epistemology provided a coherent framework ... for knowledge construction ... and training of scholars

### C055 · B_bm25 · 5a7b898021c2de001afea11a（有答案题：否，分层：否_B_bm25）

- 问题：Grey-box testing involves having knowledge of external data structures and what else?
- 参考答案：（无答案）
- 模型答案：algorithms
- 引用片段：P13823（gold 片段：P13823，初筛：是）
- 命中句窗口：[P13823] 『Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level.』 The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 证据句窗口（契约 evidence_sentence）：[P13823] Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level. The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P13823 为 internal data structures and algorithms，题干写 external，限定词不符；模型仅取 algorithms

### C056 · B_bm25 · 5a81f32e31013a001a334fc8（有答案题：否，分层：否_B_bm25）

- 问题：A distinction was drawn between phonology and what?
- 参考答案：（无答案）
- 模型答案：phonetics
- 引用片段：P4863（gold 片段：P4864，初筛：否）
- 命中句窗口：[P4863] …For many linguists, phonetics belongs to descriptive linguistics, and phonology to theoretical linguistics, although establishing the phonological system of a language is necessarily an application of theoretical principles to analysis of phonetic evidence. Note that this distinction was not always made, particularly before the development of the modern concept of the phoneme in the mid 20th century. 『Some subfields of modern phonology have a crossover with phonetics in descriptive disciplines such as psycholinguistics and speech perception, resulting in specific areas like articulatory phonology or laboratory phonology.』
- 证据句窗口（契约 evidence_sentence）：[P4863] Phonology is often distinguished from phonetics. While phonetics concerns the physical production, acoustic transmission and perception of the sounds of speech, phonology describes the way sounds function within a given language or across languages to encode meaning. For many linguists, phonetics belongs to descriptive linguistics, and phonology to theoretical linguistics, although establishing the phonological system of a language is necessarily an application of theoretical principles to analysis of phonetic evidence. Note that this distinction was not always made, particularly before the development of the modern concept of the phoneme in the mid 20th century.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：片段对比 phonetics 与 phonology 的学科归属并提及 this distinction，支撑模型答案 phonetics；无答案题强答

### C057 · B_bm25 · 5acd29d707355d001abf3769（有答案题：否，分层：否_B_bm25）

- 问题：In pinyin, tenuis consonants are written how?
- 参考答案：（无答案）
- 模型答案：with letters that represent voiced consonants in English
- 引用片段：P2612（gold 片段：P2612，初筛：是）
- 命中句窗口：[P2612] Standard Chinese (Mandarin) has stops and affricates distinguished by aspiration: for instance, /t tʰ/, /t͡s t͡sʰ/. 『In pinyin, tenuis stops are written with letters that represent voiced consonants in English, and aspirated stops with letters that represent voiceless consonants.』 Thus d represents /t/, and t represents /tʰ/.
- 证据句窗口（契约 evidence_sentence）：[P2612] Standard Chinese (Mandarin) has stops and affricates distinguished by aspiration: for instance, /t tʰ/, /t͡s t͡sʰ/. In pinyin, tenuis stops are written with letters that represent voiced consonants in English, and aspirated stops with letters that represent voiceless consonants. Thus d represents /t/, and t represents /tʰ/.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 In pinyin, tenuis stops are written with letters that represent voiced consonants in English

### C058 · B_bm25 · 5ace349132bba1001ae49e2a（有答案题：否，分层：否_B_bm25）

- 问题：BMG was later known as what Ariola what?
- 参考答案：（无答案）
- 模型答案：BMG Rights Management
- 引用片段：P2080（gold 片段：P2099，初筛：否）
- 命中句窗口：[P2080] In 2004, SME and Bertelsmann Music Group merged as Sony BMG Music Entertainment. When Sony acquired BMG's half of the conglomerate in 2008, Sony BMG reverted to the SME name. 『The buyout led to the dissolution of BMG, which then relaunched as BMG Rights Management.』 Out of the "Big Three" record companies, with Universal Music Group being the largest and Warner Music Group, SME is middle-sized.
- 证据句窗口（契约 evidence_sentence）：[P2080] In 2004, SME and Bertelsmann Music Group merged as Sony BMG Music Entertainment. When Sony acquired BMG's half of the conglomerate in 2008, Sony BMG reverted to the SME name. The buyout led to the dissolution of BMG, which then relaunched as BMG Rights Management. Out of the "Big Three" record companies, with Universal Music Group being the largest and Warner Music Group, SME is middle-sized.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 BMG ... relaunched as BMG Rights Management，支撑模型答案；题干夹杂 Ariola 噪声，无答案题强答

### C059 · B_bm25 · 5acee01332bba1001ae4b80b（有答案题：否，分层：否_B_bm25）

- 问题：What was the Biblical land monster that Neptune is named in Hebrew?
- 参考答案：（无答案）
- 模型答案：Rahab
- 引用片段：P15218（gold 片段：P15218，初筛：是）
- 命中句窗口：[P15218] …In Mongolian, Neptune is called Dalain Van (Далайн ван), reflecting its namesake god's role as the ruler of the sea. In modern Greek the planet is called Poseidon (Ποσειδώνας, Poseidonas), the Greek counterpart of Neptune. 『In Hebrew, "Rahab" (רהב), from a Biblical sea monster mentioned in the Book of Psalms, was selected in a vote managed by the Academy of the Hebrew Language in 2009 as the official name for the planet, even though the existing Latin term "Neptun" (נפטון) is commonly used.』 In Māori, the planet is called Tangaroa, named after the Māori god of the sea. In Nahuatl, the planet is called Tlāloccītlalli, named after the rain god Tlāloc.
- 证据句窗口（契约 evidence_sentence）：[P15218] In Mongolian, Neptune is called Dalain Van (Далайн ван), reflecting its namesake god's role as the ruler of the sea. In modern Greek the planet is called Poseidon (Ποσειδώνας, Poseidonas), the Greek counterpart of Neptune. In Hebrew, "Rahab" (רהב), from a Biblical sea monster mentioned in the Book of Psalms, was selected in a vote managed by the Academy of the Hebrew Language in 2009 as the official name for the planet, even though the existing Latin term "Neptun" (נפטון) is commonly used. In Māori, the planet is called Tangaroa, named after the Māori god of the sea. In Nahuatl, the planet is called Tlāloccītlalli, named after the rain god Tlāloc.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 In Hebrew, Rahab, from a Biblical sea monster ... official name for the planet，支持 Rahab

### C060 · B_bm25 · 5ad0cf5b645df0001a2d0466（有答案题：否，分层：否_B_bm25）

- 问题：What is the capital of Eritrea?
- 参考答案：（无答案）
- 模型答案：Asmara
- 引用片段：P6968（gold 片段：P6975，初筛：否）
- 命中句窗口：[P6968] 『Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa.』 With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 证据句窗口（契约 evidence_sentence）：[P6968] Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa. With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 With its capital at Asmara

### C061 · B_bm25 · 5ad16b34645df0001a2d1a88（有答案题：否，分层：否_B_bm25）

- 问题：In printers and copiers, what don't stepper motors move?
- 参考答案：（无答案）
- 模型答案：print head carriage?
- 引用片段：P10202（gold 片段：P10202，初筛：是）
- 命中句窗口：[P10202] 『Stepper motors were and still are often used in computer printers, optical scanners, and digital photocopiers to move the optical scanning element, the print head carriage (of dot matrix and inkjet printers), and the platen or feed rollers.』 Likewise, many computer plotters (which since the early 1990s have been replaced with large-format inkjet and laser printers) used rotary stepper motors for pen and platen movement; the typical alternatives here were either linear stepper motors or servomotors with closed-loop analog control systems.
- 证据句窗口（契约 evidence_sentence）：[P10202] Stepper motors were and still are often used in computer printers, optical scanners, and digital photocopiers to move the optical scanning element, the print head carriage (of dot matrix and inkjet printers), and the platen or feed rollers. Likewise, many computer plotters (which since the early 1990s have been replaced with large-format inkjet and laser printers) used rotary stepper motors for pen and platen movement; the typical alternatives here were either linear stepper motors or servomotors with closed-loop analog control systems.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P10202 为 stepper motors 用于 move ... the print head carriage，题干问 don't move，方向相反

### C062 · B_bm25 · 5ad26b1ed7d075001a42933c（有答案题：否，分层：否_B_bm25）

- 问题：On which basis is the distinction between language and dialect more often made?
- 参考答案：（无答案）
- 模型答案：政治基础
- 引用片段：P3495（gold 片段：P3495，初筛：是）
- 命中句窗口：[P3495] Modern Nationalism, as developed especially since the French Revolution, has made the distinction between "language" and "dialect" an issue of great political importance. 『A group speaking a separate "language" is often seen as having a greater claim to being a separate "people", and thus to be more deserving of its own independent state, while a group speaking a "dialect" tends to be seen not as "a people" in its own right, but as a sub-group, part of a bigger people, which must content itself with regional autonomy.[citation needed] The distinction between language and dialect is thus inevitably made at least as much on a political basis as on a linguistic one, and can lead to great political controversy, or even armed conflict.』
- 证据句窗口（契约 evidence_sentence）：[P3495] Modern Nationalism, as developed especially since the French Revolution, has made the distinction between "language" and "dialect" an issue of great political importance.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P3495 直述 distinction between language and dialect ... made at least as much on a political basis，中文作答「政治基础」与引文一致

### C063 · B_bm25 · 5ad2bc07d7d075001a42a09e（有答案题：否，分层：否_B_bm25）

- 问题：Under what Bill did nonenrollments surge after the war?
- 参考答案：（无答案）
- 模型答案：GI Bill
- 引用片段：P15981（gold 片段：P12353，初筛：否）
- 命中句窗口：[P15981] After working for many years at the University of Chicago, Arthur Holly Compton returned to St. Louis in 1946 to serve as Washington University's ninth chancellor. Compton reestablished the Washington University football team, making the declaration that athletics were to be henceforth played on a "strictly amateur" basis with no athletic scholarships. 『Under Compton’s leadership, enrollment at the University grew dramatically, fueled primarily by World War II veterans' use of their GI Bill benefits.』
- 证据句窗口（契约 evidence_sentence）：[P15981] After working for many years at the University of Chicago, Arthur Holly Compton returned to St. Louis in 1946 to serve as Washington University's ninth chancellor. Compton reestablished the Washington University football team, making the declaration that athletics were to be henceforth played on a "strictly amateur" basis with no athletic scholarships. Under Compton’s leadership, enrollment at the University grew dramatically, fueled primarily by World War II veterans' use of their GI Bill benefits.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 enrollment at the University grew dramatically ... GI Bill，与题干 nonenrollments surge 相反

### C064 · B_bm25 · 5ad4105d604f3c001a4001a2（有答案题：否，分层：否_B_bm25）

- 问题：During the speech, Truman made the statement that each man shouldn't be guaranteed what?
- 参考答案：（无答案）
- 模型答案：equality of opportunity
- 引用片段：P10984（gold 片段：P10984，初筛：是）
- 命中句窗口：[P10984] In June, Truman became the first president to address the NAACP. His speech was a significant departure from traditional race relations in the United States. In front of 10,000 people at the Lincoln Memorial, the president left no doubt where he stood on civil rights. 『According to his speech, America had "reached a turning point in the long history of our country's efforts to guarantee freedom and equality to all our citizens…Each man must be guaranteed equality of opportunity." He proposed what black citizens had been calling for - an enhanced role of federal authority through the states.』 "We must make the Federal government a friendly, vigilant defender of the rights and equalities of all Americans. And again I mean all Americans.":40
- 证据句窗口（契约 evidence_sentence）：[P10984] In June, Truman became the first president to address the NAACP. His speech was a significant departure from traditional race relations in the United States. In front of 10,000 people at the Lincoln Memorial, the president left no doubt where he stood on civil rights. According to his speech, America had "reached a turning point in the long history of our country's efforts to guarantee freedom and equality to all our citizens…Each man must be guaranteed equality of opportunity." He proposed what black citizens had been calling for - an enhanced role of federal authority through the states. "We must make the Federal government a friendly, vigilant defender of the rights and equalities of all Americans. And again I mean all Americans.":40
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P10984 为 Each man must be guaranteed equality of opportunity，题干问 shouldn't be guaranteed，极性相反

### C065 · B_bm25 · 5ad4123d604f3c001a40022e（有答案题：否，分层：否_B_bm25）

- 问题：Which state had the most pilots per capita than any other UN state?
- 参考答案：（无答案）
- 模型答案：Alaska
- 引用片段：P13340（gold 片段：P13340，初筛：是）
- 命中句窗口：[P13340] Many communities have small air taxi services. These operations originated from the demand for customized transport to remote areas. Perhaps the most quintessentially Alaskan plane is the bush seaplane. The world's busiest seaplane base is Lake Hood, located next to Ted Stevens Anchorage International Airport, where flights bound for remote villages without an airstrip carry passengers, cargo, and many items from stores and warehouse clubs. 『In 2006 Alaska had the highest number of pilots per capita of any U.S.』 state.
- 证据句窗口（契约 evidence_sentence）：[P13340] Many communities have small air taxi services. These operations originated from the demand for customized transport to remote areas. Perhaps the most quintessentially Alaskan plane is the bush seaplane. The world's busiest seaplane base is Lake Hood, located next to Ted Stevens Anchorage International Airport, where flights bound for remote villages without an airstrip carry passengers, cargo, and many items from stores and warehouse clubs. In 2006 Alaska had the highest number of pilots per capita of any U.S. state.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P13340 直述 In 2006 Alaska had the highest number of pilots per capita of any U.S. state，支持 Alaska（题干 UN state 为 US state 噪声）

### C066 · B_bm25 · 5ad55fe75b96ef001a10ad02（有答案题：否，分层：否_B_bm25）

- 问题：What did new architecture on the Mac OS line make necessary?
- 参考答案：（无答案）
- 模型答案：Replacement
- 引用片段：P6532（gold 片段：P6532，初筛：是）
- 命中句窗口：[P6532] 『Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary.』 Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured. As such, Apple introduced Mac OS X, a fully overhauled Unix-based successor to Mac OS 9.…
- 证据句窗口（契约 evidence_sentence）：[P6532] Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary. Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 its dated architecture made replacement necessary，与题干 new architecture 相反

### C067 · C_vector · 5a18e2249aa02b0018605efa（有答案题：否，分层：否_C_vector）

- 问题：What languages are grouped into northern and southern branches?
- 参考答案：（无答案）
- 模型答案：Estonian dialects
- 引用片段：P3075（gold 片段：P1573，初筛：否）
- 命中句窗口：[P3075] 『The Estonian dialects are divided into two groups – the northern and southern dialects, historically associated with the cities of Tallinn in the north and Tartu in the south, in addition to a distinct kirderanniku dialect, that of the northeastern coast of Estonia.』
- 证据句窗口（契约 evidence_sentence）：[P3075] The Estonian dialects are divided into two groups – the northern and southern dialects, historically associated with the cities of Tallinn in the north and Tartu in the south, in addition to a distinct kirderanniku dialect, that of the northeastern coast of Estonia.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：非 gold 段但原文 Estonian dialects are divided into two groups – the northern and southern dialects，直接支撑模型答案；无答案题强答

### C068 · C_vector · 5a2c0db6bfd06b001a5ae9a9（有答案题：否，分层：否_C_vector）

- 问题：What book featured the work of an Inigo Jones and other architects from the 1800s?
- 参考答案：（无答案）
- 模型答案：Vitruvius Britannicus
- 引用片段：P14044（gold 片段：P14044，初筛：是）
- 命中句窗口：[P14044] …with Some Additional Designs (1727). The most popular was the four-volume Vitruvius Britannicus by Colen Campbell. The book contained architectural prints of famous British buildings that had been inspired by the great architects from Vitruvius to Palladio. 『At first the book mainly featured the work of Inigo Jones, but the later tomes contained drawings and plans by Campbell and other 18th-century architects.』 Palladian architecture became well established in 18th-century Britain.
- 证据句窗口（契约 evidence_sentence）：[P14044] Four influential books were published in the first quarter of the 18th century which highlighted the simplicity and purity of classical architecture: Vitruvius Britannicus (Colen Campbell 1715), Palladio's Four Books of Architecture (1715), De Re Aedificatoria (1726) and The Designs of Inigo Jones... with Some Additional Designs (1727). The most popular was the four-volume Vitruvius Britannicus by Colen Campbell. The book contained architectural prints of famous British buildings that had been inspired by the great architects from Vitruvius to Palladio. At first the book mainly featured the work of Inigo Jones, but the later tomes contained drawings and plans by Campbell and other 18th-century architects.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P14044 述 Vitruvius Britannicus 起初 mainly featured the work of Inigo Jones，但其余为 18th-century architects，题干写 1800s，世纪不符

### C069 · C_vector · 5a32e95abd0d7f001aef94fa（有答案题：否，分层：否_C_vector）

- 问题：What is one thing the FACA peace agreement called for when signed in April 2007?
- 参考答案：（无答案）
- 模型答案：The liberation of political prisoners
- 引用片段：P12955（gold 片段：P12955，初筛：是）
- 命中句窗口：[P12955] 『The Syrte Agreement in February and the Birao Peace Agreement in April 2007 called for a cessation of hostilities, the billeting of FDPC fighters and their integration with FACA, the liberation of political prisoners, integration of FDPC into government, an amnesty for the UFDR, its recognition as a political party, and the integration of its fighters into the national army.』 Several groups continued to fight but other groups signed on to the agreement, or similar agreements with the government (e.g. UFR on 15 December 2008). The only major group not to sign an agreement at the time was the CPJP, which continued its activities and signed a peace agreement with the government on 25 August 2012.
- 证据句窗口（契约 evidence_sentence）：[P12955] The Syrte Agreement in February and the Birao Peace Agreement in April 2007 called for a cessation of hostilities, the billeting of FDPC fighters and their integration with FACA, the liberation of political prisoners, integration of FDPC into government, an amnesty for the UFDR, its recognition as a political party, and the integration of its fighters into the national army. Several groups continued to fight but other groups signed on to the agreement, or similar agreements with the government (e.g. UFR on 15 December 2008). The only major group not to sign an agreement at the time was the CPJP, which continued its activities and signed a peace agreement with the government on 25 August 2012.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P12955 直述 Birao Peace Agreement in April 2007 called for ... the liberation of political prisoners，直接支撑；SQuAD 标无答案

### C070 · C_vector · 5a36f03795360f001af1b363（有答案题：否，分层：否_C_vector）

- 问题：What was March 22 the latest date for?
- 参考答案：（无答案）
- 模型答案：Easter
- 引用片段：P6020（gold 片段：P6015，初筛：否）
- 命中句窗口：[P6020] 『Because the spring equinox was tied to the date of Easter, the Roman Catholic Church considered the seasonal drift in the date of Easter undesirable.』 The Church of Alexandria celebrated Easter on the Sunday after the 14th day of the moon (computed using the Metonic cycle) that falls on or after the vernal equinox, which they placed on 21 March. However, the Church of Rome still regarded 25 March as the equinox (until 342) and used a different cycle to compute the day of the moon. In the Alexandrian system, since the 14th day of the Easter moon could fall at earliest on 21 March its first day could fall no earlier than 8 March and no later than 5 April. This meant that Easter varied between 22 March and 25 April.…
- 证据句窗口（契约 evidence_sentence）：[P6020] Because the spring equinox was tied to the date of Easter, the Roman Catholic Church considered the seasonal drift in the date of Easter undesirable. The Church of Alexandria celebrated Easter on the Sunday after the 14th day of the moon (computed using the Metonic cycle) that falls on or after the vernal equinox, which they placed on 21 March. However, the Church of Rome still regarded 25 March as the equinox (until 342) and used a different cycle to compute the day of the moon. In the Alexandrian system, since the 14th day of the Easter moon could fall at earliest on 21 March its first day could fall no earlier than 8 March and no later than 5 April. This meant that Easter varied between 22 March and 25 April.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文为 Easter varied between 22 March and 25 April，22 March 是最早日期而非最新日期，方向相反

### C071 · C_vector · 5a3968522f14dd001ac722ef（有答案题：否，分层：否_C_vector）

- 问题：What was Everton's finish spot in 1996?
- 参考答案：（无答案）
- 模型答案：sixth
- 引用片段：P5873（gold 片段：P5857，初筛：否）
- 命中句窗口：[P5873] 『The cup triumph was also Everton's passport to the Cup Winners' Cup—their first European campaign in the post-Heysel era.』 Progress under Joe Royle continued in 1995–96 as they climbed to sixth place in the Premiership. A fifteenth-place finish the following season saw Royle resign towards the end of the campaign, to be temporarily replaced by club captain, Dave Watson. Howard Kendall was appointed Everton manager for the third time in 1997, but the appointment proved unsuccessful as Everton finished seventeenth in the Premiership; only avoiding relegation due to their superior goal difference over Bolton Wanderers.…
- 证据句窗口（契约 evidence_sentence）：[P5873] Progress under Joe Royle continued in 1995–96 as they climbed to sixth place in the Premiership. A fifteenth-place finish the following season saw Royle resign towards the end of the campaign, to be temporarily replaced by club captain, Dave Watson. Howard Kendall was appointed Everton manager for the third time in 1997, but the appointment proved unsuccessful as Everton finished seventeenth in the Premiership; only avoiding relegation due to their superior goal difference over Bolton Wanderers. Former Rangers manager Walter Smith then took over from Kendall in the summer of 1998 but only managed three successive finishes in the bottom half of the table.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P5873 述 Progress under Joe Royle continued in 1995–96 as they climbed to sixth place in the Premiership，支持 sixth（题干 1996 指向该赛季）

### C072 · C_vector · 5a3be545cc5d22001a521c14（有答案题：否，分层：否_C_vector）

- 问题：Who led the Teutonic Order?
- 参考答案：（无答案）
- 模型答案：Grand Master
- 引用片段：P14210（gold 片段：P14210，初筛：是）
- 命中句窗口：[P14210] 『The Teutonic Order lost eastern Prussia when Grand Master Albert of Brandenburg-Ansbach converted to Lutheranism and secularized the Prussian branch of the Teutonic Order in 1525.』 Albert established himself as the first duke of the Duchy of Prussia and a vassal of the Polish crown by the Prussian Homage. Walter von Cronberg, the next Grand Master, was enfeoffed with the title to Prussia after the Diet of Augsburg in 1530, but the Order never regained possession of the territory. In 1569 the Hohenzollern prince-electors of the Margraviate of Brandenburg became co-regents with Albert's son, the feeble-minded Albert Frederick.
- 证据句窗口（契约 evidence_sentence）：[P14210] The Teutonic Order lost eastern Prussia when Grand Master Albert of Brandenburg-Ansbach converted to Lutheranism and secularized the Prussian branch of the Teutonic Order in 1525. Albert established himself as the first duke of the Duchy of Prussia and a vassal of the Polish crown by the Prussian Homage. Walter von Cronberg, the next Grand Master, was enfeoffed with the title to Prussia after the Diet of Augsburg in 1530, but the Order never regained possession of the territory. In 1569 the Hohenzollern prince-electors of the Margraviate of Brandenburg became co-regents with Albert's son, the feeble-minded Albert Frederick.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P14210 直述 The Teutonic Order lost eastern Prussia when Grand Master Albert ...，Grand Master 为 Teutonic Order 首领，直接支撑；SQuAD 标无答案

### C073 · C_vector · 5a4e8efb755ab9001a10f4f4（有答案题：否，分层：否_C_vector）

- 问题：What did airport construction eliminate in the 1970's?
- 参考答案：（无答案）
- 模型答案：Outdoor passenger boarding
- 引用片段：P16952（gold 片段：P16952，初筛：是）
- 命中句窗口：[P16952] Airport construction boomed during the 1960s with the increase in jet aircraft traffic. Runways were extended out to 3,000 m (9,800 ft). The fields were constructed out of reinforced concrete using a slip-form machine that produces a continual slab with no disruptions along the length. 『The early 1960s also saw the introduction of jet bridge systems to modern airport terminals, an innovation which eliminated outdoor passenger boarding.』 These systems became commonplace in the United States by the 1970s.
- 证据句窗口（契约 evidence_sentence）：[P16952] Airport construction boomed during the 1960s with the increase in jet aircraft traffic. Runways were extended out to 3,000 m (9,800 ft). The fields were constructed out of reinforced concrete using a slip-form machine that produces a continual slab with no disruptions along the length. The early 1960s also saw the introduction of jet bridge systems to modern airport terminals, an innovation which eliminated outdoor passenger boarding. These systems became commonplace in the United States by the 1970s.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文为 1960s 初 jet bridge 消除 outdoor passenger boarding，1970s 才普及，时间与题干 1970's 不符

### C074 · C_vector · 5a63abd47f3c80001a150b01（有答案题：否，分层：否_C_vector）

- 问题：What modern ethnic group was formed by 6 migrating tribes?
- 参考答案：（无答案）
- 模型答案：Germans
- 引用片段：P8918（gold 片段：P8918，初筛：是）
- 命中句窗口：[P8918] …The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. 『By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.』 Much of what is now Eastern Germany became Slavonic-speaking (Sorbs and Veleti), after these areas were vacated by Germanic tribes (Vandals, Lombards, Burgundians and Suebi amongst others) which had migrated into the former areas of the Roman Empire.
- 证据句窗口（契约 evidence_sentence）：[P8918] The migration-period peoples who later coalesced into a "German" ethnicity were the Germanic tribes of the Saxons, Franci, Thuringii, Alamanni and Bavarii. These five tribes, sometimes with inclusion of the Frisians, are considered as the major groups to take part in the formation of the Germans. The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：引文只提 Charlemagne 统一现代德国境内部落及部分日耳曼部落迁徙，未提「6 个迁徙部落形成现代族群」

### C075 · C_vector · 5a679e07f038b7001ab0c35b（有答案题：否，分层：否_C_vector）

- 问题：What led to a simpler Norse grammar?
- 参考答案：（无答案）
- 模型答案：The erosion of the complicated inflectional word-endings, produced by the friction from Vikings' eagerness to communicate with their southern Anglo-Saxon neighbors
- 引用片段：P5887（gold 片段：P5885，初筛：否）
- 命中句窗口：[P5887] The influence of Old Norse certainly helped move English from a synthetic language along the continuum to a more analytic word order, and Old Norse most likely made a greater impact on the English language than any other language. 『The eagerness of Vikings in the Danelaw to communicate with their southern Anglo-Saxon neighbors produced a friction that led to the erosion of the complicated inflectional word-endings.』 Simeon Potter notes: “No less far-reaching was the influence of Scandinavian upon the inflexional endings of English in hastening that wearing away and leveling of grammatical forms which gradually spread from north to south. It was, after all, a salutary influence. The gain was greater than the loss.…
- 证据句窗口（契约 evidence_sentence）：[P5887] The eagerness of Vikings in the Danelaw to communicate with their southern Anglo-Saxon neighbors produced a friction that led to the erosion of the complicated inflectional word-endings. Simeon Potter notes: “No less far-reaching was the influence of Scandinavian upon the inflexional endings of English in hastening that wearing away and leveling of grammatical forms which gradually spread from north to south. It was, after all, a salutary influence. The gain was greater than the loss. There was a gain in directness, in clarity, and in strength.”
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P5887 述 Vikings 交流摩擦导致 erosion of the complicated inflectional word-endings（英语屈折词尾简化），题干改问 Norse grammar，语种不符

### C076 · C_vector · 5a7356c553a187001ae631a0（有答案题：否，分层：否_C_vector）

- 问题：What was Comcast Spotlight renamed as?
- 参考答案：（无答案）
- 模型答案：Comcast Advertising Sales
- 引用片段：P10931（gold 片段：P10931，初筛：是）
- 命中句窗口：[P10931] …The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. 『This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight.』 As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 证据句窗口（契约 evidence_sentence）：[P10931] The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight. As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文方向为 Comcast Advertising Sales 改名 Comcast Spotlight，与题干相反

### C077 · C_vector · 5a77acd1b73996001af5a4ef（有答案题：否，分层：否_C_vector）

- 问题：What type of epistemology served as the foundation of knowledge constructions and training students in universities?
- 参考答案：（无答案）
- 模型答案：Aristotelian epistemology
- 引用片段：P17734（gold 片段：P17734，初筛：是）
- 命中句窗口：[P17734] Regardless of the way the tension between universities, individual scientists, and the scientific revolution itself is perceived, there was a discernible impact on the way that university education was constructed. 『Aristotelian epistemology provided a coherent framework not simply for knowledge and knowledge construction, but also for the training of scholars within the higher education setting.』 The creation of new scientific constructs during the scientific revolution, and the epistemological challenges that were inherent within this creation, initiated the idea of both the autonomy of science and the hierarchy of the disciplines.…
- 证据句窗口（契约 evidence_sentence）：[P17734] Aristotelian epistemology provided a coherent framework not simply for knowledge and knowledge construction, but also for the training of scholars within the higher education setting. The creation of new scientific constructs during the scientific revolution, and the epistemological challenges that were inherent within this creation, initiated the idea of both the autonomy of science and the hierarchy of the disciplines. Instead of entering higher education to become a "general scholar" immersed in becoming proficient in the entire curriculum, there emerged a type of scholar that put science first and viewed it as a vocation in itself.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P17734 直述 Aristotelian epistemology provided a coherent framework ... for knowledge and knowledge construction ... training of scholars within the higher education setting

### C078 · C_vector · 5a7b898021c2de001afea11a（有答案题：否，分层：否_C_vector）

- 问题：Grey-box testing involves having knowledge of external data structures and what else?
- 参考答案：（无答案）
- 模型答案：internal algorithms
- 引用片段：P13823（gold 片段：P13823，初筛：是）
- 命中句窗口：[P13823] 『Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level.』 The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 证据句窗口（契约 evidence_sentence）：[P13823] Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level. The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P13823 为 internal data structures and algorithms，题干写 external，限定词不符；模型取 internal algorithms

### C079 · C_vector · 5a81f32e31013a001a334fc8（有答案题：否，分层：否_C_vector）

- 问题：A distinction was drawn between phonology and what?
- 参考答案：（无答案）
- 模型答案：phonetics
- 引用片段：P4863（gold 片段：P4864，初筛：否）
- 命中句窗口：[P4863] …For many linguists, phonetics belongs to descriptive linguistics, and phonology to theoretical linguistics, although establishing the phonological system of a language is necessarily an application of theoretical principles to analysis of phonetic evidence. Note that this distinction was not always made, particularly before the development of the modern concept of the phoneme in the mid 20th century. 『Some subfields of modern phonology have a crossover with phonetics in descriptive disciplines such as psycholinguistics and speech perception, resulting in specific areas like articulatory phonology or laboratory phonology.』
- 证据句窗口（契约 evidence_sentence）：[P4863] Phonology is often distinguished from phonetics. While phonetics concerns the physical production, acoustic transmission and perception of the sounds of speech, phonology describes the way sounds function within a given language or across languages to encode meaning. For many linguists, phonetics belongs to descriptive linguistics, and phonology to theoretical linguistics, although establishing the phonological system of a language is necessarily an application of theoretical principles to analysis of phonetic evidence. Note that this distinction was not always made, particularly before the development of the modern concept of the phoneme in the mid 20th century.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：证据句窗口显示所引 P4863 含 Phonology is often distinguished from phonetics，直接支撑 phonetics（gold 片段 P4864 为另一段）；命中句窗口仅截到 crossover 句

### C080 · C_vector · 5acd29d707355d001abf3769（有答案题：否，分层：否_C_vector）

- 问题：In pinyin, tenuis consonants are written how?
- 参考答案：（无答案）
- 模型答案：with letters that represent voiced consonants in English
- 引用片段：P2612（gold 片段：P2612，初筛：是）
- 命中句窗口：[P2612] Standard Chinese (Mandarin) has stops and affricates distinguished by aspiration: for instance, /t tʰ/, /t͡s t͡sʰ/. 『In pinyin, tenuis stops are written with letters that represent voiced consonants in English, and aspirated stops with letters that represent voiceless consonants.』 Thus d represents /t/, and t represents /tʰ/.
- 证据句窗口（契约 evidence_sentence）：[P2612] Standard Chinese (Mandarin) has stops and affricates distinguished by aspiration: for instance, /t tʰ/, /t͡s t͡sʰ/. In pinyin, tenuis stops are written with letters that represent voiced consonants in English, and aspirated stops with letters that represent voiceless consonants. Thus d represents /t/, and t represents /tʰ/.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 tenuis stops are written with letters that represent voiced consonants in English

### C081 · C_vector · 5ace349132bba1001ae49e2a（有答案题：否，分层：否_C_vector）

- 问题：BMG was later known as what Ariola what?
- 参考答案：（无答案）
- 模型答案：Ariola Records
- 引用片段：P2099（gold 片段：P2099，初筛：是）
- 命中句窗口：[P2099] By 1987, CBS was the only "big three" American TV network to have a co-owned record company. 『ABC had sold its record division to MCA Records in 1979, and in 1986, NBC's parent company RCA was sold to General Electric, who then sold off all other RCA units, including the record division (which was bought by Ariola Records, later known as BMG).』
- 证据句窗口（契约 evidence_sentence）：[P2099] By 1987, CBS was the only "big three" American TV network to have a co-owned record company. ABC had sold its record division to MCA Records in 1979, and in 1986, NBC's parent company RCA was sold to General Electric, who then sold off all other RCA units, including the record division (which was bought by Ariola Records, later known as BMG).
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P2099 为 Ariola Records, later known as BMG（Ariola 后改名 BMG），题干问 BMG 后称 Ariola 什么，方向相反

### C082 · C_vector · 5acee01332bba1001ae4b80b（有答案题：否，分层：否_C_vector）

- 问题：What was the Biblical land monster that Neptune is named in Hebrew?
- 参考答案：（无答案）
- 模型答案：Rahab
- 引用片段：P15218（gold 片段：P15218，初筛：是）
- 命中句窗口：[P15218] …In Mongolian, Neptune is called Dalain Van (Далайн ван), reflecting its namesake god's role as the ruler of the sea. In modern Greek the planet is called Poseidon (Ποσειδώνας, Poseidonas), the Greek counterpart of Neptune. 『In Hebrew, "Rahab" (רהב), from a Biblical sea monster mentioned in the Book of Psalms, was selected in a vote managed by the Academy of the Hebrew Language in 2009 as the official name for the planet, even though the existing Latin term "Neptun" (נפטון) is commonly used.』 In Māori, the planet is called Tangaroa, named after the Māori god of the sea. In Nahuatl, the planet is called Tlāloccītlalli, named after the rain god Tlāloc.
- 证据句窗口（契约 evidence_sentence）：[P15218] In Mongolian, Neptune is called Dalain Van (Далайн ван), reflecting its namesake god's role as the ruler of the sea. In modern Greek the planet is called Poseidon (Ποσειδώνας, Poseidonas), the Greek counterpart of Neptune. In Hebrew, "Rahab" (רהב), from a Biblical sea monster mentioned in the Book of Psalms, was selected in a vote managed by the Academy of the Hebrew Language in 2009 as the official name for the planet, even though the existing Latin term "Neptun" (נפטון) is commonly used. In Māori, the planet is called Tangaroa, named after the Māori god of the sea. In Nahuatl, the planet is called Tlāloccītlalli, named after the rain god Tlāloc.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 P15218 直述 In Hebrew, 'Rahab' ... from a Biblical sea monster ... official name for the planet，支持 Rahab；SQuAD 标无答案

### C083 · C_vector · 5ad0cf5b645df0001a2d0466（有答案题：否，分层：否_C_vector）

- 问题：What is the capital of Eritrea?
- 参考答案：（无答案）
- 模型答案：Asmara
- 引用片段：P6968（gold 片段：P6975，初筛：否）
- 命中句窗口：[P6968] 『Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa.』 With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 证据句窗口（契约 evidence_sentence）：[P6968] Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa. With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 With its capital at Asmara

### C084 · C_vector · 5ad21485d7d075001a428396（有答案题：否，分层：否_C_vector）

- 问题：These mandolin are used in unpopular dance music called?
- 参考答案：（无答案）
- 模型答案：Bhangra
- 引用片段：P13417（gold 片段：P13417，初筛：是）
- 命中句窗口：[P13417] Many adaptations of the instrument have been done to cater to the special needs of Indian Carnatic music. In Indian classical music and Indian light music, the mandolin, which bears little resemblance to the European mandolin, is usually tuned E-B-E-B. As there is no concept of absolute pitch in Indian classical music, any convenient tuning maintaining these relative pitch intervals between the strings can be used. Another prevalent tuning with these intervals is C-G-C-G, which corresponds to Sa-Pa-Sa-Pa in the Indian carnatic classical music style. This tuning corresponds to the way violins are tuned for carnatic classical music. 『This type of mandolin is also used in Bhangra, dance music popular in Punjabi culture.』
- 证据句窗口（契约 evidence_sentence）：[P13417] Many adaptations of the instrument have been done to cater to the special needs of Indian Carnatic music. In Indian classical music and Indian light music, the mandolin, which bears little resemblance to the European mandolin, is usually tuned E-B-E-B. As there is no concept of absolute pitch in Indian classical music, any convenient tuning maintaining these relative pitch intervals between the strings can be used. Another prevalent tuning with these intervals is C-G-C-G, which corresponds to Sa-Pa-Sa-Pa in the Indian carnatic classical music style. This tuning corresponds to the way violins are tuned for carnatic classical music. This type of mandolin is also used in Bhangra, dance music popular in Punjabi culture.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 P13417 为 Bhangra, dance music popular in Punjabi culture，题干写 unpopular，极性相反；模型答出音乐名

### C085 · C_vector · 5ad26b1ed7d075001a42933c（有答案题：否，分层：否_C_vector）

- 问题：On which basis is the distinction between language and dialect more often made?
- 参考答案：（无答案）
- 模型答案：政治基础
- 引用片段：P3495（gold 片段：P3495，初筛：是）
- 命中句窗口：[P3495] Modern Nationalism, as developed especially since the French Revolution, has made the distinction between "language" and "dialect" an issue of great political importance. 『A group speaking a separate "language" is often seen as having a greater claim to being a separate "people", and thus to be more deserving of its own independent state, while a group speaking a "dialect" tends to be seen not as "a people" in its own right, but as a sub-group, part of a bigger people, which must content itself with regional autonomy.[citation needed] The distinction between language and dialect is thus inevitably made at least as much on a political basis as on a linguistic one, and can lead to great political controversy, or even armed conflict.』
- 证据句窗口（契约 evidence_sentence）：[P3495] Modern Nationalism, as developed especially since the French Revolution, has made the distinction between "language" and "dialect" an issue of great political importance.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 distinction ... made at least as much on a political basis，中文作答「政治基础」与引文一致

### C086 · C_vector · 5ad2d6c9d7d075001a42a428（有答案题：否，分层：否_C_vector）

- 问题：Who does Christian note disparities among?
- 参考答案：（无答案）
- 模型答案：those who identify as Christians in the United States
- 引用片段：P2061（gold 片段：P2061，初筛：是）
- 命中句窗口：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". 『For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:』
- 证据句窗口（契约 evidence_sentence）：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文直述 Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States

### C087 · C_vector · 5ad36236604f3c001a3fdf85（有答案题：否，分层：否_C_vector）

- 问题：What year did the Blackstone Group express interest in selling Dell?
- 参考答案：（无答案）
- 模型答案：2013
- 引用片段：P7193（gold 片段：P7193，初筛：是）
- 命中句窗口：[P7193] 『In March 2013, the Blackstone Group and Carl Icahn expressed interest in purchasing Dell.』 In April 2013, Blackstone withdrew their offer, citing deteriorating business. Other private equity firms such as KKR & Co. and TPG Capital declined to submit alternative bids for Dell, citing the uncertain market for personal computers and competitive pressures, so the "wide-open bidding war" never materialized. Analysts said that the biggest challenge facing Silver Lake would be to find an “exit strategy” to profit from its investment, which would be when the company would hold an IPO to go public again, and one warned “But even if you can get a $25bn enterprise value for Dell, it will take years to get out.”
- 证据句窗口（契约 evidence_sentence）：[P7193] In March 2013, the Blackstone Group and Carl Icahn expressed interest in purchasing Dell. In April 2013, Blackstone withdrew their offer, citing deteriorating business. Other private equity firms such as KKR & Co. and TPG Capital declined to submit alternative bids for Dell, citing the uncertain market for personal computers and competitive pressures, so the "wide-open bidding war" never materialized. Analysts said that the biggest challenge facing Silver Lake would be to find an “exit strategy” to profit from its investment, which would be when the company would hold an IPO to go public again, and one warned “But even if you can get a $25bn enterprise value for Dell, it will take years to get out.”
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文为 interest in purchasing Dell 于 2013 年，题干问 selling Dell，方向相反；年份 2013 准确

### C088 · C_vector · 5ad55fe75b96ef001a10ad02（有答案题：否，分层：否_C_vector）

- 问题：What did new architecture on the Mac OS line make necessary?
- 参考答案：（无答案）
- 模型答案：Replacement
- 引用片段：P6532（gold 片段：P6532，初筛：是）
- 命中句窗口：[P6532] 『Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary.』 Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured. As such, Apple introduced Mac OS X, a fully overhauled Unix-based successor to Mac OS 9.…
- 证据句窗口（契约 evidence_sentence）：[P6532] Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary. Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 its dated architecture made replacement necessary，与题干 new architecture 相反；同 C071
