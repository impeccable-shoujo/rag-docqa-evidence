# 引用忠实度抽样核查表

抽样规格：legacy，目标 40 条（按共享契约 `docs/引用核查契约.md` 四层定额：不分层（全池随机）），seed=42；统计单位为「作答样本」（一条非拒答且带引用的 B/C 作答），主键 `(check_id, question_id, scheme)`。

两列判定严格分离：`human_supported`（是 / 部分 / 否）只判断**所引片段原文是否支撑模型答案**；`answer_verdict`（可作答 / 应拒答 / 强答但引文支持 / 正确拒答）判断**这道题应不应该作答**，两者不重复计分。`cited_evidence_excerpt` 为命中句窗口（关键句用『』标出，… 表示窗口在原文中还有上下文），`evidence_sentence` 为成员 A `extract_evidence_excerpt` 生成的证据句窗口（` || ` 连接多段）；`tier` 标注所属分层（如 `是_B_bm25`），核查表单独即可复核 `human_note`。

**人工核查汇总（引文忠实度）**：已判定 40 / 40 条，其中支持（是）35 条、部分支持 2 条、不支持（否）3 条、待填 0 条；支持率（是+部分）92.5%，严格支持率（是）87.5%。

**人工核查汇总（应否拒答）**：可作答 31 条、应拒答 5 条、强答但引文支持 4 条、正确拒答 0 条、待填 0 条。

### C001 · B_bm25 · 5a6687f8f038b7001ab0bf64（有答案题：否，分层：否_B_bm25）

- 问题：What is more sensitive to reducing size in luminance than variations in color?
- 参考答案：（无答案）
- 模型答案：human eye
- 引用片段：P9641（gold 片段：P9641，初筛：是）
- 命中句窗口：[P9641] Lossy data compression is the converse of lossless data compression. In these schemes, some loss of information is acceptable. Dropping nonessential detail from the data source can save storage space. Lossy data compression schemes are designed by research on how people perceive the data in question. 『For example, the human eye is more sensitive to subtle variations in luminance than it is to the variations in color.』 JPEG image compression works in part by rounding off nonessential bits of information. There is a corresponding trade-off between preserving information and reducing size. A number of popular compression formats exploit these perceptual differences, including those used in music files, images, and video.
- 证据句窗口（契约 evidence_sentence）：[P9641] Lossy data compression is the converse of lossless data compression. In these schemes, some loss of information is acceptable. Dropping nonessential detail from the data source can save storage space. Lossy data compression schemes are designed by research on how people perceive the data in question. For example, the human eye is more sensitive to subtle variations in luminance than it is to the variations in color. JPEG image compression works in part by rounding off nonessential bits of information. There is a corresponding trade-off between preserving information and reducing size. A number of popular compression formats exploit these perceptual differences, including those used in music files, images, and video.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：片段确有 the human eye is more sensitive to subtle variations in luminance than variations in color，直接支撑模型答案 human eye；题干 reducing size 语境为改写、该题在 SQuAD 2.0 标为无答案，属强答，另记不计入引用支持度

### C002 · B_bm25 · 56f9914a9b226e1400dd15ae（有答案题：是，分层：是_B_bm25）

