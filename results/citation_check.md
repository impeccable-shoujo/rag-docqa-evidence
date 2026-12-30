# 引用忠实度抽样核查表

抽样规格：stratified，目标 96 条（`answerable` × `scheme` 四层定额：是|B_bm25 32 / 是|C_vector 32 / 否|B_bm25 16 / 否|C_vector 16），seed=42；统计单位为「作答样本」（一条非拒答且带引用的 B/C 作答），主键 `(check_id, question_id, scheme)`。

两列判定严格分离：`human_supported`（是 / 部分 / 否）只判断**所引片段原文是否支撑模型答案**；`answer_verdict`（可作答 / 应拒答 / 强答但引文支持）判断**这道题应不应该作答**，两者不重复计分。`cited_evidence_excerpt` 为命中句窗口（关键句用『』标出，… 表示窗口在原文中还有上下文），核查表单独即可复核 `human_note`。

**人工核查汇总（引文忠实度）**：已判定 96 / 96 条，其中支持（是）76 条、部分支持 6 条、不支持（否）14 条、待填 0 条；支持率（是+部分）85.4%，严格支持率（是）79.2%。

**人工核查汇总（应否拒答）**：可作答 64 条、应拒答 20 条、强答但引文支持 12 条、待填 0 条。

### C001 · B_bm25 · 5726deca5951b619008f80bf（有答案题：是）

- 问题：What surrounds the mid-evil inner city
- 参考答案：Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods, with newer neighbourhoods positioned farther out
- 模型答案：a ring of late 19th- and early 20th-century neighbourhoods
- 引用片段：P10715（gold 片段：P10715，初筛：是）
- 命中句窗口：[P10715] …The inner city has largely retained its Medieval structure, and the moat ringing the old town is largely intact. Because of the role of Utrecht as a fortified city, construction outside the medieval centre and its city walls was restricted until the 19th century. 『Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods, with newer neighbourhoods positioned farther out.』 The eastern part of Utrecht remains fairly open. The Dutch Water Line, moved east of the city in the early 19th century required open lines of fire, thus prohibiting all permanent constructions until the middle of the 20th century on the east side of the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文直述 Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods

### C002 · B_bm25 · 572ffe9ea23a5019007fcc22（有答案题：是）

- 问题：When did the Portuguese arrive in the Indian Ocean?
- 参考答案：16th century
- 模型答案：16th century
- 引用片段：P16586（gold 片段：P16586，初筛：是）
- 命中句窗口：[P16586] Advances were made in irrigation and farming, using new technology such as the windmill. Crops such as almonds and citrus fruit were brought to Europe through al-Andalus, and sugar cultivation was gradually adopted by the Europeans. 『Arab merchants dominated trade in the Indian Ocean until the arrival of the Portuguese in the 16th century.』 Hormuz was an important center for this trade. There was also a dense network of trade routes in the Mediterranean, along which Muslim countries traded with each other and with European powers such as Venice, Genoa and Catalonia. The Silk Road crossing Central Asia passed through Muslim states between China and Europe.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Arab merchants dominated trade in the Indian Ocean until the arrival of the Portuguese in the 16th century

### C003 · B_bm25 · 56dafad1e7c41114004b4bfb（有答案题：是）

- 问题：What wind speed will the torch flame still stay lit in MPH?
- 参考答案：37
- 模型答案：37
- 引用片段：P1131（gold 片段：P1131，初筛：是）
- 命中句窗口：[P1131] The Olympic Torch is based on traditional scrolls and uses a traditional Chinese design known as "Lucky Cloud". It is made from aluminum. It is 72 centimetres high and weighs 985 grams. 『The torch is designed to remain lit in 65 kilometre per hour (37 mile per hour) winds, and in rain of up to 50 millimetres (2 inches) per hour.』 An ignition key is used to ignite and extinguish the flame. The torch is fueled by cans of propane. Each can will light the torch for 15 minutes. It is designed by a team from Lenovo Group. The Torch is designed in reference to the traditional Chinese concept of the 5 elements that make up the entire universe.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 the torch is designed to remain lit in 65 km/h (37 mph) winds

### C004 · B_bm25 · 572befb7dfb02c14005c6af6（有答案题：是）

- 问题：What city is central to the economy of West Tennessee?
- 参考答案：Memphis
- 模型答案：Memphis
- 引用片段：P14799（gold 片段：P14799，初筛：是）
- 命中句窗口：[P14799] The easternmost section, about 10 miles (16 km) in width, consists of hilly land that runs along the western bank of the Tennessee River. To the west of this narrow strip of land is a wide area of rolling hills and streams that stretches all the way to the Mississippi River; this area is called the Tennessee Bottoms or bottom land. In Memphis, the Tennessee Bottoms end in steep bluffs overlooking the river. To the west of the Tennessee Bottoms is the Mississippi Alluvial Plain, less than 300 feet (90 m) above sea level. This area of lowlands, flood plains, and swamp land is sometimes referred to as the Delta region. 『Memphis is the economic center of West Tennessee and the largest city in the state.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Memphis is the economic center of West Tennessee

### C005 · B_bm25 · 56e18bfbe3433e1400422fb4（有答案题：是）

- 问题：What is the vowel system of Catalan?
- 参考答案：Vulgar Latin
- 模型答案：Seven stressed phonemes: /a ɛ e i ɔ o u/
- 引用片段：P2897（gold 片段：P2897，初筛：是）
- 命中句窗口：[P2897] 『Catalan has inherited the typical vowel system of Vulgar Latin, with seven stressed phonemes: /a ɛ e i ɔ o u/, a common feature in Western Romance, except Spanish.』 Balearic has also instances of stressed /ə/. Dialects differ in the different degrees of vowel reduction, and the incidence of the pair /ɛ e/.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：引文直述 the typical vowel system of Vulgar Latin, with seven stressed phonemes: /a ɛ e i ɔ o u/，支撑模型答案；gold 为 Vulgar Latin，口径不同致 EM=0

### C006 · B_bm25 · 572a9adaf75d5e190021fb86（有答案题：是）

- 问题：Which entities have the capability to refer a bill to the Supreme Court?
- 参考答案：Advocate General for Scotland, the Lord Advocate, the Attorney General or the Secretary of State
- 模型答案：Advocate General for Scotland, Lord Advocate, Attorney General, Secretary of State for Scotland
- 引用片段：P12880（gold 片段：P12880，初筛：是）
- 命中句窗口：[P12880] …『After a bill has been passed, the Presiding Officer of the Scottish Parliament submits it to the monarch for royal assent after a four-week period, during which the Advocate General for Scotland, the Lord Advocate, the Attorney General or the Secretary of State for Scotland may refer the bill to the Supreme Court of the United Kingdom (prior to 1 October 2009, the Judicial Committee of the Privy Council) for review of its legality.』 Royal assent is signified by letters patent under the Great Seal of Scotland in the following form which is set out in The Scottish Parliament (Letters Patent and Proclamations) Order 1999 (SI 1999/737) and of which notice is published in the London, Edinburgh, and Belfast Gazettes:
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文列出 Advocate General for Scotland、Lord Advocate、Attorney General、Secretary of State for Scotland 四者可提交最高法院

### C007 · B_bm25 · 570df4f00dc6ce1900204d64（有答案题：是）

- 问题：What percentage of adolescents reported experiencing psychological aggression?
- 参考答案：a quarter to a third
- 模型答案：A quarter to a third
- 引用片段：P6896（gold 片段：P6896，初筛：是）
- 命中句窗口：[P6896] Dating violence is fairly prevalent within adolescent relationships. 『When surveyed, 10-45% of adolescents reported having experienced physical violence in the context of a relationship while a quarter to a third of adolescents reported having experiencing psychological aggression.』 This reported aggression includes hitting, throwing things, or slaps, although most of this physical aggression does not result in a medical visit. Physical aggression in relationships tends to decline from high school through college and young adulthood. In heterosexual couples, there is no significant difference between the rates of male and female aggressors, unlike in adult relationships.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 a quarter to a third of adolescents reported having experiencing psychological aggression

### C008 · B_bm25 · 56e797a637bdd419002c41ca（有答案题：是）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 conceived of indoor football while watching an indoor soccer match

### C009 · B_bm25 · 5725cdb989a1e219009abefd（有答案题：是）

- 问题：Israeli exports reached what in 2012?
- 参考答案：$64.74 billion
- 模型答案：$64.74 billion
- 引用片段：P7864（gold 片段：P7864，初筛：是）
- 命中句窗口：[P7864] Despite limited natural resources, intensive development of the agricultural and industrial sectors over the past decades has made Israel largely self-sufficient in food production, apart from grains and beef. Imports to Israel, totaling $77.59 billion in 2012, include raw materials, military equipment, investment goods, rough diamonds, fuels, grain, consumer goods. 『Leading exports include electronics, software, computerized systems, communications technology, medical equipment, pharmaceuticals, fruits, chemicals, military technology, and cut diamonds; in 2012, Israeli exports reached $64.74 billion.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 in 2012, Israeli exports reached $64.74 billion

### C010 · B_bm25 · 57060f3f52bb891400689830（有答案题：是）

- 问题：What is the name of the newspaper with the most varied political support in British history?
- 参考答案：The Times
- 模型答案：The Times
- 引用片段：P5068（gold 片段：P5068，初筛：是）
- 命中句窗口：[P5068] 『This makes it the most varied newspaper in terms of political support in British history.』 Some columnists in The Times are connected to the Conservative Party such as Daniel Finkelstein, Tim Montgomerie, Matthew Parris and Matt Ridley, but there are also columnists connected to the Labour Party such as David Aaronovitch, Phil Collins, Oliver Kamm and Jenni Russell.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 This makes it the most varied newspaper ...；it 的指代由同段后句 Some columnists in The Times 支撑为 The Times

### C011 · B_bm25 · 572678caf1498d1400e8e0dd（有答案题：是）

- 问题：What areas of study is wrestling talked about in?
- 参考答案：theatre, sociology, performance, and media
- 模型答案：theatre, sociology, performance, and media
- 引用片段：P8708（gold 片段：P8708，初筛：是）
- 命中句窗口：[P8708] With its growing popularity, professional wrestling has attracted attention as a subject of serious academic study and journalistic criticism. Many courses, theses, essays, and dissertations have analyzed wrestling's conventions, content, and its role in modern society. 『It is often included as part of studies on theatre, sociology, performance, and media.』 The Massachusetts Institute of Technology developed a course of study on the cultural significance of professional wrestling, and anthropologist Heather Levi has written an ethnography about the culture of lucha libre in Mexico.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 included as part of studies on theatre, sociology, performance, and media

### C012 · B_bm25 · 5728ec04ff5b5019007da957（有答案题：是）

- 问题：When was the early Heian?
- 参考答案：the late 8th and early 9th centuries
- 模型答案：784–967
- 引用片段：P11350（gold 片段：P13764，初筛：否）
- 命中句窗口：[P11350] …Nara was abandoned after only 70 years in part due to the ascendancy of Dōkyō and the encroaching secular power of the Buddhist institutions there. Kyōto had good river access to the sea and could be reached by land routes from the eastern provinces. 『The early Heian period (784–967) continued Nara culture; the Heian capital was patterned on the Chinese Tang capital at Chang'an, as was Nara, but on a larger scale than Nara.』 Kammu endeavoured to improve the Tang-style administrative system which was in use. Known as the ritsuryō, this system attempted to recreate the Tang imperium in Japan, despite the "tremendous differences in the levels of development between the two countries".…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：非 gold 段但原文直述 The early Heian period (784–967)，支撑模型答案；gold 写 late 8th–early 9th centuries，口径不同致 EM=0

### C013 · B_bm25 · 570c68b4b3d812140066d1e1（有答案题：是）

- 问题：What did John do during the truce of 1206-1208?
- 参考答案：focused on building up his financial and military resources
- 模型答案：Building up financial and military resources to prepare for another attempt to recapture Normandy
- 引用片段：P6518（gold 片段：P6518，初筛：是）
- 命中句窗口：[P6518] 『During the truce of 1206–1208, John focused on building up his financial and military resources in preparation for another attempt to recapture Normandy.』 John used some of this money to pay for new alliances on Philip's eastern frontiers, where the growth in Capetian power was beginning to concern France's neighbours. By 1212 John had successfully concluded alliances with his nephew Otto IV, a contender for the crown of Holy Roman Emperor in Germany, as well as with the counts Renaud of Boulogne and Ferdinand of Flanders. The invasion plans for 1212 were postponed because of fresh English baronial unrest about service in Poitou.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 During the truce of 1206–1208, John focused on building up his financial and military resources in preparation for another attempt to recapture Normandy

### C014 · B_bm25 · 56f718d33d8e2e1400e37341（有答案题：是）

- 问题：Who was elected mayor of Zagreb after the Communists won 59 parliamentary seats?
- 参考答案：Svetozar Delić
- 模型答案：Svetozar Delić
- 引用片段：P3955（gold 片段：P3955，初筛：是）
- 命中句窗口：[P3955] …Upon his return, Broz joined the Communist Party of Yugoslavia. The CPY's influence on the political life of the Kingdom of Yugoslavia was growing rapidly. In the 1920 elections the Communists won 59 seats in the parliament and became the third strongest party. 『Winning numerous local elections, they gained a stronghold in the second largest city of Zagreb, electing Svetozar Delić for mayor.』 After the assassination of Milorad Drašković, the Yugoslav Minister of the Interior, by a young communist on 2 August 1921, the CPY was declared illegal under the Yugoslav State Security Act of 1921. During 1920 and 1921 all Communist-won mandates were nullified. Broz continued his work underground despite pressure on Communists from the government.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 1920 年共产党赢得 59 席，并在萨格勒布 electing Svetozar Delić for mayor

### C015 · B_bm25 · 570d0efcb3d812140066d3b1（有答案题：是）

- 问题：Who does the Islamic religion hold to be the One, Unique God?
- 参考答案：Allah
- 模型答案：Allah
- 引用片段：P13142（gold 片段：P6380，初筛：否）
- 命中句窗口：[P13142] …In Christianity, the doctrine of the Trinity describes God as one God in three persons. The Trinity comprises God the Father, God the Son (Jesus), and God the Holy Spirit. Islam's most fundamental concept is tawhid (meaning "oneness" or "uniqueness"). 『God is described in the Quran as: "Say: He is Allah, the One and Only; Allah, the Eternal, Absolute; He begetteth not, nor is He begotten; And there is none like unto Him." Muslims repudiate the Christian doctrine of the Trinity and divinity of Jesus, comparing it to polytheism.』 In Islam, God is beyond all comprehension or equal and does not resemble any of his creations in any way. Thus, Muslims are not iconodules, and are not expected to visualize God.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：非 gold 段但原文引《古兰经》He is Allah, the One and Only，直接支撑模型答案 Allah

### C016 · B_bm25 · 570d8eabfed7b91900d4620d（有答案题：是）

- 问题：The impact and time types of what were analyzed?
- 参考答案：Fuzing options
- 模型答案：Fuzing options
- 引用片段：P6610（gold 片段：P6610，初筛：是）
- 命中句窗口：[P6610] By the early 20th century balloon, or airship, guns, for land and naval use were attracting attention. Various types of ammunition were proposed, high explosive, incendiary, bullet-chains, rod bullets and shrapnel. The need for some form of tracer or smoke trail was articulated. 『Fuzing options were also examined, both impact and time types.』 Mountings were generally pedestal type, but could be on field platforms. Trials were underway in most countries in Europe but only Krupp, Erhardt, Vickers Maxim, and Schneider had published any information by 1910. Krupp's designs included adaptations of their 65 mm 9-pounder, a 75 mm 12-pounder, and even a 105 mm gun. Erhardt also had a 12-pounder, while Vickers Maxim offered a 3-pounder and Schneider a 47 mm.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Fuzing options were also examined, both impact and time types

### C017 · B_bm25 · 56fa142af34c681400b0bfa4（有答案题：是）

- 问题：When water content increases within certain limits in wood, does is have a less or greater softening effect?
- 参考答案：greater
- 模型答案：Greater softening effect
- 引用片段：P4653（gold 片段：P4653，初筛：是）
- 命中句窗口：[P4653] The general effect of the water content upon the wood substance is to render it softer and more pliable. A similar effect of common observation is in the softening action of water on rawhide, paper, or cloth. 『Within certain limits, the greater the water content, the greater its softening effect.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Within certain limits, the greater the water content, the greater its softening effect

### C018 · B_bm25 · 57268034708984140094c819（有答案题：是）

- 问题：When did Britain sign the Washington Naval Treaty?
- 参考答案：1922
- 模型答案：1922
- 引用片段：P9321（gold 片段：P9321，初筛：是）
- 命中句窗口：[P9321] The changing world order that the war had brought about, in particular the growth of the United States and Japan as naval powers, and the rise of independence movements in India and Ireland, caused a major reassessment of British imperial policy. 『Forced to choose between alignment with the United States or Japan, Britain opted not to renew its Japanese alliance and instead signed the 1922 Washington Naval Treaty, where Britain accepted naval parity with the United States.』 This decision was the source of much debate in Britain during the 1930s as militaristic governments took hold in Japan and Germany helped in part by the Great Depression, for it was feared that the empire could not survive a simultaneous attack by both nations.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 instead signed the 1922 Washington Naval Treaty

### C019 · B_bm25 · 572ea56bcb0c0d14000f13dc（有答案题：是）

- 问题：What reduces the amount of force needed to propel the cab?
- 参考答案：cables are attached to a hitch plate on top of the cab
- 模型答案：counterweight
- 引用片段：P15167（gold 片段：P15167，初筛：是）
- 命中句窗口：[P15167] 『In each case, cables are attached to a hitch plate on top of the cab or may be "underslung" below a cab, and then looped over the drive sheave to a counterweight attached to the opposite end of the cables which reduces the amount of power needed to move the cab.』 The counterweight is located in the hoist-way and rides a separate railway system; as the car goes up, the counterweight goes down, and vice versa. This action is powered by the traction machine which is directed by the controller, typically a relay logic or computerized device that directs starting, acceleration, deceleration and stopping of the elevator cab. The weight of the counterweight is typically equal to the weight of the elevator cab plus 40-50% of the capacity of the elevator.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 a counterweight attached to the opposite end of the cables which reduces the amount of power needed to move the cab，支撑模型答案 counterweight；与 gold 表述不同故 EM=0

### C020 · B_bm25 · 56d1073817492d1400aab786（有答案题：是）

- 问题：Who wrote the novel To Kill a Mockingbird?
- 参考答案：Harper Lee
- 模型答案：Harper Lee
- 引用片段：P0584（gold 片段：P0581，初筛：否）
- 命中句窗口：[P0584] 『To Kill a Mockingbird was Lee's only published book until Go Set a Watchman, an earlier draft of To Kill a Mockingbird, was published on July 14, 2015.』 Lee continued to respond to her work's impact until her death in February 2016, although she had refused any personal publicity for herself or the novel since 1964.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 To Kill a Mockingbird was Lee's only published book；片段仅出现姓氏 Lee，全名 Harper 为模型补全，作者指向一致；非 gold 段

### C021 · B_bm25 · 57268408708984140094c89f（有答案题：是）

- 问题：What were the generals sent to North Korea collectively called?
- 参考答案：the Soviet Advisory Group
- 模型答案：Soviet Advisory Group
- 引用片段：P8358（gold 片段：P8358，初筛：是）
- 命中句窗口：[P8358] 『Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group.』 These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would then launch a "counterattack" that would capture Seoul and encircle and destroy the South Korean army. The final stage would involve destroying South Korean government remnants, capturing the rest of South Korea, including the ports.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Soviet generals ... were sent to North Korea as the Soviet Advisory Group

### C022 · B_bm25 · 570712c99e06ca38007e939c（有答案题：是）

- 问题：In Brazil, how much less do blacks earn compared to whites?
- 参考答案：50%
- 模型答案：不到50%
- 引用片段：P5021（gold 片段：P5021，初筛：是）
- 命中句窗口：[P5021] In the US, African Americans, who include multiracial people, earn 75% of what white people earn. 『In Brazil, people of color earn less than 50% of what whites earn.』 Some have posited that the facts of lower socioeconomic status for people of color suggest that Brazil practices a kind of one-drop rule, or discrimination against people who are not visibly European in ancestry. The gap in income between blacks and other non-whites is relatively small compared to the large gap between whites and all people of color. Other social factors, such as illiteracy and education levels, show the same patterns of disadvantage for people of color.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 In Brazil, people of color earn less than 50% of what whites earn，支撑 不到50%；gold 写 50%，故 EM=0

### C023 · B_bm25 · 56d0a077234ae51400d9c3d5（有答案题：是）

- 问题：According to Genshin, who has the power to destroy karma?
- 参考答案：Amitābha
- 模型答案：Amitābha
- 引用片段：P0787（gold 片段：P0787，初筛：是）
- 命中句窗口：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāparinirvāṇa Sūtra) claim that the recitation or merely the hearing of their texts can expunge great swathes of negative karma. Some forms of Buddhism (for example, Vajrayana) regard the recitation of mantras as a means for cutting off of previous negative karma. 『The Japanese Pure Land teacher Genshin taught that Amitābha has the power to destroy the karma that would otherwise bind one in saṃsāra.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Genshin taught that Amitābha has the power to destroy the karma ...

### C024 · B_bm25 · 5726a066708984140094cc32（有答案题：是）

- 问题：Pesticides contribute to what sort of pollution?
- 参考答案：water pollution
- 模型答案：Water pollution and soil contamination
- 引用片段：P9722（gold 片段：P9722，初筛：是）
- 命中句窗口：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other areas, potentially contaminating them. 『Pesticides are one of the causes of water pollution, and some pesticides are persistent organic pollutants and contribute to soil contamination.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Pesticides are one of the causes of water pollution, and some pesticides ... contribute to soil contamination，模型两项均有原文依据