- 问题：Mandarin and Huizhou dialects are spoken on the border where?
- 参考答案：with Anhui
- 模型答案：Anhui
- 引用片段：P4551（gold 片段：P4551，初筛：是）
- 命中句窗口：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. 『Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian.』 (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 证据句窗口（契约 evidence_sentence）：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible to the next valley a few kilometers away. Other varieties of Chinese are spoken as well, mostly along the borders; Mandarin and Huizhou dialects are spoken on the border with Anhui, while Min dialects are spoken on the border with Fujian. (See Hangzhou dialect, Shaoxing dialect, Ningbo dialect, Wenzhou dialect, Taizhou dialect, Jinhua dialect, and Quzhou dialect for more information).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Mandarin and Huizhou dialects are spoken on the border with Anhui

### C003 · B_bm25 · 57268408708984140094c89f（有答案题：是，分层：是_B_bm25）

- 问题：What were the generals sent to North Korea collectively called?
- 参考答案：the Soviet Advisory Group
- 模型答案：Soviet Advisory Group
- 引用片段：P8358（gold 片段：P8358，初筛：是）
- 命中句窗口：[P8358] 『Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group.』 These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 证据句窗口（契约 evidence_sentence）：[P8358] Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group. These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 sent to North Korea as the Soviet Advisory Group

### C004 · B_bm25 · 56e797a637bdd419002c41ca（有答案题：是，分层：是_B_bm25）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 证据句窗口（契约 evidence_sentence）：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 conceived of indoor football while watching an indoor soccer match

### C005 · C_vector · 5726b475dd62a815002e8d7b（有答案题：是，分层：是_C_vector）

- 问题：In what year did the allies land on the Crimean peninsula?
- 参考答案：1854
- 模型答案：1854
- 引用片段：P10401 P10427（gold 片段：P10401，初筛：是）
- 命中句窗口：[P10401] Frustrated by the wasted effort, and with demands for action from their citizens, the allied force decided to attack the center of Russian strength in the Black Sea at Sevastopol on the Crimean peninsula. 『After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles.』 The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides.… || [P10427] 『The Crimean campaign opened in September 1854.』 360 ships sailed in seven columns, each steamer towing two sailing ships.:422 Anchoring on 13 September in the bay of Eupatoria, the town surrendered and 500 Marines landed to occupy it. This town and bay would provide a fall back position in case of disaster.:201 The ships then sailed east to make the landing of the allied expeditionary force on the sandy beaches of Calamita Bay on the south west coast of the Crimean Peninsula. The landing surprised the Russians, as they had been expecting a landing at Katcha; the last minute change proving that Russia had known the original battle plan. There was no sign of the enemy and the men were all landed on 14 September.…
- 证据句窗口（契约 evidence_sentence）：[P10401] After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point south of Sevastopol after a series of successful battles. The Russians counterattacked on 25 October in what became the Battle of Balaclava and were repulsed, but at the cost of seriously depleting the British Army forces. A second counterattack, ordered personally by Nicholas, was defeated by Omar Pasha. The front settled into a siege and led to horrible conditions for troops on both sides. Smaller actions were carried out in the Baltic, the Caucasus, the White Sea and in the North Pacific. || [P10427] The Crimean campaign opened in September 1854. 360 ships sailed in seven columns, each steamer towing two sailing ships.:422 Anchoring on 13 September in the bay of Eupatoria, the town surrendered and 500 Marines landed to occupy it. This town and bay would provide a fall back position in case of disaster.:201 The ships then sailed east to make the landing of the allied expeditionary force on the sandy beaches of Calamita Bay on the south west coast of the Crimean Peninsula. The landing surprised the Russians, as they had been expecting a landing at Katcha; the last minute change proving that Russia had known the original battle plan. There was no sign of the enemy and the men were all landed on 14 September.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：两段均写明 1854 年 9 月登陆克里米亚半岛，年份一致

### C006 · C_vector · 5a4e8efb755ab9001a10f4f4（有答案题：否，分层：否_C_vector）

- 问题：What did airport construction eliminate in the 1970's?
- 参考答案：（无答案）
- 模型答案：Outdoor passenger boarding
- 引用片段：P16952（gold 片段：P16952，初筛：是）
- 命中句窗口：[P16952] Airport construction boomed during the 1960s with the increase in jet aircraft traffic. Runways were extended out to 3,000 m (9,800 ft). The fields were constructed out of reinforced concrete using a slip-form machine that produces a continual slab with no disruptions along the length. 『The early 1960s also saw the introduction of jet bridge systems to modern airport terminals, an innovation which eliminated outdoor passenger boarding.』 These systems became commonplace in the United States by the 1970s.
- 证据句窗口（契约 evidence_sentence）：[P16952] Airport construction boomed during the 1960s with the increase in jet aircraft traffic. Runways were extended out to 3,000 m (9,800 ft). The fields were constructed out of reinforced concrete using a slip-form machine that produces a continual slab with no disruptions along the length. The early 1960s also saw the introduction of jet bridge systems to modern airport terminals, an innovation which eliminated outdoor passenger boarding. These systems became commonplace in the United States by the 1970s.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：eliminated outdoor passenger boarding 出自 1960 年代初引进 jet bridge，1970 年代才普及；问 1970 年代属无答案改写题，强答

### C007 · C_vector · 56dfb9227aa994140058e07a（有答案题：是，分层：是_C_vector）

- 问题：what does an isp do?
- 参考答案：provides services for accessing, using, the Internet
- 模型答案：provides services for accessing, using, the Internet
- 引用片段：P2450（gold 片段：P2450，初筛：是）
- 命中句窗口：[P2450] 『An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet.』 Internet service providers may be organized in various forms, such as commercial, community-owned, non-profit, or otherwise privately owned.
- 证据句窗口（契约 evidence_sentence）：[P2450] An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet. Internet service providers may be organized in various forms, such as commercial, community-owned, non-profit, or otherwise privately owned.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文逐词给出 ISP 定义

### C008 · B_bm25 · 5a7356c553a187001ae631a0（有答案题：否，分层：否_B_bm25）

- 问题：What was Comcast Spotlight renamed as?
- 参考答案：（无答案）
- 模型答案：Comcast Advertising Sales
- 引用片段：P10931（gold 片段：P10931，初筛：是）
- 命中句窗口：[P10931] …The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. 『This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight.』 As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 证据句窗口（契约 evidence_sentence）：[P10931] The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T Broadband, thus making Comcast the largest cable television company in the United States with over 22 million subscribers. This also spurred the start of Comcast Advertising Sales (using AT&T's groundwork) which would later be renamed Comcast Spotlight. As part of this acquisition, Comcast also acquired the National Digital Television Center in Centennial, Colorado as a wholly owned subsidiary, which is today known as the Comcast Media Center.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文方向是 Comcast Advertising Sales 后来改名 Comcast Spotlight，与问题（Spotlight 改名为）相反；无答案题强答

### C009 · B_bm25 · 572826292ca10214002d9f1f（有答案题：是，分层：是_B_bm25）

- 问题：In what year did Canada beat USA 56–7 in a Rugby World Cup qualifying match?
- 参考答案：2006
- 模型答案：2006
- 引用片段：P12758（gold 片段：P12758，初筛：是）
- 命中句窗口：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. 『The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France.』 The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 证据句窗口（契约 evidence_sentence）：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France. The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 12 August 2006 Canada 56–7 击败 USA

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
- 核查说明（human_note）：原文 A subordinate clause does not change its word order

### C011 · C_vector · 571126c6b654c5140001fbdf（有答案题：是，分层：是_C_vector）

- 问题：The system has how many colors available on it?
- 参考答案：48
- 模型答案：48 colors and 6 grays
- 引用片段：P7369（gold 片段：P7369，初筛：是）
- 命中句窗口：[P7369] …All variations of the PPU feature 2 kB of video RAM, 256 bytes of on-die "object attribute memory" (OAM) to store the positions, colors, and tile indices of up to 64 sprites on the screen, and 28 bytes of on-die palette RAM to allow selection of background and sprite colors. The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. 『The system has an available color palette of 48 colors and 6 grays.』 Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values.…
- 证据句窗口（契约 evidence_sentence）：[P7369] The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. The system has an available color palette of 48 colors and 6 grays. Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values. A total of 64 sprites may be displayed onscreen at a given time without reloading sprites mid-screen. The standard display resolution of the NES is 256 horizontal pixels by 240 vertical pixels.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文为 48 colors and 6 grays，模型答案更完整

### C012 · B_bm25 · 56d0a077234ae51400d9c3d5（有答案题：是，分层：是_B_bm25）

- 问题：According to Genshin, who has the power to destroy karma?
- 参考答案：Amitābha
- 模型答案：Amitābha
- 引用片段：P0787（gold 片段：P0787，初筛：是）
- 命中句窗口：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāparinirvāṇa Sūtra) claim that the recitation or merely the hearing of their texts can expunge great swathes of negative karma. Some forms of Buddhism (for example, Vajrayana) regard the recitation of mantras as a means for cutting off of previous negative karma. 『The Japanese Pure Land teacher Genshin taught that Amitābha has the power to destroy the karma that would otherwise bind one in saṃsāra.』
- 证据句窗口（契约 evidence_sentence）：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāparinirvāṇa Sūtra) claim that the recitation or merely the hearing of their texts can expunge great swathes of negative karma. Some forms of Buddhism (for example, Vajrayana) regard the recitation of mantras as a means for cutting off of previous negative karma. The Japanese Pure Land teacher Genshin taught that Amitābha has the power to destroy the karma that would otherwise bind one in saṃsāra.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Genshin 认为 Amitābha 有能力摧毁业力