### C025 · B_bm25 · 570f987980d9841400ab35d6（有答案题：是）

- 问题：What did the Sunday Times estimate Elizabeth's fortune to be in 2015?
- 参考答案：£340 million
- 模型答案：£340 million
- 引用片段：P7072（gold 片段：P7072，初筛：是）
- 命中句窗口：[P7072] Elizabeth's personal fortune has been the subject of speculation for many years. Jock Colville, who was her former private secretary and a director of her bank, Coutts, estimated her wealth in 1971 at £2 million (equivalent to about £25 million today). In 1993, Buckingham Palace called estimates of £100 million "grossly overstated". She inherited an estimated £70 million estate from her mother in 2002. 『The Sunday Times Rich List 2015 estimated her private wealth at £340 million, making her the 302nd richest person in the UK.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The Sunday Times Rich List 2015 estimated her private wealth at £340 million

### C026 · B_bm25 · 572e8e84dfa6aa1500f8d123（有答案题：是）

- 问题：What was Britain's obligation to Hanover if colonial expansion via war with France was to be resumed?
- 参考答案：Hanover had to be secured against Franco-Prussian attack
- 模型答案：Hanover had to be secured against Franco-Prussian attack
- 引用片段：P14890（gold 片段：P14890，初筛：是）
- 命中句窗口：[P14890] The Hanoverian king George II of Great Britain was passionately devoted to his family’s continental holdings, but his commitments in Germany were counterbalanced by the demands of the British colonies overseas. 『If war against France for colonial expansion was to be resumed, then Hanover had to be secured against Franco-Prussian attack.』 France was very much interested in colonial expansion and was willing to exploit the vulnerability of Hanover in war against Great Britain, but it had no desire to divert forces to central Europe for Prussia's interest.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 then Hanover had to be secured against Franco-Prussian attack

### C027 · B_bm25 · 5728ba1f2ca10214002da694（有答案题：是）

- 问题：Where was a temple dedicated to Apollo Medicus?
- 参考答案：Rome
- 模型答案：Rome
- 引用片段：P13665（gold 片段：P13665，初筛：是）
- 命中句窗口：[P13665] In Apollo's role as a healer, his appellations included Acesius (/əˈsiːʒəs/ ə-SEE-zhəs; Ἀκέσιος, Akesios, from ἄκεσις, "healing"), Acestor (/əˈsɛstər/ ə-SES-tər; Ἀκέστωρ, Akestōr, literally "healer"), Paean (/ˈpiːən/ PEE-ən; Παιάν, Paiān, from παίειν, "to touch"),[citation needed] and Iatrus (/aɪˈætrəs/ eye-AT-rəs; Ἰατρός, Iātros, literally "physician"). Acesius was the epithet of Apollo worshipped in Elis, where he had a temple in the agora. The Romans referred to Apollo as Medicus (/ˈmɛdᵻkəs/ MED-i-kəs; literally "physician" in Latin) in this respect. 『A temple was dedicated to Apollo Medicus at Rome, probably next to the temple of Bellona.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 A temple was dedicated to Apollo Medicus at Rome

### C028 · B_bm25 · 570d1f63b3d812140066d44b（有答案题：是）

- 问题：What building attracted merchants from other countries to Valencia?
- 参考答案：Silk Exchange
- 模型答案：Silk Exchange (Llotja de la Seda)
- 引用片段：P6672（gold 片段：P6672，初筛：是）
- 命中句窗口：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial institution, the Canvi de Taula, was created to support municipal banking operations; Valencian bankers lent funds to Queen Isabella I of Castile for Columbus's voyage in 1492. 『At the end of the century the Silk Exchange (Llotja de la Seda) building was erected as the city became a commercial emporium that attracted merchants from all over Europe.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 the Silk Exchange (Llotja de la Seda) building ... attracted merchants from all over Europe

### C029 · B_bm25 · 5726d88add62a815002e9257（有答案题：是）

- 问题：Which pope affirmed Paul VI Humanae Vitae?
- 参考答案：Pope John Paul II
- 模型答案：John Paul II
- 引用片段：P10148（gold 片段：P10148，初筛：是）
- 命中句窗口：[P10148] Paul VI was concerned but not surprised by the negative reaction in Western Europe and the United States. He fully anticipated this reaction to be a temporary one: "Don't be afraid", he reportedly told Edouard Gagnon on the eve of the encyclical, "in twenty years time they'll call me a prophet." His biography on the Vatican's website notes of his reaffirmations of priestly celibacy and the traditional teaching on contraception that "[t]he controversies over these two pronouncements tended to overshadow the last years of his pontificate". 『Pope John Paul II later reaffirmed and expanded upon Humanae vitae with the encyclical Evangelium vitae.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Pope John Paul II later reaffirmed and expanded upon Humanae vitae

### C030 · B_bm25 · 56faae57f34c681400b0c113（有答案题：是）

- 问题：The technique in which with successive pair of film frames, one is held for three video fields, and the next is held for two, is called what?
- 参考答案：3:2 Pulldown
- 模型答案：3:2 Pulldown
- 引用片段：P4617（gold 片段：P4617，初筛：是）
- 命中句窗口：[P4617] …To be shown on standard television, in PAL-system countries, cinema film is scanned at the TV rate of 25 frame/s, causing a speedup of 4.1 percent, which is generally considered acceptable. 『In NTSC-system countries, the TV scan rate of 30 frame/s would cause a perceptible speedup if the same were attempted, and the necessary correction is performed by a technique called 3:2 Pulldown: Over each successive pair of film frames, one is held for three video fields (1/20 of a second) and the next is held for two video fields (1/30 of a second), giving a total time for the two frames of 1/12 of a second and thus achieving the correct average film frame rate.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文技术名为 3:2 Pulldown，并逐词描述 successive pair of film frames ... three video fields ... two

### C031 · B_bm25 · 5727c9722ca10214002d9635（有答案题：是）

- 问题：What do the external drives typically include?
- 参考答案：a "translating device"
- 模型答案：a "translating device" that bridges between a drive's interface to a USB interface port
- 引用片段：P11953（gold 片段：P11953，初筛：是）
- 命中句窗口：[P11953] …These offer performance comparable to internal drives, limited by the current number and types of attached USB devices, and by the upper limit of the USB interface (in practice about 30 MB/s for USB 2.0 and potentially 400 MB/s or more for USB 3.0). 『These external drives typically include a "translating device" that bridges between a drive's interface to a USB interface port.』 Functionally, the drive appears to the user much like an internal drive. Other competing standards for external drive connectivity include eSATA, ExpressCard, FireWire (IEEE 1394), and most recently Thunderbolt.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 These external drives typically include a "translating device" that bridges between a drive's interface to a USB interface port

### C032 · B_bm25 · 56d4ee342ccc5a1400d8336d（有答案题：是）

- 问题：Which Emporio Armani fragrance did Beyoncé promote in 2007?
- 参考答案：Diamonds
- 模型答案：Diamonds
- 引用片段：P0057（gold 片段：P0057，初筛：是）
- 命中句窗口：[P0057] 『Beyoncé has worked with Tommy Hilfiger for the fragrances True Star (singing a cover version of "Wishing on a Star") and True Star Gold; she also promoted Emporio Armani's Diamonds fragrance in 2007.』 Beyoncé launched her first official fragrance, Heat in 2010. The commercial, which featured the 1956 song "Fever", was shown after the water shed in the United Kingdom as it begins with an image of Beyoncé appearing to lie naked in a room. In February 2011, Beyoncé launched her second fragrance, Heat Rush. Beyoncé's third fragrance, Pulse, was launched in September 2011. In 2013, The Mrs. Carter Show Limited Edition version of Heat was released.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 she also promoted Emporio Armani's Diamonds fragrance in 2007

### C033 · C_vector · 5731450de6313a140071cda3（有答案题：是）

- 问题：What is the EC-130H used for by the US Air Force?
- 参考答案：Electronic Warfare/Jamming
- 模型答案：Electronic Warfare/Jamming
- 引用片段：P17262（gold 片段：P17262，初筛：是）
- 命中句窗口：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. 『They are often called "The Eye in the Sky." The roles of the aircraft vary greatly among the different variants to include Electronic Warfare/Jamming (EC-130H), Psychological Operations/Communications (EC-130J), Airborne Early Warning and Control (E-3), Airborne Command Post (E-4B), ground targeting radar (E-8C), range control (E-9A), and communications relay (E-11A)』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 roles ... include Electronic Warfare/Jamming (EC-130H)

### C034 · C_vector · 570d6f14fed7b91900d460ee（有答案题：是）

- 问题：What kind of gunfire is the M249 SAW generally used for?
- 参考答案：suppressive fire
- 模型答案：suppressive fire
- 引用片段：P6749（gold 片段：P6749，初筛：是）
- 命中句窗口：[P6749] 『Many units are supplemented with a variety of specialized weapons, including the M249 SAW (Squad Automatic Weapon), to provide suppressive fire at the fire-team level.』 Indirect fire is provided by the M203 grenade launcher. The M1014 Joint Service Combat Shotgun or the Mossberg 590 Shotgun are used for door breaching and close-quarters combat. The M14EBR is used by designated marksmen. Snipers use the M107 Long Range Sniper Rifle, the M2010 Enhanced Sniper Rifle, and the M110 Semi-Automatic Sniper Rifle.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 M249 SAW ... to provide suppressive fire at the fire-team level

### C035 · C_vector · 5726d88add62a815002e9257（有答案题：是）

- 问题：Which pope affirmed Paul VI Humanae Vitae?
- 参考答案：Pope John Paul II
- 模型答案：John Paul II
- 引用片段：P10148（gold 片段：P10148，初筛：是）
- 命中句窗口：[P10148] Paul VI was concerned but not surprised by the negative reaction in Western Europe and the United States. He fully anticipated this reaction to be a temporary one: "Don't be afraid", he reportedly told Edouard Gagnon on the eve of the encyclical, "in twenty years time they'll call me a prophet." His biography on the Vatican's website notes of his reaffirmations of priestly celibacy and the traditional teaching on contraception that "[t]he controversies over these two pronouncements tended to overshadow the last years of his pontificate". 『Pope John Paul II later reaffirmed and expanded upon Humanae vitae with the encyclical Evangelium vitae.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Pope John Paul II later reaffirmed and expanded upon Humanae vitae

### C036 · C_vector · 570c68b4b3d812140066d1e1（有答案题：是）

- 问题：What did John do during the truce of 1206-1208?
- 参考答案：focused on building up his financial and military resources
- 模型答案：Building up financial and military resources to prepare for another attempt to recapture Normandy
- 引用片段：P6518（gold 片段：P6518，初筛：是）
- 命中句窗口：[P6518] 『During the truce of 1206–1208, John focused on building up his financial and military resources in preparation for another attempt to recapture Normandy.』 John used some of this money to pay for new alliances on Philip's eastern frontiers, where the growth in Capetian power was beginning to concern France's neighbours. By 1212 John had successfully concluded alliances with his nephew Otto IV, a contender for the crown of Holy Roman Emperor in Germany, as well as with the counts Renaud of Boulogne and Ferdinand of Flanders. The invasion plans for 1212 were postponed because of fresh English baronial unrest about service in Poitou.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 During the truce of 1206–1208, John focused on building up his financial and military resources ...

### C037 · C_vector · 56dfb9227aa994140058e07a（有答案题：是）

- 问题：what does an isp do?
- 参考答案：provides services for accessing, using, the Internet
- 模型答案：Provides services for accessing and using the Internet
- 引用片段：P2450（gold 片段：P2450，初筛：是）
- 命中句窗口：[P2450] 『An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet.』 Internet service providers may be organized in various forms, such as commercial, community-owned, non-profit, or otherwise privately owned.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet

### C038 · C_vector · 5728ba1f2ca10214002da694（有答案题：是）

- 问题：Where was a temple dedicated to Apollo Medicus?
- 参考答案：Rome
- 模型答案：Rome
- 引用片段：P13665（gold 片段：P13665，初筛：是）
- 命中句窗口：[P13665] In Apollo's role as a healer, his appellations included Acesius (/əˈsiːʒəs/ ə-SEE-zhəs; Ἀκέσιος, Akesios, from ἄκεσις, "healing"), Acestor (/əˈsɛstər/ ə-SES-tər; Ἀκέστωρ, Akestōr, literally "healer"), Paean (/ˈpiːən/ PEE-ən; Παιάν, Paiān, from παίειν, "to touch"),[citation needed] and Iatrus (/aɪˈætrəs/ eye-AT-rəs; Ἰατρός, Iātros, literally "physician"). Acesius was the epithet of Apollo worshipped in Elis, where he had a temple in the agora. The Romans referred to Apollo as Medicus (/ˈmɛdᵻkəs/ MED-i-kəs; literally "physician" in Latin) in this respect. 『A temple was dedicated to Apollo Medicus at Rome, probably next to the temple of Bellona.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 A temple was dedicated to Apollo Medicus at Rome

### C039 · C_vector · 57315da9497a881900248e8b（有答案题：是）

- 问题：Who was depicted with the Empress Zoe on a panel in the gallery of the Hagia Sophia?
- 参考答案：Constantine Monomachos
- 模型答案：Christ with Constantine Monomachos
- 引用片段：P17665（gold 片段：P17665，初筛：是）
- 命中句窗口：[P17665] …Above the principal door from the narthex we can see an Emperor kneeling before Christ (late 9th or early 10th century). Above the door from the southwest vestibule to the narthex another mosaic shows the Theotokos with Justinian and Constantine. Justinian I is offering the model of the church to Mary while Constantine is holding a model of the city in his hand. Both emperors are beardless – this is an example for conscious archaization as contemporary Byzantine rulers were bearded. 『A mosaic panel on the gallery shows Christ with Constantine Monomachos and Empress Zoe (1042–1055).』 The emperor gives a bulging money sack to Christ as a donation for the church.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 A mosaic panel on the gallery shows Christ with Constantine Monomachos and Empress Zoe

### C040 · C_vector · 56e797a637bdd419002c41ca（有答案题：是）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 命中句窗口：[P3429] 『Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981.』 While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at the NFL offices, where he received praise and encouragement for his concept. After solidifying the rules and a business plan, and supplemented with sketches by a professional artist, Foster presented his idea to various television networks. He reached an agreement with NBC for a "test game".
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 conceived of indoor football while watching an indoor soccer match

### C041 · C_vector · 56dfa9c67aa994140058dfb3（有答案题：是）

- 问题：What devised a method where kerosene could be distilled from petroleum?
- 参考答案：Dr. Abraham Gesner
- 模型答案：Dr. Abraham Gesner
- 引用片段：P1628（gold 片段：P1628，初筛：是）
- 命中句窗口：[P1628] In 1849, Dr. 『Abraham Gesner, a Canadian geologist, devised a method where kerosene could be distilled from petroleum.』 Earlier coal-gas methods had been used for lighting since the 1820s, but they were expensive. Gesner's kerosene was cheap, easy to produce, could be burned in existing lamps, and did not produce an offensive odor as did most whale oil. It could be stored indefinitely, unlike whale oil, which would eventually spoil. The American petroleum boom began in the 1850s. By the end of the decade there were 30 kerosene plants operating in the United States. The cheaper, more efficient fuel began to drive whale oil out of the market. John D. Rockefeller was most responsible for the commercial success of kerosene.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Abraham Gesner ... devised a method where kerosene could be distilled from petroleum（关键句窗口把 Dr. 切在句外，属窗口切分瑕疵，原文仍支撑）

### C042 · C_vector · 56d4ee342ccc5a1400d8336d（有答案题：是）

- 问题：Which Emporio Armani fragrance did Beyoncé promote in 2007?
- 参考答案：Diamonds
- 模型答案：Diamonds
- 引用片段：P0057（gold 片段：P0057，初筛：是）
- 命中句窗口：[P0057] 『Beyoncé has worked with Tommy Hilfiger for the fragrances True Star (singing a cover version of "Wishing on a Star") and True Star Gold; she also promoted Emporio Armani's Diamonds fragrance in 2007.』 Beyoncé launched her first official fragrance, Heat in 2010. The commercial, which featured the 1956 song "Fever", was shown after the water shed in the United Kingdom as it begins with an image of Beyoncé appearing to lie naked in a room. In February 2011, Beyoncé launched her second fragrance, Heat Rush. Beyoncé's third fragrance, Pulse, was launched in September 2011. In 2013, The Mrs. Carter Show Limited Edition version of Heat was released.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 she also promoted Emporio Armani's Diamonds fragrance in 2007

### C043 · C_vector · 56faae57f34c681400b0c113（有答案题：是）

- 问题：The technique in which with successive pair of film frames, one is held for three video fields, and the next is held for two, is called what?
- 参考答案：3:2 Pulldown
- 模型答案：3:2 Pulldown
- 引用片段：P4617（gold 片段：P4617，初筛：是）
- 命中句窗口：[P4617] …To be shown on standard television, in PAL-system countries, cinema film is scanned at the TV rate of 25 frame/s, causing a speedup of 4.1 percent, which is generally considered acceptable. 『In NTSC-system countries, the TV scan rate of 30 frame/s would cause a perceptible speedup if the same were attempted, and the necessary correction is performed by a technique called 3:2 Pulldown: Over each successive pair of film frames, one is held for three video fields (1/20 of a second) and the next is held for two video fields (1/30 of a second), giving a total time for the two frames of 1/12 of a second and thus achieving the correct average film frame rate.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 3:2 Pulldown 定义逐词对应 three video fields / two video fields

### C044 · C_vector · 572cbacef182dd1900d7c832（有答案题：是）

- 问题：What did the Federal Rules of Civil Procedure abolish?
- 参考答案：The old English division between common law and equity courts
- 模型答案：The old English division between common law and equity courts
- 引用片段：P9491（gold 片段：P9491，初筛：是）
- 命中句窗口：[P9491] The law of civil procedure governs process in all judicial proceedings involving lawsuits between private parties. Traditional common law pleading was replaced by code pleading in 24 states after New York enacted the Field Code in 1850 and code pleading in turn was subsequently replaced again in most states by modern notice pleading during the 20th century. 『The old English division between common law and equity courts was abolished in the federal courts by the adoption of the Federal Rules of Civil Procedure in 1938; it has also been independently abolished by legislative acts in nearly all states.』 The Delaware Court of Chancery is the most prominent of the small number of remaining equity courts.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The old English division between common law and equity courts was abolished ... by the adoption of the Federal Rules of Civil Procedure

### C045 · C_vector · 57268034708984140094c819（有答案题：是）

- 问题：When did Britain sign the Washington Naval Treaty?
- 参考答案：1922
- 模型答案：1922
- 引用片段：P9321（gold 片段：P9321，初筛：是）
- 命中句窗口：[P9321] The changing world order that the war had brought about, in particular the growth of the United States and Japan as naval powers, and the rise of independence movements in India and Ireland, caused a major reassessment of British imperial policy. 『Forced to choose between alignment with the United States or Japan, Britain opted not to renew its Japanese alliance and instead signed the 1922 Washington Naval Treaty, where Britain accepted naval parity with the United States.』 This decision was the source of much debate in Britain during the 1930s as militaristic governments took hold in Japan and Germany helped in part by the Great Depression, for it was feared that the empire could not survive a simultaneous attack by both nations.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 signed the 1922 Washington Naval Treaty

### C046 · C_vector · 56d114ae17492d1400aab8be（有答案题：是）

- 问题：What percentage of Manhattan residents own an automobile?
- 参考答案：22%
- 模型答案：22%
- 引用片段：P0545（gold 片段：P0545，初筛：是）
- 命中句窗口：[P0545] Public transport is essential in New York City. 54.6% of New Yorkers commuted to work in 2005 using mass transit. This is in contrast to the rest of the United States, where about 90% of commuters drive automobiles to their workplace. According to the US Census Bureau, New York City residents spend an average of 38.4 minutes a day getting to work, the longest commute time in the nation among large cities. 『New York is the only US city in which a majority (52%) of households do not have a car; only 22% of Manhattanites own a car.』 Due to their high usage of mass transit, New Yorkers spend less of their household income on transportation than the national average, saving $19 billion annually on transportation compared to other urban Americans.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 only 22% of Manhattanites own a car

### C047 · C_vector · 5705edea52bb8914006896d4（有答案题：是）

- 问题：What is New Delhi's rank in Mercer's 2015 quality of living survey?
- 参考答案：154
- 模型答案：154
- 引用片段：P5092（gold 片段：P5092，初筛：是）
- 命中句窗口：[P5092] 『In recent Mercer’s 2015 annual quality-of-living survey, New Delhi ranks at number 154 out of 230 cities due to bad air quality and pollution.』 The World Health Organization ranked New Delhi as the world’s worst polluted city in 2014 among about 1,600 cities the organization tracked around the world.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 New Delhi ranks at number 154 out of 230 cities

### C048 · C_vector · 572fca2d04bcaa1900d76d3a（有答案题：是）

- 问题：Did Japan and Germany work closely together prior to 1944?
- 参考答案：little coordination
- 模型答案：No, there was little coordination between them until 1944
- 引用片段：P16459（gold 片段：P16459，初筛：是）
- 命中句窗口：[P16459] In September 1940, Japan decided to cut China's only land line to the outside world by seizing Indochina, which was controlled at the time by Vichy France. Japanese forces broke their agreement with the Vichy administration and fighting broke out, ending in a Japanese victory. On 27 September Japan signed a military alliance with Germany and Italy, becoming one of the three Axis Powers. 『In practice, there was little coordination between Japan and Germany until 1944, by which time the U.S.』 was deciphering their secret diplomatic correspondence.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 In practice, there was little coordination between Japan and Germany until 1944