### C013 · B_bm25 · 5726b836dd62a815002e8e0e（有答案题：是，分层：是_B_bm25）

- 问题：Who thought Burke's trial of Hastings was a moral foundation of the British Empire?
- 参考答案：Piers Brendon
- 模型答案：Piers Brendon
- 引用片段：P10085（gold 片段：P10085，初筛：是）
- 命中句窗口：[P10085] 『The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal.』 This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 证据句窗口（契约 evidence_sentence）：[P10085] The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ideological bacillus that would prove fatal. This was Edmund Burke's paternalistic doctrine that colonial government was a trust. It was to be so exercised for the benefit of subject people that they would eventually attain their birthright—freedom". As a consequence of this opinion, Burke objected to the opium trade, which he called a "smuggling adventure" and condemned "the great Disgrace of the British character in India".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Piers Brendon asserts that Burke laid the moral foundations ... epitomised in the trial of Warren Hastings

### C014 · C_vector · 57279242f1498d1400e8fc7d（有答案题：是，分层：是_C_vector）

- 问题：Who decided to remove the 1945 entrance stipulation?
- 参考答案：A. J. Ayer
- 模型答案：Harold Macmillan
- 引用片段：P11820（gold 片段：P11820，初筛：是）
- 命中句窗口：[P11820] In the past, people at Eton have occasionally been guilty of antisemitism. For a time, new admissions were called 'Jews' by their fellow Collegers. In 1945, the school introduced a nationality statute conditioning entry on the applicant's father being British by birth. 『The statute was removed after the intervention of Prime Minister Harold Macmillan in the 1960s after it came to the attention of Oxford's Wykeham Professor of Logic, A.』 J. Ayer, himself Jewish and an Old Etonian, who "suspected a whiff of anti-semitism".
- 证据句窗口（契约 evidence_sentence）：[P11820] In the past, people at Eton have occasionally been guilty of antisemitism. For a time, new admissions were called 'Jews' by their fellow Collegers. In 1945, the school introduced a nationality statute conditioning entry on the applicant's father being British by birth. The statute was removed after the intervention of Prime Minister Harold Macmillan in the 1960s after it came to the attention of Oxford's Wykeham Professor of Logic, A. J. Ayer, himself Jewish and an Old Etonian, who "suspected a whiff of anti-semitism".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 statute was removed after the intervention of PM Harold Macmillan，支持模型答案；参考答案为 A. J. Ayer（引起关注者），故答案与 gold 不一致

### C015 · C_vector · 5a515d71ce860b001aa3fd44（有答案题：否，分层：否_C_vector）