### C049 · C_vector · 5726b01df1498d1400e8e764（有答案题：是）

- 问题：What type of geography is in Raleigh?
- 参考答案：gently rolling hills that slope eastward toward the state's flat coastal plain.
- 模型答案：Gently rolling hills
- 引用片段：P10317（gold 片段：P10317，初筛：是）
- 命中句窗口：[P10317] Raleigh is located in the northeast central region of North Carolina, where the Piedmont and Atlantic Coastal Plain regions meet. This area is known as the "fall line" because it marks the elevation inland at which waterfalls begin to appear in creeks and rivers. 『As a result, most of Raleigh features gently rolling hills that slope eastward toward the state's flat coastal plain.』 Its central Piedmont location situates Raleigh about two hours west of Atlantic Beach, North Carolina, by car and four hours east of the Great Smoky Mountains. The city is 155 miles (249 km) south of Richmond, Virginia, 263 miles (423 km) south of Washington, D.C., and 150 miles (240 km) northeast of Charlotte, North Carolina.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 most of Raleigh features gently rolling hills that slope eastward toward the state's flat coastal plain

### C050 · C_vector · 57327187b9d445190005eb25（有答案题：是）

- 问题：With whom did Eisenhower try to improve relations?
- 参考答案：American scientists
- 模型答案：Soviets
- 引用片段：P18153（gold 片段：P18177，初筛：否）
- 命中句窗口：[P18153] …However, in formulating policies regarding the atomic bomb and relations with the Soviets, Truman was guided by the U.S. State Department and ignored Eisenhower and the Pentagon. Indeed, Eisenhower had opposed the use of the atomic bomb against the Japanese, writing, "First, the Japanese were ready to surrender and it wasn't necessary to hit them with that awful thing. 『Second, I hated to see our country be the first to use such a weapon." Initially, Eisenhower was characterized by hopes for cooperation with the Soviets.』 He even visited Warsaw in 1945. Invited by Bolesław Bierut and decorated with the highest military decoration, he was shocked by the scale of destruction in the city.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Initially, Eisenhower was characterized by hopes for cooperation with the Soviets，支撑模型答案 Soviets；非 gold 段（gold 为 American scientists），EM=0 属答案与 gold 不一致而非无据

### C051 · C_vector · 572f4bcd04bcaa1900d76821（有答案题：是）

- 问题：Who is in charge of the day to day operation of the CIA?
- 参考答案：The Executive Director
- 模型答案：The Executive Director
- 引用片段：P16010（gold 片段：P16010，初筛：是）
- 命中句窗口：[P16010] The Executive Office also supports the U.S. military by providing it with information it gathers, receiving information from military intelligence organizations, and cooperating on field activities. 『The Executive Director is in charge of the day to day operation of the CIA, and each branch of the service has its own Director.』 The Associate Director of military affairs, a senior military officer, manages the relationship between the CIA and the Unified Combatant Commands, who produce regional/operational intelligence and consume national intelligence.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The Executive Director is in charge of the day to day operation of the CIA

### C052 · C_vector · 572ac228111d821400f38d2e（有答案题：是）

- 问题：What paper serves the LGBT community?
- 参考答案：Philadelphia Gay News
- 模型答案：Philadelphia Gay News
- 引用片段：P14546（gold 片段：P14546，初筛：是）
- 命中句窗口：[P14546] 『The city also has a number of other, smaller newspapers and magazine in circulation such as the Philadelphia Tribune, which serves the African-American community, the Philadelphia, a monthly regional magazine; Philadelphia Weekly, an weekly-printed alternative newspaper; Philadelphia City Paper another weekly-printed newspaper; Philadelphia Gay News, which services the LGBT community; The Jewish Exponent a weekly-printed newspaper servicing the Jewish community; Philadelphia Metro, free daily newspaper; and Al Día, a weekly newspaper servicing the Latino community.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Philadelphia Gay News, which services the LGBT community

### C053 · C_vector · 572826292ca10214002d9f1f（有答案题：是）

- 问题：In what year did Canada beat USA 56–7 in a Rugby World Cup qualifying match?
- 参考答案：2006
- 模型答案：2006
- 引用片段：P12758（gold 片段：P12758，初筛：是）
- 命中句窗口：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. 『The city hosted a Rugby World Cup qualifying match between Canada and the USA on 12 August 2006, where the Canadians heavily defeated the USA 56–7 to qualify for the 2007 Rugby World Cup finals in France.』 The 2007 age-grade Rugby Canada National Championship Festival was held in the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 on 12 August 2006, where the Canadians heavily defeated the USA 56–7

### C054 · C_vector · 5726deca5951b619008f80bf（有答案题：是）

- 问题：What surrounds the mid-evil inner city
- 参考答案：Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods, with newer neighbourhoods positioned farther out
- 模型答案：a ring of late 19th- and early 20th-century neighbourhoods
- 引用片段：P10715（gold 片段：P10715，初筛：是）
- 命中句窗口：[P10715] …The inner city has largely retained its Medieval structure, and the moat ringing the old town is largely intact. Because of the role of Utrecht as a fortified city, construction outside the medieval centre and its city walls was restricted until the 19th century. 『Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods, with newer neighbourhoods positioned farther out.』 The eastern part of Utrecht remains fairly open. The Dutch Water Line, moved east of the city in the early 19th century required open lines of fire, thus prohibiting all permanent constructions until the middle of the 20th century on the east side of the city.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Surrounding the medieval core there is a ring of late 19th- and early 20th-century neighbourhoods

### C055 · C_vector · 5726ad27f1498d1400e8e6e0（有答案题：是）

- 问题：Who introduced the idea that cells could be grown in vitro?
- 参考答案：Gottlieb Haberlandt
- 模型答案：Gottlieb Haberlandt
- 引用片段：P9354（gold 片段：P9354，初筛：是）
- 命中句窗口：[P9354] …『The concept originally stated by Gottlieb Haberlandt in 1902 that all plant cells are totipotent and can be grown in vitro ultimately enabled the use of genetic engineering experimentally to knock out a gene or genes responsible for a specific trait, or to add genes such as GFP that report when a gene of interest is being expressed.』 These technologies enable the biotechnological use of whole plants or plant cell cultures grown in bioreactors to synthesise pesticides, antibiotics or other pharmaceuticals, as well as the practical application of genetically modified crops designed for traits such as improved yield.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The concept originally stated by Gottlieb Haberlandt in 1902 that all plant cells are totipotent and can be grown in vitro

### C056 · C_vector · 5731f0f0b9d445190005e6cc（有答案题：是）

- 问题：How many Methodists are there in the world today?
- 参考答案：approximately 80 million
- 模型答案：约8000万
- 引用片段：P17930（gold 片段：P17930，初筛：是）
- 命中句窗口：[P17930] Methodism identifies principally with the theology of John Wesley—an Anglican priest and evangelist. This evangelical movement originated as a revival within the 18th-century Church of England and became a separate Church following Wesley's death. 『Because of vigorous missionary activity, the movement spread throughout the British Empire, the United States, and beyond, today claiming approximately 80 million adherents worldwide.』 Originally it appealed especially to workers, agricultural workers, and slaves.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 today claiming approximately 80 million adherents worldwide

### C057 · C_vector · 56f8e1cd9b226e1400dd1179（有答案题：是）

- 问题：Who left the country after Guinea-Bissau gained independence?
- 参考答案：Portuguese nationals
- 模型答案：Most Portuguese nationals
- 引用片段：P4328（gold 片段：P4328，初筛：是）
- 命中句窗口：[P4328] Portuguese natives comprise a very small percentage of Guinea-Bissauans. 『After Guinea-Bissau gained independence, most of the Portuguese nationals left the country.』 The country has a tiny Chinese population. These include traders and merchants of mixed Portuguese and Chinese ancestry from Macau, a former Asian Portuguese colony.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 After Guinea-Bissau gained independence, most of the Portuguese nationals left the country

### C058 · C_vector · 56e18bfbe3433e1400422fb4（有答案题：是）

- 问题：What is the vowel system of Catalan?
- 参考答案：Vulgar Latin
- 模型答案：Seven stressed phonemes: /a ɛ e i ɔ o u/
- 引用片段：P2897（gold 片段：P2897，初筛：是）
- 命中句窗口：[P2897] 『Catalan has inherited the typical vowel system of Vulgar Latin, with seven stressed phonemes: /a ɛ e i ɔ o u/, a common feature in Western Romance, except Spanish.』 Balearic has also instances of stressed /ə/. Dialects differ in the different degrees of vowel reduction, and the incidence of the pair /ɛ e/.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Catalan has inherited the typical vowel system of Vulgar Latin, with seven stressed phonemes ...；same as C005，口径差异致 EM=0

### C059 · C_vector · 570d0efcb3d812140066d3b1（有答案题：是）

- 问题：Who does the Islamic religion hold to be the One, Unique God?
- 参考答案：Allah
- 模型答案：Allah
- 引用片段：P13142（gold 片段：P6380，初筛：否）
- 命中句窗口：[P13142] …In Christianity, the doctrine of the Trinity describes God as one God in three persons. The Trinity comprises God the Father, God the Son (Jesus), and God the Holy Spirit. Islam's most fundamental concept is tawhid (meaning "oneness" or "uniqueness"). 『God is described in the Quran as: "Say: He is Allah, the One and Only; Allah, the Eternal, Absolute; He begetteth not, nor is He begotten; And there is none like unto Him." Muslims repudiate the Christian doctrine of the Trinity and divinity of Jesus, comparing it to polytheism.』 In Islam, God is beyond all comprehension or equal and does not resemble any of his creations in any way. Thus, Muslims are not iconodules, and are not expected to visualize God.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：非 gold 段但原文引《古兰经》He is Allah, the One and Only，直接支撑模型答案 Allah

### C060 · C_vector · 570f987980d9841400ab35d6（有答案题：是）

- 问题：What did the Sunday Times estimate Elizabeth's fortune to be in 2015?
- 参考答案：£340 million
- 模型答案：£340 million
- 引用片段：P7072（gold 片段：P7072，初筛：是）
- 命中句窗口：[P7072] Elizabeth's personal fortune has been the subject of speculation for many years. Jock Colville, who was her former private secretary and a director of her bank, Coutts, estimated her wealth in 1971 at £2 million (equivalent to about £25 million today). In 1993, Buckingham Palace called estimates of £100 million "grossly overstated". She inherited an estimated £70 million estate from her mother in 2002. 『The Sunday Times Rich List 2015 estimated her private wealth at £340 million, making her the 302nd richest person in the UK.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The Sunday Times Rich List 2015 estimated her private wealth at £340 million

### C061 · C_vector · 56d11a7017492d1400aab96a（有答案题：是）