- 问题：Wat development zone was established in 1991?
- 参考答案：（无答案）
- 模型答案：Chengdu Hi-tech Industrial Development Zone
- 引用片段：P12018（gold 片段：P12018，初筛：是）
- 命中句窗口：[P12018] 『Established in 1988, Chengdu Hi-tech Industrial Development Zone (Chinese: 成都高新技术产业开发区; pinyin: Chéngdū Gāoxīn Jìshù Chǎnyè Kāifā Qū) was approved as one of the first national hi-tech development zones in 1991.』 In 2000, it was open to APEC and has been recognized as a national advanced hi-tech development zone in successive assessment activities held by China's Ministry of Science and Technology. It ranks 5th among the 53 national hi-tech development zones in China in terms of comprehensive strength.
- 证据句窗口（契约 evidence_sentence）：[P12018] Established in 1988, Chengdu Hi-tech Industrial Development Zone (Chinese: 成都高新技术产业开发区; pinyin: Chéngdū Gāoxīn Jìshù Chǎnyè Kāifā Qū) was approved as one of the first national hi-tech development zones in 1991. In 2000, it was open to APEC and has been recognized as a national advanced hi-tech development zone in successive assessment activities held by China's Ministry of Science and Technology. It ranks 5th among the 53 national hi-tech development zones in China in terms of comprehensive strength.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：片段说该区 Established in 1988、1991 年 approved 为首批国家级高新区；问 established in 1991 属无答案题，强答

### C016 · C_vector · 573055ee8ab72b1400f9c481（有答案题：是，分层：是_C_vector）

- 问题：Who claimed that the Windows 8 would allow the US Government to spy on its users?
- 参考答案：Ni Guangnan
- 模型答案：Ni Guangnan
- 引用片段：P16881（gold 片段：P16881，初筛：是）
- 命中句窗口：[P16881] In May 2014, the Government of China banned the internal purchase of Windows 8-based products under government contracts requiring "energy-efficient" devices. 『The Xinhua News Agency claimed that Windows 8 was being banned in protest of Microsoft's support lifecycle policy and the end of support for Windows XP (which, as of January 2014, had a market share of 49% in China), as the government "obviously cannot ignore the risks of running OS [sic] without guaranteed technical support." However, Ni Guangnan of the Chinese Academy of Sciences had also previously warned that Windows 8 could allegedly expose users to surveillance by the United States government due to its heavy use of internet-based services.』
- 证据句窗口（契约 evidence_sentence）：[P16881] In May 2014, the Government of China banned the internal purchase of Windows 8-based products under government contracts requiring "energy-efficient" devices. The Xinhua News Agency claimed that Windows 8 was being banned in protest of Microsoft's support lifecycle policy and the end of support for Windows XP (which, as of January 2014, had a market share of 49% in China), as the government "obviously cannot ignore the risks of running OS [sic] without guaranteed technical support." However, Ni Guangnan of the Chinese Academy of Sciences had also previously warned that Windows 8 could allegedly expose users to surveillance by the United States government due to its heavy use of internet-based services.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Ni Guangnan ... warned that Windows 8 could allegedly expose users to surveillance by the United States government

### C017 · C_vector · 571a96bf4faf5e1900b8aae4（有答案题：是，分层：是_C_vector）

- 问题：Most people with the surname Ashkenazi, hail from which particular community?
- 参考答案：Syrian Jewish community
- 模型答案：Syrian Jewish community
- 引用片段：P7582（gold 片段：P7582，初筛：是）
- 命中句窗口：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. 『However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community.』 The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 证据句窗口（契约 evidence_sentence）：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community. The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families who were initially of Ashkenazic origins who moved to Sephardi countries and joined those communities. Ashkenazi would be formally adopted as the family surname having started off as a nickname imposed by their adopted communities. Some have shortened the name to Ash.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 most people with this surname hail from ... particularly from the Syrian Jewish community

### C018 · C_vector · 572a45ddaf94a219006aa91d（有答案题：是，分层：是_C_vector）

- 问题：In what century did the first Osman I organized military unit form?
- 参考答案：13th century
- 模型答案：late 13th century
- 引用片段：P14271（gold 片段：P14271，初筛：是）
- 命中句窗口：[P14271] 『The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century.』 The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.…
- 证据句窗口（契约 evidence_sentence）：[P14271] The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century. The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fief-holding. The main corps of the Ottoman Army included Janissary, Sipahi, Akıncı and Mehterân. The Ottoman army was once among the most advanced fighting forces in the world, being one of the first to use muskets and cannons. The Ottoman Turks began using falconets, which were short but wide cannons, during the Siege of Constantinople.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 in the late 13th century，模型答案更精确

### C019 · B_bm25 · 56e87f7f0b45c0140094ccdc（有答案题：是，分层：是_B_bm25）

- 问题：How many people were married in Bern in 2000?
- 参考答案：49,873
- 模型答案：49,873
- 引用片段：P3550（gold 片段：P3550，初筛：是）
- 命中句窗口：[P3550] 『As of 2000[update], there were 59,948 people who were single and never married in the municipality.』 There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 证据句窗口（契约 evidence_sentence）：[P3550] As of 2000[update], there were 59,948 people who were single and never married in the municipality. There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 There were 49,873 married individuals

### C020 · C_vector · 57199c7d4faf5e1900b8a7d6（有答案题：是，分层：是_C_vector）

- 问题：Athanasius began his leading role at what age?
- 参考答案：27
- 模型答案：27
- 引用片段：P7386（gold 片段：P7386，初筛：是）
- 命中句窗口：[P7386] Conflict with Arius and Arianism as well as successive Roman emperors shaped Athanasius's career. 『In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea.』 Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens.…
- 证据句窗口（契约 evidence_sentence）：[P7386] In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea. Roman emperor Constantine the Great had convened the council in May–August 325 to address the Arian position that the Son of God, Jesus of Nazareth, is of a distinct substance from the Father. Three years after that council, Athanasius succeeded his mentor as archbishop of Alexandria. In addition to the conflict with the Arians (including powerful and influential Arian churchmen led by Eusebius of Nicomedia), he struggled against the Emperors Constantine, Constantius II, Julian the Apostate and Valens. He was known as "Athanasius Contra Mundum" (Latin for Athanasius Against the World).
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 In 325, at the age of 27, Athanasius began his leading role

### C021 · C_vector · 5ace349132bba1001ae49e2a（有答案题：否，分层：否_C_vector）

- 问题：BMG was later known as what Ariola what?
- 参考答案：（无答案）
- 模型答案：Ariola Records
- 引用片段：P2099（gold 片段：P2099，初筛：是）
- 命中句窗口：[P2099] By 1987, CBS was the only "big three" American TV network to have a co-owned record company. 『ABC had sold its record division to MCA Records in 1979, and in 1986, NBC's parent company RCA was sold to General Electric, who then sold off all other RCA units, including the record division (which was bought by Ariola Records, later known as BMG).』
- 证据句窗口（契约 evidence_sentence）：[P2099] By 1987, CBS was the only "big three" American TV network to have a co-owned record company. ABC had sold its record division to MCA Records in 1979, and in 1986, NBC's parent company RCA was sold to General Electric, who then sold off all other RCA units, including the record division (which was bought by Ariola Records, later known as BMG).
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文是 Ariola Records 后来改名 BMG，与问题（BMG 后来叫 Ariola）方向相反；无答案题强答

### C022 · B_bm25 · 5727c7ed2ca10214002d9617（有答案题：是，分层：是_B_bm25）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 命中句窗口：[P11103] …Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century churches. 『Below one of the churches (referred to as the Center Church on-the-Green) lies a 17th-century crypt, which is open to visitors.』 Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark.…
- 证据句窗口（契约 evidence_sentence）：[P11103] Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark. The Hillhouse Avenue area, which is listed on the National Register of Historic Places and is also a part of Yale's campus, has been called a walkable museum, due to its 19th-century mansions and street scape; Charles Dickens is said to have called Hillhouse Avenue "the most beautiful street in America" when visiting the city in 1868.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 17 世纪 crypt 的著名墓葬含 Benedict Arnold 的第一任妻子，位于 New Haven Green 旁教堂下

### C023 · C_vector · 5ad2d6c9d7d075001a42a428（有答案题：否，分层：否_C_vector）

- 问题：Who does Christian note disparities among?
- 参考答案：（无答案）
- 模型答案：Those who identify as Christians in the United States
- 引用片段：P2061（gold 片段：P2061，初筛：是）
- 命中句窗口：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". 『For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:』
- 证据句窗口（契约 evidence_sentence）：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Timothy Beal notes the disparity ... among those who identify as Christians in the United States；该题标为无答案（原主语为 Beal），属强答但引文支持答案

### C024 · C_vector · 5727c7ed2ca10214002d9617（有答案题：是，分层：是_C_vector）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 命中句窗口：[P11103] …Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century churches. 『Below one of the churches (referred to as the Center Church on-the-Green) lies a 17th-century crypt, which is open to visitors.』 Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark.…
- 证据句窗口（契约 evidence_sentence）：[P11103] Some of the more famous burials include the first wife of Benedict Arnold and the aunt and grandmother of President Rutherford B. Hayes; Hayes visited the crypt while President in 1880. The Old Campus of Yale University is located next to the Green, and includes Connecticut Hall, Yale's oldest building and a National Historic Landmark. The Hillhouse Avenue area, which is listed on the National Register of Historic Places and is also a part of Yale's campus, has been called a walkable museum, due to its 19th-century mansions and street scape; Charles Dickens is said to have called Hillhouse Avenue "the most beautiful street in America" when visiting the city in 1868.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：同 C022，引文直接支持

### C025 · B_bm25 · 5726a066708984140094cc32（有答案题：是，分层：是_B_bm25）

- 问题：Pesticides contribute to what sort of pollution?
- 参考答案：water pollution
- 模型答案：Water pollution and soil contamination
- 引用片段：P9722（gold 片段：P9722，初筛：是）
- 命中句窗口：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. 『Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.』
- 证据句窗口（契约 evidence_sentence）：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Pesticides are one of the causes of water pollution ... contribute to soil contamination，模型答的两项均在片段内

### C026 · B_bm25 · 5731185a05b4da19006bcd93（有答案题：是，分层：是_B_bm25）

- 问题：What is the number range of living bird species?
- 参考答案：9,800 to 10,050
- 模型答案：9,800 to 10,050
- 引用片段：P17347（gold 片段：P17347，初筛：是）
- 命中句窗口：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. 『Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.』
- 证据句窗口（契约 evidence_sentence）：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 varies anywhere from 9,800 to 10,050

### C027 · C_vector · 5732172e0fdd8d15006c677f（有答案题：是，分层：是_C_vector）