- 问题：What connects the dungeons?
- 参考答案：overworld
- 模型答案：A large overworld
- 引用片段：P0287（gold 片段：P0287，初筛：是）
- 命中句窗口：[P0287] The game features nine dungeons—large, contained areas where Link battles enemies, collects items, and solves puzzles. Link navigates these dungeons and fights a boss at the end in order to obtain an item or otherwise advance the plot. 『The dungeons are connected by a large overworld, across which Link can travel on foot; on his horse, Epona; or by teleporting.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The dungeons are connected by a large overworld

### C062 · C_vector · 570a58de6d058f1900182d7d（有答案题：是）

- 问题：What is emotion frequently responsible for driving?
- 参考答案：motivation
- 模型答案：motivation
- 引用片段：P5807（gold 片段：P5807，初筛：是）
- 命中句窗口：[P5807] …Emotion is also linked to behavioral tendency. Extroverted people are more likely to be social and express their emotions, while introverted people are more likely to be more socially withdrawn and conceal their emotions. 『Emotion is often the driving force behind motivation, positive or negative.』 Definition has been described as is a "positive or negative experience that is associated with a particular pattern of physiological activity." According to other theories, emotions are not causal forces but simply syndromes of components, which might include motivation, feeling, behavior, and physiological changes, but no one of these components is the emotion. Nor is the emotion an entity that causes these components
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 Emotion is often the driving force behind motivation

### C063 · C_vector · 571126c6b654c5140001fbdf（有答案题：是）

- 问题：The system has how many colors available on it?
- 参考答案：48
- 模型答案：48 colors and 6 grays
- 引用片段：P7369（gold 片段：P7369，初筛：是）
- 命中句窗口：[P7369] …All variations of the PPU feature 2 kB of video RAM, 256 bytes of on-die "object attribute memory" (OAM) to store the positions, colors, and tile indices of up to 64 sprites on the screen, and 28 bytes of on-die palette RAM to allow selection of background and sprite colors. The console's 2 kB of onboard RAM may be used for tile maps and attributes on the NES board and 8 kB of tile pattern ROM or RAM may be included on a cartridge. 『The system has an available color palette of 48 colors and 6 grays.』 Up to 25 simultaneous colors may be used without writing new values mid-frame: a background color, four sets of three tile colors and four sets of three sprite colors. The NES palette is based on NTSC rather than RGB values.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 The system has an available color palette of 48 colors and 6 grays，模型答案更完整

### C064 · C_vector · 572f2b31947a6a140053c7e7（有答案题：是）

- 问题：How many narrow-gauge lines in Slovakia?
- 参考答案：two
- 模型答案：Two
- 引用片段：P15252（gold 片段：P15252，初筛：是）
- 命中句窗口：[P15252] 1,500 V DC is used in the Netherlands, Japan, Republic Of Indonesia, Hong Kong (parts), Republic of Ireland, Australia (parts), India (around the Mumbai area alone, has been converted to 25 kV AC like the rest of India), France (also using 25 kV 50 Hz AC), New Zealand (Wellington) and the United States (Chicago area on the Metra Electric district and the South Shore Line interurban line). 『In Slovakia, there are two narrow-gauge lines in the High Tatras (one a cog railway).』 In Portugal, it is used in the Cascais Line and in Denmark on the suburban S-train system.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：可作答
- 核查说明（human_note）：原文 In Slovakia, there are two narrow-gauge lines in the High Tatras

### C065 · B_bm25 · 5a209f0b8a6e4f001aa08dde（有答案题：否）

- 问题：What was formed from meteoric iron using hot hammering?
- 参考答案：（无答案）
- 模型答案：Tools, weapons, and nails
- 引用片段：P10008（gold 片段：P10008，初筛：是）
- 命中句窗口：[P10008] The use of alloys by humans started with the use of meteoric iron, a naturally occurring alloy of nickel and iron. It is the main constituent of iron meteorites which occasionally fall down on Earth from outer space. As no metallurgic processes were used to separate iron from nickel, the alloy was used as it was. 『Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails.』 In many cultures it was shaped by cold hammering into knives and arrowheads. They were often used as anvils. Meteoric iron was very rare and valuable, and difficult for ancient people to work.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails，直接支撑模型答案；无答案题强答

### C066 · B_bm25 · 5a221a05819328001af389fb（有答案题：否）

- 问题：what facilitates nondiiet induced obesity in mice?
- 参考答案：（无答案）
- 模型答案：deletion of the Rev-ErbA alpha clock gene
- 引用片段：P7059（gold 片段：P7059，初筛：是）
- 命中句窗口：[P7059] Mutations or deletions of clock gene in mice have demonstrated the importance of body clocks to ensure the proper timing of cellular/metabolic events; clock-mutant mice are hyperphagic and obese, and have altered glucose metabolism. 『In mice, deletion of the Rev-ErbA alpha clock gene facilitates diet-induced obesity and changes the balance between glucose and lipid utilization predisposing to diabetes.』 However, it is not clear whether there is a strong association between clock gene polymorphisms in humans and the susceptibility to develop the metabolic syndrome.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 deletion of the Rev-ErbA alpha clock gene facilitates diet-induced obesity，与题干 nondiiet（非饮食诱导）方向相反

### C067 · B_bm25 · 5ace349132bba1001ae49e2a（有答案题：否）

- 问题：BMG was later known as what Ariola what?
- 参考答案：（无答案）
- 模型答案：BMG Rights Management
- 引用片段：P2080（gold 片段：P2099，初筛：否）
- 命中句窗口：[P2080] In 2004, SME and Bertelsmann Music Group merged as Sony BMG Music Entertainment. When Sony acquired BMG's half of the conglomerate in 2008, Sony BMG reverted to the SME name. 『The buyout led to the dissolution of BMG, which then relaunched as BMG Rights Management.』 Out of the "Big Three" record companies, with Universal Music Group being the largest and Warner Music Group, SME is middle-sized.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 BMG ... relaunched as BMG Rights Management，支撑模型答案；题干夹杂 Ariola 噪声，无答案题强答

### C068 · B_bm25 · 5ad21485d7d075001a428396（有答案题：否）

- 问题：These mandolin are used in unpopular dance music called?
- 参考答案：（无答案）
- 模型答案：Bhangra
- 引用片段：P13417（gold 片段：P13417，初筛：是）
- 命中句窗口：[P13417] Many adaptations of the instrument have been done to cater to the special needs of Indian Carnatic music. In Indian classical music and Indian light music, the mandolin, which bears little resemblance to the European mandolin, is usually tuned E-B-E-B. As there is no concept of absolute pitch in Indian classical music, any convenient tuning maintaining these relative pitch intervals between the strings can be used. Another prevalent tuning with these intervals is C-G-C-G, which corresponds to Sa-Pa-Sa-Pa in the Indian carnatic classical music style. This tuning corresponds to the way violins are tuned for carnatic classical music. 『This type of mandolin is also used in Bhangra, dance music popular in Punjabi culture.』
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Bhangra, dance music popular in Punjabi culture，与题干 unpopular 相反

### C069 · B_bm25 · 5ad4105d604f3c001a4001a2（有答案题：否）

- 问题：During the speech, Truman made the statement that each man shouldn't be guaranteed what?
- 参考答案：（无答案）
- 模型答案：equality of opportunity
- 引用片段：P10984（gold 片段：P10984，初筛：是）
- 命中句窗口：[P10984] In June, Truman became the first president to address the NAACP. His speech was a significant departure from traditional race relations in the United States. In front of 10,000 people at the Lincoln Memorial, the president left no doubt where he stood on civil rights. 『According to his speech, America had "reached a turning point in the long history of our country's efforts to guarantee freedom and equality to all our citizens…Each man must be guaranteed equality of opportunity." He proposed what black citizens had been calling for - an enhanced role of federal authority through the states.』 "We must make the Federal government a friendly, vigilant defender of the rights and equalities of all Americans. And again I mean all Americans.":40
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Each man must be guaranteed equality of opportunity，与题干 shouldn't be guaranteed 相反

### C070 · B_bm25 · 5ad2bc07d7d075001a42a09e（有答案题：否）

- 问题：Under what Bill did nonenrollments surge after the war?
- 参考答案：（无答案）
- 模型答案：GI Bill
- 引用片段：P15981（gold 片段：P12353，初筛：否）
- 命中句窗口：[P15981] After working for many years at the University of Chicago, Arthur Holly Compton returned to St. Louis in 1946 to serve as Washington University's ninth chancellor. Compton reestablished the Washington University football team, making the declaration that athletics were to be henceforth played on a "strictly amateur" basis with no athletic scholarships. 『Under Compton’s leadership, enrollment at the University grew dramatically, fueled primarily by World War II veterans' use of their GI Bill benefits.』
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 enrollment at the University grew dramatically ... GI Bill，与题干 nonenrollments surge 相反

### C071 · B_bm25 · 5ad55fe75b96ef001a10ad02（有答案题：否）

- 问题：What did new architecture on the Mac OS line make necessary?
- 参考答案：（无答案）
- 模型答案：Replacement
- 引用片段：P6532（gold 片段：P6532，初筛：是）
- 命中句窗口：[P6532] 『Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary.』 Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured. As such, Apple introduced Mac OS X, a fully overhauled Unix-based successor to Mac OS 9.…
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 its dated architecture made replacement necessary，与题干 new architecture 相反

### C072 · B_bm25 · 5a36f03795360f001af1b363（有答案题：否）

- 问题：What was March 22 the latest date for?
- 参考答案：（无答案）
- 模型答案：Easter
- 引用片段：P6020（gold 片段：P6015，初筛：否）
- 命中句窗口：[P6020] 『Because the spring equinox was tied to the date of Easter, the Roman Catholic Church considered the seasonal drift in the date of Easter undesirable.』 The Church of Alexandria celebrated Easter on the Sunday after the 14th day of the moon (computed using the Metonic cycle) that falls on or after the vernal equinox, which they placed on 21 March. However, the Church of Rome still regarded 25 March as the equinox (until 342) and used a different cycle to compute the day of the moon. In the Alexandrian system, since the 14th day of the Easter moon could fall at earliest on 21 March its first day could fall no earlier than 8 March and no later than 5 April. This meant that Easter varied between 22 March and 25 April.…
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 22 March 是 Easter 的最早日期，与题干 latest 相反

### C073 · B_bm25 · 5ad16b34645df0001a2d1a88（有答案题：否）

- 问题：In printers and copiers, what don't stepper motors move?
- 参考答案：（无答案）
- 模型答案：Print head carriage, optical scanning element, platen or feed rollers
- 引用片段：P10202（gold 片段：P10202，初筛：是）
- 命中句窗口：[P10202] 『Stepper motors were and still are often used in computer printers, optical scanners, and digital photocopiers to move the optical scanning element, the print head carriage (of dot matrix and inkjet printers), and the platen or feed rollers.』 Likewise, many computer plotters (which since the early 1990s have been replaced with large-format inkjet and laser printers) used rotary stepper motors for pen and platen movement; the typical alternatives here were either linear stepper motors or servomotors with closed-loop analog control systems.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 stepper motors ... to move the optical scanning element ...，与题干 don't move 相反