- 问题：What was Greece's 2011 trade surplus?
- 参考答案：10,712.342 million US$
- 模型答案：10,712.342 million US$
- 引用片段：P18005（gold 片段：P18005，初筛：是）
- 命中句窗口：[P18005] Counting shipping as quasi-exports and in terms of monetary value, Greece ranked 4th globally in 2011 having "exported" shipping services worth 17,704.132 million $; only Denmark, Germany and South Korea ranked higher during that year. 『Similarly counting shipping services provided to Greece by other countries as quasi-imports and the difference between "exports" and "imports" as a "trade balance", Greece in 2011 ranked in the latter second behind Germany, having "imported" shipping services worth 7,076.605 million US$ and having run a "trade surplus" of 10,712.342 million US$.』
- 证据句窗口（契约 evidence_sentence）：[P18005] Counting shipping as quasi-exports and in terms of monetary value, Greece ranked 4th globally in 2011 having "exported" shipping services worth 17,704.132 million $; only Denmark, Germany and South Korea ranked higher during that year. Similarly counting shipping services provided to Greece by other countries as quasi-imports and the difference between "exports" and "imports" as a "trade balance", Greece in 2011 ranked in the latter second behind Germany, having "imported" shipping services worth 7,076.605 million US$ and having run a "trade surplus" of 10,712.342 million US$.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 having run a trade surplus of 10,712.342 million US$（2011）

### C028 · B_bm25 · 5a36f03795360f001af1b363（有答案题：否，分层：否_B_bm25）

- 问题：What was March 22 the latest date for?
- 参考答案：（无答案）
- 模型答案：The earliest date for Easter
- 引用片段：P6015（gold 片段：P6015，初筛：是）
- 命中句窗口：[P6015] …The canonical Easter tables were devised at the end of the third century, when the vernal equinox fell either on 20 March or 21 March depending on the year's position in the leap year cycle. 『As the rule was that the full moon preceding Easter was not to precede the equinox the equinox was fixed at 21 March for computational purposes and the earliest date for Easter was fixed at 22 March.』 The Gregorian calendar reproduced these conditions by removing ten days.
- 证据句窗口（契约 evidence_sentence）：[P6015] The canonical Easter tables were devised at the end of the third century, when the vernal equinox fell either on 20 March or 21 March depending on the year's position in the leap year cycle. As the rule was that the full moon preceding Easter was not to precede the equinox the equinox was fixed at 21 March for computational purposes and the earliest date for Easter was fixed at 22 March. The Gregorian calendar reproduced these conditions by removing ten days.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 the earliest date for Easter was fixed at 22 March，与问题问 latest 及模型答案方向相反，与 C008/C021 同判否；无答案题强答

### C029 · B_bm25 · 573072ae396df91900096112（有答案题：是，分层：是_B_bm25）

- 问题：What roles have interpreters occasionally played in history?
- 参考答案：crucial
- 模型答案：Crucial roles
- 引用片段：P16927（gold 片段：P16927，初筛：是）
- 命中句窗口：[P16927] 『Interpreters have sometimes played crucial roles in history.』 A prime example is La Malinche, also known as Malintzin, Malinalli and Doña Marina, an early-16th-century Nahua woman from the Mexican Gulf Coast. As a child she had been sold or given to Maya slave-traders from Xicalango, and thus had become bilingual. Subsequently given along with other women to the invading Spaniards, she became instrumental in the Spanish conquest of Mexico, acting as interpreter, adviser, intermediary and lover to Hernán Cortés.
- 证据句窗口（契约 evidence_sentence）：[P16927] Interpreters have sometimes played crucial roles in history. A prime example is La Malinche, also known as Malintzin, Malinalli and Doña Marina, an early-16th-century Nahua woman from the Mexican Gulf Coast. As a child she had been sold or given to Maya slave-traders from Xicalango, and thus had become bilingual. Subsequently given along with other women to the invading Spaniards, she became instrumental in the Spanish conquest of Mexico, acting as interpreter, adviser, intermediary and lover to Hernán Cortés.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Interpreters have sometimes played crucial roles in history

### C030 · C_vector · 56e797a637bdd419002c41ca（有答案题：是，分层：是_C_vector）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：an indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 证据句窗口（契约 evidence_sentence）：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：同 C004，原文直接支持

### C031 · C_vector · 56e7b49000c9c71400d77529（有答案题：是，分层：是_C_vector）

- 问题：Which university library is larger than Nanjing University Library?
- 参考答案：Peking University Library
- 模型答案：Peking University Library
- 引用片段：P3412（gold 片段：P3412，初筛：是）
- 命中句窗口：[P3412] Nanjing Library, founded in 1907, houses more than 10 million volumes of printed materials and is the third largest library in China, after the National Library in Beijing and Shanghai Library. Other libraries, such as city-owned Jinling Library and various district libraries, also provide considerable amount of information to citizens. 『Nanjing University Library is the second largest university libraries in China after Peking University Library, and the fifth largest nationwide, especially in the number of precious collections.』
- 证据句窗口（契约 evidence_sentence）：[P3412] Nanjing Library, founded in 1907, houses more than 10 million volumes of printed materials and is the third largest library in China, after the National Library in Beijing and Shanghai Library. Other libraries, such as city-owned Jinling Library and various district libraries, also provide considerable amount of information to citizens. Nanjing University Library is the second largest university libraries in China after Peking University Library, and the fifth largest nationwide, especially in the number of precious collections.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Nanjing University Library is the second largest ... after Peking University Library

### C032 · C_vector · 5731185a05b4da19006bcd93（有答案题：是，分层：是_C_vector）

- 问题：What is the number range of living bird species?
- 参考答案：9,800 to 10,050
- 模型答案：9,800 to 10,050
- 引用片段：P17347（gold 片段：P17347，初筛：是）
- 命中句窗口：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. 『Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.』
- 证据句窗口（契约 evidence_sentence）：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given the rank of superorder, although Livezey and Zusi assigned them "cohort" rank. Depending on the taxonomic viewpoint, the number of known living bird species varies anywhere from 9,800 to 10,050.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：同 C026

### C033 · B_bm25 · 5728ec04ff5b5019007da957（有答案题：是，分层：是_B_bm25）

- 问题：When was the early Heian?
- 参考答案：the late 8th and early 9th centuries
- 模型答案：784–967
- 引用片段：P11350（gold 片段：P13764，初筛：否）
- 命中句窗口：[P11350] …Nara was abandoned after only 70 years in part due to the ascendancy of Dōkyō and the encroaching secular power of the Buddhist institutions there. Kyōto had good river access to the sea and could be reached by land routes from the eastern provinces. 『The early Heian period (784–967) continued Nara culture; the Heian capital was patterned on the Chinese Tang capital at Chang'an, as was Nara, but on a larger scale than Nara.』 Kammu endeavoured to improve the Tang-style administrative system which was in use. Known as the ritsuryō, this system attempted to recreate the Tang imperium in Japan, despite the "tremendous differences in the levels of development between the two countries".…
- 证据句窗口（契约 evidence_sentence）：[P11350] The early Heian period (784–967) continued Nara culture; the Heian capital was patterned on the Chinese Tang capital at Chang'an, as was Nara, but on a larger scale than Nara. Kammu endeavoured to improve the Tang-style administrative system which was in use. Known as the ritsuryō, this system attempted to recreate the Tang imperium in Japan, despite the "tremendous differences in the levels of development between the two countries". Despite the decline of the Taika-Taihō reforms, imperial government was vigorous during the early Heian period. Indeed, Kammu's avoidance of drastic reform decreased the intensity of political struggles, and he became recognized as one of Japan's most forceful emperors.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The early Heian period (784–967)，直接支持模型答案；初筛因非 gold 段判否，参考答案写 late 8th–early 9th centuries，故 EM=0

### C034 · C_vector · 572826224b864d19001645a6（有答案题：是，分层：是_C_vector）

- 问题：What sound formatting do DVDs use?
- 参考答案：Dolby Digital audio in digital form
- 模型答案：Dolby Digital audio in digital form
- 引用片段：P12996（gold 片段：P12996，初筛：是）
- 命中句窗口：[P12996] …The digital sound signal in both formats are EFM-encoded as in CD. Dolby Digital (also called AC-3) and DTS—which are now common on DVD titles—first became available on LaserDisc, and Star Wars: Episode I – The Phantom Menace (1999) which was released on LaserDisc in Japan, is among the first home video releases ever to include 6.1 channel Dolby Digital EX Surround. 『Unlike DVDs, which carry Dolby Digital audio in digital form, LaserDiscs store Dolby Digital in a frequency modulated form within a track normally used for analog audio.』 Extracting Dolby Digital from a LaserDisc required a player equipped with a special "AC-3 RF" output and an external demodulator in addition to an AC-3 decoder.…
- 证据句窗口（契约 evidence_sentence）：[P12996] Unlike DVDs, which carry Dolby Digital audio in digital form, LaserDiscs store Dolby Digital in a frequency modulated form within a track normally used for analog audio. Extracting Dolby Digital from a LaserDisc required a player equipped with a special "AC-3 RF" output and an external demodulator in addition to an AC-3 decoder. The demodulator was necessary to convert the 2.88 MHz modulated AC-3 information on the disc into a 384 kbit/s signal that the decoder could handle. DTS audio, when available on a disc, replaced the digital audio tracks; hearing DTS sound required only an S/PDIF compliant digital connection to a DTS decoder.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Dolby Digital ... now common on DVD titles，支持答案主体；digital 音轨描述出自同段

### C035 · C_vector · 56d4f9902ccc5a1400d833c3（有答案题：是，分层：是_C_vector）

- 问题：What time of the day did the quake happen?
- 参考答案：02:28:01 PM China Standard Time
- 模型答案：14:28:01.42 China Standard Time
- 引用片段：P0359（gold 片段：P0356，初筛：否）
- 命中句窗口：[P0359] The earthquake had a magnitude of 8.0 Ms and 7.9 Mw. 『The epicenter was in Wenchuan County, Ngawa Tibetan and Qiang Autonomous Prefecture, 80 km west/northwest of the provincial capital of Chengdu, with its main tremor occurring at 14:28:01.42 China Standard Time (06:28:01.42 UTC), on May 12, 2008 lasting for around 2 minutes, in the quake almost 80% of buildings were destroyed.』
- 证据句窗口（契约 evidence_sentence）：[P0359] The earthquake had a magnitude of 8.0 Ms and 7.9 Mw. The epicenter was in Wenchuan County, Ngawa Tibetan and Qiang Autonomous Prefecture, 80 km west/northwest of the provincial capital of Chengdu, with its main tremor occurring at 14:28:01.42 China Standard Time (06:28:01.42 UTC), on May 12, 2008 lasting for around 2 minutes, in the quake almost 80% of buildings were destroyed.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 14:28:01.42 China Standard Time；与 gold 段的 02:28:01 PM 为同一时刻，初筛仅因非 gold 段判否