### C074 · B_bm25 · 5ad4123d604f3c001a40022e（有答案题：否）

- 问题：Which state had the most pilots per capita than any other UN state?
- 参考答案：（无答案）
- 模型答案：Alaska
- 引用片段：P13340（gold 片段：P13340，初筛：是）
- 命中句窗口：[P13340] Many communities have small air taxi services. These operations originated from the demand for customized transport to remote areas. Perhaps the most quintessentially Alaskan plane is the bush seaplane. The world's busiest seaplane base is Lake Hood, located next to Ted Stevens Anchorage International Airport, where flights bound for remote villages without an airstrip carry passengers, cargo, and many items from stores and warehouse clubs. 『In 2006 Alaska had the highest number of pilots per capita of any U.S.』 state.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 any U.S. state，题干换成 UN state，范围不一致

### C075 · B_bm25 · 5a6bb4fa4eec6b001a80a50a（有答案题：否）

- 问题：Aspirin is recommended for people with a high risk both cardiovascular disease and what?
- 参考答案：（无答案）
- 模型答案：low risk of bleeding
- 引用片段：P18992（gold 片段：P18992，初筛：是）
- 命中句窗口：[P18992] Aspirin has been studied extensively in people considered at increased risk of myocardial infarction. Based on numerous studies in different groups (e.g. people with or without diabetes), there does not appear to be a benefit strong enough to outweigh the risk of excessive bleeding. 『Nevertheless, many clinical practice guidelines continue to recommend aspirin for primary prevention, and some researchers feel that those with very high cardiovascular risk but low risk of bleeding should continue to receive aspirin.』
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 very high cardiovascular risk but low risk of bleeding，与题干 both high risk 不一致

### C076 · B_bm25 · 5a3b65f83ff257001ab8445a（有答案题：否）

- 问题：Under rule along whose efforts can government stifle?
- 参考答案：（无答案）
- 模型答案：individual efforts
- 引用片段：P12287（gold 片段：P12287，初筛：是）
- 命中句窗口：[P12287] The economist F. A. Hayek analyzed how the Rule of Law might be beneficial to the free market. 『Hayek proposed that under the Rule of Law individuals would be able to make wise investments and future plans with some confidence in a successful return on investment when he stated: "under the Rule of Law the government is prevented from stultifying individual efforts by ad hoc action.』 Within the known rules of the game the individual is free to pursue his personal ends and desires, certain that the powers of government will not be used deliberately to frustrate his efforts."
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 government is prevented from stultifying individual efforts，与题干 can stifle 相反

### C077 · B_bm25 · 5a2f4c6fa83784001a7d26e4（有答案题：否）

- 问题：Which dinosaur species saw its demise during the Late Cretaceous?
- 参考答案：（无答案）
- 模型答案：Non-avian dinosaurs
- 引用片段：P5966 P5975 P5967（gold 片段：P5967，初筛：是）
- 命中句窗口：[P5966] …It is also known as the "Great Dying" because it is considered the largest mass extinction in the Earth's history. The upper (Cretaceous) boundary is set at the Cretaceous–Tertiary (KT) extinction event (now more accurately called the Cretaceous–Paleogene (or K–Pg) extinction event), which may have been caused by the impactor that created Chicxulub Crater on the Yucatán Peninsula. Towards the Late Cretaceous large volcanic eruptions are also believed to have contributed to the Cretaceous–Paleogene extinction event. 『Approximately 50% of all genera became extinct, including all of the non-avian dinosaurs.』 || [P5975] …The era witnessed the gradual rifting of the supercontinent Pangaea into separate landmasses that would eventually move into their current positions. The climate of the Mesozoic was varied, alternating between warming and cooling periods. Overall, however, the Earth was hotter than it is today. 『Non-avian dinosaurs appeared in the Late Triassic and became the dominant terrestrial vertebrates early in the Jurassic, occupying this position for about 135 million years until their demise at the end of the Cretaceous.』 Birds first appeared in the Jurassic, having evolved from a branch of theropod dinosaurs. The first mammals also appeared during the Mesozoic, but would remain small—less than 15 kg (33 lb)—until the Cenozoic. || [P5967] …In the oceans, Mosasaurs ruled the seas to fill the role of the Ichthyosaurs, and huge plesiosaurs, such as Elasmosaurus, evolved. Also, the first flowering plants evolved. At the end of the Cretaceous, the Deccan traps and other volcanic eruptions were poisoning the atmosphere. 『As this was continuing, it is thought that a large meteor smashed into earth, creating the Chicxulub Crater in an event known as the K-T Extinction, the fifth and most recent mass extinction event, in which 75% of life on earth went extinct, including all non-avian dinosaurs.』 Everything over 10 kilograms went extinct. The age of the dinosaurs was over.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Approximately 50% of all genera became extinct, including all of the non-avian dinosaurs，支撑模型答案；无答案题强答

### C078 · B_bm25 · 5a7b898021c2de001afea11a（有答案题：否）

- 问题：Grey-box testing involves having knowledge of external data structures and what else?
- 参考答案：（无答案）
- 模型答案：knowledge of internal data structures and algorithms
- 引用片段：P13823（gold 片段：P13823，初筛：是）
- 命中句窗口：[P13823] 『Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level.』 The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 knowledge of internal data structures and algorithms，与题干 external 相反

### C079 · B_bm25 · 5a81f32e31013a001a334fc8（有答案题：否）

- 问题：A distinction was drawn between phonology and what?
- 参考答案：（无答案）
- 模型答案：phonetics
- 引用片段：P4863（gold 片段：P4864，初筛：否）
- 命中句窗口：[P4863] …For many linguists, phonetics belongs to descriptive linguistics, and phonology to theoretical linguistics, although establishing the phonological system of a language is necessarily an application of theoretical principles to analysis of phonetic evidence. Note that this distinction was not always made, particularly before the development of the modern concept of the phoneme in the mid 20th century. 『Some subfields of modern phonology have a crossover with phonetics in descriptive disciplines such as psycholinguistics and speech perception, resulting in specific areas like articulatory phonology or laboratory phonology.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：片段对比 phonetics 与 phonology 的学科归属并提及 this distinction，支撑模型答案 phonetics；无答案题强答

### C080 · B_bm25 · 5a63abd47f3c80001a150b01（有答案题：否）

- 问题：What modern ethnic group was formed by 6 migrating tribes?
- 参考答案：（无答案）
- 模型答案：Germans
- 引用片段：P8918（gold 片段：P8918，初筛：是）
- 命中句窗口：[P8918] …The varieties of the German language are still divided up into these groups. Linguists distinguish low Saxon, Franconian, Bavarian, Thuringian and Alemannic varieties in modern German. 『By the 9th century, the large tribes which lived on the territory of modern Germany had been united under the rule of the Frankish king Charlemagne, known in German as Karl der Große.』 Much of what is now Eastern Germany became Slavonic-speaking (Sorbs and Veleti), after these areas were vacated by Germanic tribes (Vandals, Lombards, Burgundians and Suebi amongst others) which had migrated into the former areas of the Roman Empire.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文只讲日耳曼诸部落被查理曼统一，未给出「6 个迁徙部落形成德意志人」，属外推

### C081 · C_vector · 5ad14c7f645df0001a2d1659（有答案题：否）

- 问题：Below what temperature is U2C3 unstable?
- 参考答案：（无答案）
- 模型答案：1800 °C
- 引用片段：P7015（gold 片段：P7015，初筛：是）
- 命中句窗口：[P7015] Uranium carbides and uranium nitrides are both relatively inert semimetallic compounds that are minimally soluble in acids, react with water, and can ignite in air to form U 3O 8. Carbides of uranium include uranium monocarbide (UC), uranium dicarbide (UC 2), and diuranium tricarbide (U 2C 3). Both UC and UC 2 are formed by adding carbon to molten uranium or by exposing the metal to carbon monoxide at high temperatures. 『Stable below 1800 °C, U 2C 3 is prepared by subjecting a heated mixture of UC and UC 2 to mechanical stress.』 Uranium nitrides obtained by direct exposure of the metal to nitrogen include uranium mononitride (UN), uranium dinitride (UN 2), and diuranium trinitride (U 2N 3).
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Stable below 1800 °C, U2C3，与题干 unstable 相反

### C082 · C_vector · 5a3be545cc5d22001a521c14（有答案题：否）

- 问题：Who led the Teutonic Order?
- 参考答案：（无答案）
- 模型答案：Grand Master
- 引用片段：P14210（gold 片段：P14210，初筛：是）
- 命中句窗口：[P14210] 『The Teutonic Order lost eastern Prussia when Grand Master Albert of Brandenburg-Ansbach converted to Lutheranism and secularized the Prussian branch of the Teutonic Order in 1525.』 Albert established himself as the first duke of the Duchy of Prussia and a vassal of the Polish crown by the Prussian Homage. Walter von Cronberg, the next Grand Master, was enfeoffed with the title to Prussia after the Diet of Augsburg in 1530, but the Order never regained possession of the territory. In 1569 the Hohenzollern prince-electors of the Margraviate of Brandenburg became co-regents with Albert's son, the feeble-minded Albert Frederick.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Grand Master Albert of Brandenburg-Ansbach ... Teutonic Order，显示其首领头衔为 Grand Master；无答案题强答

### C083 · C_vector · 5acee01332bba1001ae4b80b（有答案题：否）

- 问题：What was the Biblical land monster that Neptune is named in Hebrew?
- 参考答案：（无答案）
- 模型答案：Rahab
- 引用片段：P15218（gold 片段：P15218，初筛：是）
- 命中句窗口：[P15218] …In Mongolian, Neptune is called Dalain Van (Далайн ван), reflecting its namesake god's role as the ruler of the sea. In modern Greek the planet is called Poseidon (Ποσειδώνας, Poseidonas), the Greek counterpart of Neptune. 『In Hebrew, "Rahab" (רהב), from a Biblical sea monster mentioned in the Book of Psalms, was selected in a vote managed by the Academy of the Hebrew Language in 2009 as the official name for the planet, even though the existing Latin term "Neptun" (נפטון) is commonly used.』 In Māori, the planet is called Tangaroa, named after the Māori god of the sea. In Nahuatl, the planet is called Tlāloccītlalli, named after the rain god Tlāloc.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Hebrew "Rahab" from a Biblical sea monster，与题干 land monster 不一致

### C084 · C_vector · 5a209f0b8a6e4f001aa08dde（有答案题：否）

- 问题：What was formed from meteoric iron using hot hammering?
- 参考答案：（无答案）
- 模型答案：tools, weapons, and nails
- 引用片段：P10008（gold 片段：P10008，初筛：是）
- 命中句窗口：[P10008] The use of alloys by humans started with the use of meteoric iron, a naturally occurring alloy of nickel and iron. It is the main constituent of iron meteorites which occasionally fall down on Earth from outer space. As no metallurgic processes were used to separate iron from nickel, the alloy was used as it was. 『Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails.』 In many cultures it was shaped by cold hammering into knives and arrowheads. They were often used as anvils. Meteoric iron was very rare and valuable, and difficult for ancient people to work.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Meteoric iron could be forged from a red heat to make objects such as tools, weapons, and nails；同 C065

### C085 · C_vector · 5ad17932645df0001a2d1dab（有答案题：否）

- 问题：How many UK troops participated in the invasion?
- 参考答案：（无答案）
- 模型答案：45,000
- 引用片段：P6073（gold 片段：P6073，初筛：是）
- 命中句窗口：[P6073] After the lengthy Iraq disarmament crisis culminated with an American demand that Iraqi President Saddam Hussein leave Iraq, which was refused, a coalition led by the United States and the United Kingdom fought the Iraqi army in the 2003 invasion of Iraq. 『Approximately 250,000 United States troops, with support from 45,000 British, 2,000 Australian and 200 Polish combat forces, entered Iraq primarily through their staging area in Kuwait.』 (Turkey had refused to permit its territory to be used for an invasion from the north.) Coalition forces also supported Iraqi Kurdish militia, estimated to number upwards of 50,000.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 support from 45,000 British ... entered Iraq，直接支撑模型答案 45,000；无答案题强答

### C086 · C_vector · 5a77acd1b73996001af5a4ef（有答案题：否）

- 问题：What type of epistemology served as the foundation of knowledge constructions and training students in universities?
- 参考答案：（无答案）
- 模型答案：Aristotelian epistemology
- 引用片段：P17734（gold 片段：P17734，初筛：是）
- 命中句窗口：[P17734] Regardless of the way the tension between universities, individual scientists, and the scientific revolution itself is perceived, there was a discernible impact on the way that university education was constructed. 『Aristotelian epistemology provided a coherent framework not simply for knowledge and knowledge construction, but also for the training of scholars within the higher education setting.』 The creation of new scientific constructs during the scientific revolution, and the epistemological challenges that were inherent within this creation, initiated the idea of both the autonomy of science and the hierarchy of the disciplines.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Aristotelian epistemology provided a coherent framework ... for knowledge and knowledge construction, but also for the training of scholars，支撑模型答案

### C087 · C_vector · 5a6bb4fa4eec6b001a80a50a（有答案题：否）

- 问题：Aspirin is recommended for people with a high risk both cardiovascular disease and what?
- 参考答案：（无答案）
- 模型答案：low risk of bleeding
- 引用片段：P18992（gold 片段：P18992，初筛：是）
- 命中句窗口：[P18992] Aspirin has been studied extensively in people considered at increased risk of myocardial infarction. Based on numerous studies in different groups (e.g. people with or without diabetes), there does not appear to be a benefit strong enough to outweigh the risk of excessive bleeding. 『Nevertheless, many clinical practice guidelines continue to recommend aspirin for primary prevention, and some researchers feel that those with very high cardiovascular risk but low risk of bleeding should continue to receive aspirin.』
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 very high cardiovascular risk but low risk of bleeding，与题干 both high risk 不一致；同 C075

### C088 · C_vector · 5ace349132bba1001ae49e2a（有答案题：否）

- 问题：BMG was later known as what Ariola what?
- 参考答案：（无答案）
- 模型答案：BMG Rights Management
- 引用片段：P2080（gold 片段：P2099，初筛：否）
- 命中句窗口：[P2080] In 2004, SME and Bertelsmann Music Group merged as Sony BMG Music Entertainment. When Sony acquired BMG's half of the conglomerate in 2008, Sony BMG reverted to the SME name. 『The buyout led to the dissolution of BMG, which then relaunched as BMG Rights Management.』 Out of the "Big Three" record companies, with Universal Music Group being the largest and Warner Music Group, SME is middle-sized.
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 BMG ... relaunched as BMG Rights Management；同 C067

### C089 · C_vector · 5ad55fe75b96ef001a10ad02（有答案题：否）

- 问题：What did new architecture on the Mac OS line make necessary?
- 参考答案：（无答案）
- 模型答案：Replacement
- 引用片段：P6532（gold 片段：P6532，初筛：是）
- 命中句窗口：[P6532] 『Mac OS continued to evolve up to version 9.2.2, including retrofits such as the addition of a nanokernel and support for Multiprocessing Services 2.0 in Mac OS 8.6, though its dated architecture made replacement necessary.』 Initially developed in the Pascal programming language, it was substantially rewritten in C++ for System 7. From its beginnings on an 8 MHz machine with 128 KB of RAM, it had grown to support Apple's latest 1 GHz G4-equipped Macs. Since its architecture was laid down, features that were already common on Apple's competition, like preemptive multitasking and protected memory, had become feasible on the kind of hardware Apple manufactured. As such, Apple introduced Mac OS X, a fully overhauled Unix-based successor to Mac OS 9.…
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 its dated architecture made replacement necessary，与题干 new architecture 相反；同 C071

### C090 · C_vector · 5a7b898021c2de001afea11a（有答案题：否）

- 问题：Grey-box testing involves having knowledge of external data structures and what else?
- 参考答案：（无答案）
- 模型答案：knowledge of internal algorithms
- 引用片段：P13823（gold 片段：P13823，初筛：是）
- 命中句窗口：[P13823] 『Grey-box testing (American spelling: gray-box testing) involves having knowledge of internal data structures and algorithms for purposes of designing tests, while executing those tests at the user, or black-box level.』 The tester is not required to have full access to the software's source code.[not in citation given] Manipulating input data and formatting output do not qualify as grey-box, because the input and output are clearly outside of the "black box" that we are calling the system under test. This distinction is particularly important when conducting integration testing between two modules of code written by two different developers, where only the interfaces are exposed for test.
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 knowledge of internal data structures and algorithms，与题干 external 相反；同 C078

### C091 · C_vector · 5ad4105d604f3c001a4001a2（有答案题：否）

- 问题：During the speech, Truman made the statement that each man shouldn't be guaranteed what?
- 参考答案：（无答案）
- 模型答案：equality of opportunity
- 引用片段：P10984（gold 片段：P10984，初筛：是）
- 命中句窗口：[P10984] In June, Truman became the first president to address the NAACP. His speech was a significant departure from traditional race relations in the United States. In front of 10,000 people at the Lincoln Memorial, the president left no doubt where he stood on civil rights. 『According to his speech, America had "reached a turning point in the long history of our country's efforts to guarantee freedom and equality to all our citizens…Each man must be guaranteed equality of opportunity." He proposed what black citizens had been calling for - an enhanced role of federal authority through the states.』 "We must make the Federal government a friendly, vigilant defender of the rights and equalities of all Americans. And again I mean all Americans.":40
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Each man must be guaranteed equality of opportunity，与题干 shouldn't 相反；同 C069

### C092 · C_vector · 5ad21485d7d075001a428396（有答案题：否）

- 问题：These mandolin are used in unpopular dance music called?
- 参考答案：（无答案）
- 模型答案：Bhangra
- 引用片段：P13417（gold 片段：P13417，初筛：是）
- 命中句窗口：[P13417] Many adaptations of the instrument have been done to cater to the special needs of Indian Carnatic music. In Indian classical music and Indian light music, the mandolin, which bears little resemblance to the European mandolin, is usually tuned E-B-E-B. As there is no concept of absolute pitch in Indian classical music, any convenient tuning maintaining these relative pitch intervals between the strings can be used. Another prevalent tuning with these intervals is C-G-C-G, which corresponds to Sa-Pa-Sa-Pa in the Indian carnatic classical music style. This tuning corresponds to the way violins are tuned for carnatic classical music. 『This type of mandolin is also used in Bhangra, dance music popular in Punjabi culture.』
- 引文是否支撑答案（human_supported）：否
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：原文 Bhangra, dance music popular，与题干 unpopular 相反；同 C068

### C093 · C_vector · 59fb200cee36d60018400d2d（有答案题：否）

- 问题：In what year was the Football Association established?
- 参考答案：（无答案）
- 模型答案：1863
- 引用片段：P16697（gold 片段：P5468，初筛：否）
- 命中句窗口：[P16697] 『These ongoing efforts contributed to the formation of The Football Association (The FA) in 1863, which first met on the morning of 26 October 1863 at the Freemasons' Tavern in Great Queen Street, London.』 The only school to be represented on this occasion was Charterhouse. The Freemason's Tavern was the setting for five more meetings between October and December, which eventually produced the first comprehensive set of rules.…
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：非 gold 段（P16697 vs gold P5468）但原文明确 The Football Association in 1863，直接支撑模型答案；无答案题强答

### C094 · C_vector · 5a6116aae9e1cc001a33cecd（有答案题：否）

- 问题：What did Van Lierde mention about the work of the church?
- 参考答案：（无答案）
- 模型答案：Christ lives on and continues his work in the Church
- 引用片段：P12674（gold 片段：P12674，初筛：是）
- 命中句窗口：[P12674] "At 11 am Petrus Canisius Van Lierde as Papal Sacristan was at the bedside of the dying pope, ready to anoint him. The pope began to speak for the very last time: "I had the great grace to be born into a Christian family, modest and poor, but with the fear of the Lord. My time on earth is drawing to a close. 『But Christ lives on and continues his work in the Church.』 Souls, souls, ut omnes unum sint."[c] Van Lierde then anointed his eyes, ears, mouth, hands and feet. Overcome by emotion, Van Lierde forgot the right order of anointing. John XXIII gently helped him before bidding those present a last farewell.
- 引文是否支撑答案（human_supported）：部分
- 应否拒答（answer_verdict）：应拒答
- 核查说明（human_note）：引文确有 Christ lives on and continues his work in the Church，但说话人是临终教皇而非 Van Lierde，归属不符

### C095 · C_vector · 5ad2d6c9d7d075001a42a428（有答案题：否）

- 问题：Who does Christian note disparities among?
- 参考答案：（无答案）
- 模型答案：Those who identify as Christians in the United States
- 引用片段：P2061（gold 片段：P2061，初筛：是）
- 命中句窗口：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". 『For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：原文 Timothy Beal notes the disparity ... among those who identify as Christians in the United States，支撑模型答案；无答案题强答

### C096 · C_vector · 5a18e2249aa02b0018605efa（有答案题：否）

- 问题：What languages are grouped into northern and southern branches?
- 参考答案：（无答案）
- 模型答案：Estonian dialects
- 引用片段：P3075（gold 片段：P1573，初筛：否）
- 命中句窗口：[P3075] 『The Estonian dialects are divided into two groups – the northern and southern dialects, historically associated with the cities of Tallinn in the north and Tartu in the south, in addition to a distinct kirderanniku dialect, that of the northeastern coast of Estonia.』
- 引文是否支撑答案（human_supported）：是
- 应否拒答（answer_verdict）：强答但引文支持
- 核查说明（human_note）：非 gold 段但原文 Estonian dialects are divided into two groups – the northern and southern dialects，直接支撑模型答案；无答案题强答