### C036 · C_vector · 5731450de6313a140071cda3（有答案题：是，分层：是_C_vector）

- 问题：What is the EC-130H used for by the US Air Force?
- 参考答案：Electronic Warfare/Jamming
- 模型答案：Electronic Warfare/Jamming
- 引用片段：P17262（gold 片段：P17262，初筛：是）
- 命中句窗口：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. 『They are often called "The Eye in the Sky." The roles of the aircraft vary greatly among the different variants to include Electronic Warfare/Jamming (EC-130H), Psychological Operations/Communications (EC-130J), Airborne Early Warning and Control (E-3), Airborne Command Post (E-4B), ground targeting radar (E-8C), range control (E-9A), and communications relay (E-11A)』
- 证据句窗口（契约 evidence_sentence）：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. They are often called "The Eye in the Sky." The roles of the aircraft vary greatly among the different variants to include Electronic Warfare/Jamming (EC-130H), Psychological Operations/Communications (EC-130J), Airborne Early Warning and Control (E-3), Airborne Command Post (E-4B), ground targeting radar (E-8C), range control (E-9A), and communications relay (E-11A)
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 roles ... include Electronic Warfare/Jamming (EC-130H)

### C037 · B_bm25 · 570d1f63b3d812140066d44b（有答案题：是，分层：是_B_bm25）

- 问题：What building attracted merchants from other countries to Valencia?
- 参考答案：Silk Exchange
- 模型答案：Silk Exchange (Llotja de la Seda)
- 引用片段：P6672（gold 片段：P6672，初筛：是）
- 命中句窗口：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. 『At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.』
- 证据句窗口（契约 evidence_sentence）：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 the Silk Exchange (Llotja de la Seda) building ... attracted merchants from all over Europe

### C038 · C_vector · 56f97eb89e9bad19000a09c3（有答案题：是，分层：是_C_vector）

- 问题：What type of animal has a sense that adapted into sonar?
- 参考答案：bats
- 模型答案：Bats
- 引用片段：P4434（gold 片段：P4434，初筛：是）
- 命中句窗口：[P4434] …The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. In other animals additional senses may be present, such as the infrared heat-sense of snakes, the magnetic field sense of some birds, or the electric field sense of some types of fish. 『Moreover, other animals may develop existing sensory systems in new ways, such as the adaptation by bats of the auditory sense into a form of sonar.』 One way or another, all of these sensory modalities are initially detected by specialized sensors that project signals into the brain.
- 证据句窗口（契约 evidence_sentence）：[P4434] The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. In other animals additional senses may be present, such as the infrared heat-sense of snakes, the magnetic field sense of some birds, or the electric field sense of some types of fish. Moreover, other animals may develop existing sensory systems in new ways, such as the adaptation by bats of the auditory sense into a form of sonar. One way or another, all of these sensory modalities are initially detected by specialized sensors that project signals into the brain.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 the adaptation by bats of the auditory sense into a form of sonar

### C039 · C_vector · 5a63abd47f3c80001a150b01（有答案题：否，分层：否_C_vector）

- 问题：What modern ethnic group was formed by 6 migrating tribes?
- 参考答案：（无答案）
- 模型答案：Germans
- 引用片段：P8918（gold 片段：P8918，初筛：是）
- 命中句窗口：[P8918] …The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. 『By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.』 Much of what is now Eastern Germany became Slavonic-speaking (Sorbs and Veleti), after these areas were vacated by Germanic tribes (Vandals, Lombards, Burgundians and Suebi amongst others) which had migrated into the former areas of the Roman Empire.
- 证据句窗口（契约 evidence_sentence）：[P8918] The migration-period peoples who later coalesced into a "German" ethnicity were the Germanic tribes of the Saxons, Franci, Thuringii, Alamanni and Bavarii. These five tribes, sometimes with inclusion of the Frisians, are considered as the major groups to take part in the formation of the Germans. The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文列五支（Saxons、Franci、Thuringii、Alamanni、Bavarii），有时加入 Frisians 共六支，后形成 German 民族；虽标无答案但与本片段相符，属可辩护的强答

### C040 · C_vector · 5ad0cf5b645df0001a2d0466（有答案题：否，分层：否_C_vector）

- 问题：What is the capital of Eritrea?
- 参考答案：（无答案）
- 模型答案：Asmara
- 引用片段：P6968（gold 片段：P6975，初筛：否）
- 命中句窗口：[P6968] 『Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa.』 With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 证据句窗口（契约 evidence_sentence）：[P6968] Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa. With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The nation has a total area of approximately 117,600 km2 (45,406 sq mi), and includes the Dahlak Archipelago and several of the Hanish Islands. Its name Eritrea is based on the Greek name for the Red Sea (Ἐρυθρὰ Θάλασσα Erythra Thalassa), which was first adopted for Italian Eritrea in 1890.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 With its capital at Asmara；该题在 SQuAD 2.0 标无答案（原上下文无此段），但检索命中 P6968 后事实可答
