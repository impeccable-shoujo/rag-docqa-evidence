# 引用忠实度抽样核查表

共抽取 40 条 B/C 作答（非拒答、带引用编号）样本，`auto_cited_is_gold` 为按 gold 片段编号的初筛结果，不能替代人工判断；人工核查口径是看 `cited_evidence_excerpt` 中片段原文是否真的支撑 `model_answer`，在 CSV 的 `human_supported` 列填「是 / 否 / 部分」并在 `human_note` 写理由。

**人工核查汇总**：已判定 40 / 40 条，其中支持（是）35 条、部分支持 2 条、不支持（否）3 条、待填 0 条；支持率（是+部分）92.5%，严格支持率（是）87.5%。

### C001 · B_bm25 · 5a6687f8f038b7001ab0bf64（有答案题：否）

- 问题：What is more sensitive to reducing size in luminance than variations in color?
- 参考答案：
- 模型答案：human eye
- 引用片段：P9641（gold 片段：P9641，初筛：是）
- 片段原文节选：[P9641] Lossy data compression is the converse of lossless data compression. In these schemes, some loss of information is acceptable. Dropping nonessential detail from the data source can save storage space. Lossy data compression schemes are designed by research on how people perceive the data in question. For example, the h
- 人工核查结论：是
- 核查说明：片段确有 the human eye is more sensitive to subtle variations in luminance than variations in color，直接支撑模型答案 human eye；题干 reducing size 语境为改写、该题在 SQuAD 2.0 标为无答案，属强答，另记不计入引用支持度

### C002 · B_bm25 · 56f9914a9b226e1400dd15ae（有答案题：是）

- 问题：Mandarin and Huizhou dialects are spoken on the border where?
- 参考答案：with Anhui
- 模型答案：Anhui
- 引用片段：P4551（gold 片段：P4551，初筛：是）
- 片段原文节选：[P4551] Zhejiang is mountainous and has therefore fostered the development of many distinct local cultures. Linguistically speaking, Zhejiang is extremely diverse. Most inhabitants of Zhejiang speak Wu, but the Wu dialects are very diverse, especially in the south, where one valley may speak a dialect completely unintelligible
- 人工核查结论：是
- 核查说明：原文直述 Mandarin and Huizhou dialects are spoken on the border with Anhui

### C003 · B_bm25 · 57268408708984140094c89f（有答案题：是）

- 问题：What were the generals sent to North Korea collectively called?
- 参考答案：the Soviet Advisory Group
- 模型答案：Soviet Advisory Group
- 引用片段：P8358（gold 片段：P8358，初筛：是）
- 片段原文节选：[P8358] Soviet generals with extensive combat experience from the Second World War were sent to North Korea as the Soviet Advisory Group. These generals completed the plans for the attack by May. The original plans called for a skirmish to be initiated in the Ongjin Peninsula on the west coast of Korea. The North Koreans would
- 人工核查结论：是
- 核查说明：原文直述 sent to North Korea as the Soviet Advisory Group

### C004 · B_bm25 · 56e797a637bdd419002c41ca（有答案题：是）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：An indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 片段原文节选：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at th
- 人工核查结论：是
- 核查说明：原文直述 conceived of indoor football while watching an indoor soccer match

### C005 · C_vector · 5726b475dd62a815002e8d7b（有答案题：是）

- 问题：In what year did the allies land on the Crimean peninsula?
- 参考答案：1854
- 模型答案：1854
- 引用片段：P10401 P10427（gold 片段：P10401，初筛：是）
- 片段原文节选：[P10401] Frustrated by the wasted effort, and with demands for action from their citizens, the allied force decided to attack the center of Russian strength in the Black Sea at Sevastopol on the Crimean peninsula. After extended preparations, the forces landed on the peninsula in September 1854 and fought their way to a point s || [P10427] The Crimean campaign opened in September 1854. 360 ships sailed in seven columns, each steamer towing two sailing ships.:422 Anchoring on 13 September in the bay of Eupatoria, the town surrendered and 500 Marines landed to occupy it. This town and bay would provide a fall back position in case of disaster.:201 The ship
- 人工核查结论：是
- 核查说明：两段均写明 1854 年 9 月登陆克里米亚半岛，年份一致

### C006 · C_vector · 5a4e8efb755ab9001a10f4f4（有答案题：否）

- 问题：What did airport construction eliminate in the 1970's?
- 参考答案：
- 模型答案：Outdoor passenger boarding
- 引用片段：P16952（gold 片段：P16952，初筛：是）
- 片段原文节选：[P16952] Airport construction boomed during the 1960s with the increase in jet aircraft traffic. Runways were extended out to 3,000 m (9,800 ft). The fields were constructed out of reinforced concrete using a slip-form machine that produces a continual slab with no disruptions along the length. The early 1960s also saw the intr
- 人工核查结论：部分
- 核查说明：eliminated outdoor passenger boarding 出自 1960 年代初引进 jet bridge，1970 年代才普及；问 1970 年代属无答案改写题，强答

### C007 · C_vector · 56dfb9227aa994140058e07a（有答案题：是）

- 问题：what does an isp do?
- 参考答案：provides services for accessing, using, the Internet
- 模型答案：provides services for accessing, using, the Internet
- 引用片段：P2450（gold 片段：P2450，初筛：是）
- 片段原文节选：[P2450] An Internet service provider (ISP) is an organization that provides services for accessing, using, the Internet. Internet service providers may be organized in various forms, such as commercial, community-owned, non-profit, or otherwise privately owned.
- 人工核查结论：是
- 核查说明：原文逐词给出 ISP 定义

### C008 · B_bm25 · 5a7356c553a187001ae631a0（有答案题：否）

- 问题：What was Comcast Spotlight renamed as?
- 参考答案：
- 模型答案：Comcast Advertising Sales
- 引用片段：P10931（gold 片段：P10931，初筛：是）
- 片段原文节选：[P10931] In 2001, Comcast announced it would acquire the assets of the largest cable television operator at the time, AT&T Broadband, for US$44.5 billion. The proposed name for the merged company was "AT&T Comcast", but the companies ultimately decided to keep only the Comcast name. In 2002, Comcast acquired all assets of AT&T 
- 人工核查结论：否
- 核查说明：原文方向是 Comcast Advertising Sales 后来改名 Comcast Spotlight，与问题（Spotlight 改名为）相反；无答案题强答

### C009 · B_bm25 · 572826292ca10214002d9f1f（有答案题：是）

- 问题：In what year did Canada beat USA 56–7 in a Rugby World Cup qualifying match?
- 参考答案：2006
- 模型答案：2006
- 引用片段：P12758（gold 片段：P12758，初筛：是）
- 片段原文节选：[P12758] The rugby union team The Rock is the Eastern Canadian entry in the Americas Rugby Championship. The Rock play their home games at Swilers Rugby Park, as did the Rugby Canada Super League champions for 2005 and 2006, the Newfoundland Rock. The city hosted a Rugby World Cup qualifying match between Canada and the USA on 
- 人工核查结论：是
- 核查说明：原文直述 12 August 2006 Canada 56–7 击败 USA

### C010 · B_bm25 · 57268a8d708984140094c976（有答案题：是）

- 问题：What never changes in a subordinate clause in Dutch?
- 参考答案：word order
- 模型答案：Word order
- 引用片段：P8147（gold 片段：P8147，初筛：是）
- 片段原文节选：[P8147] In an interrogative main clause the usual word order is: conjugated verb followed by subject; other verbs in final position: "Kun jij je pen niet vinden?" (literally "Can you your pen not find?") "Can't you find your pen?"
In the Dutch equivalent of a wh-question the word order is: interrogative pronoun (or expression)
- 人工核查结论：是
- 核查说明：原文 A subordinate clause does not change its word order

### C011 · C_vector · 571126c6b654c5140001fbdf（有答案题：是）

- 问题：The system has how many colors available on it?
- 参考答案：48
- 模型答案：48 colors and 6 grays
- 引用片段：P7369（gold 片段：P7369，初筛：是）
- 片段原文节选：[P7369] The NES uses a custom-made Picture Processing Unit (PPU) developed by Ricoh. All variations of the PPU feature 2 kB of video RAM, 256 bytes of on-die "object attribute memory" (OAM) to store the positions, colors, and tile indices of up to 64 sprites on the screen, and 28 bytes of on-die palette RAM to allow selection 
- 人工核查结论：是
- 核查说明：原文为 48 colors and 6 grays，模型答案更完整

### C012 · B_bm25 · 56d0a077234ae51400d9c3d5（有答案题：是）

- 问题：According to Genshin, who has the power to destroy karma?
- 参考答案：Amitābha
- 模型答案：Amitābha
- 引用片段：P0787（gold 片段：P0787，初筛：是）
- 片段原文节选：[P0787] In Theravada Buddhism there can be no divine salvation or forgiveness for one's karma, since it is a purely impersonal process that is a part of the makeup of the universe.[citation needed] In Mahayana Buddhism, the texts of certain Mahayana sutras (such as the Lotus Sutra, the Aṅgulimālīya Sūtra and the Mahāyāna Mahāp
- 人工核查结论：是
- 核查说明：原文直述 Genshin 认为 Amitābha 有能力摧毁业力

### C013 · B_bm25 · 5726b836dd62a815002e8e0e（有答案题：是）

- 问题：Who thought Burke's trial of Hastings was a moral foundation of the British Empire?
- 参考答案：Piers Brendon
- 模型答案：Piers Brendon
- 引用片段：P10085（gold 片段：P10085，初筛：是）
- 片段原文节选：[P10085] The historian Piers Brendon asserts that Burke laid the moral foundations for the British Empire, epitomised in the trial of Warren Hastings, that was ultimately to be its undoing: when Burke stated that "The British Empire must be governed on a plan of freedom, for it will be governed by no other", this was "...an ide
- 人工核查结论：是
- 核查说明：原文 Piers Brendon asserts that Burke laid the moral foundations ... epitomised in the trial of Warren Hastings

### C014 · C_vector · 57279242f1498d1400e8fc7d（有答案题：是）

- 问题：Who decided to remove the 1945 entrance stipulation?
- 参考答案：A. J. Ayer
- 模型答案：Harold Macmillan
- 引用片段：P11820（gold 片段：P11820，初筛：是）
- 片段原文节选：[P11820] In the past, people at Eton have occasionally been guilty of antisemitism. For a time, new admissions were called 'Jews' by their fellow Collegers. In 1945, the school introduced a nationality statute conditioning entry on the applicant's father being British by birth. The statute was removed after the intervention of 
- 人工核查结论：是
- 核查说明：原文 statute was removed after the intervention of PM Harold Macmillan，支持模型答案；参考答案为 A. J. Ayer（引起关注者），故答案与 gold 不一致

### C015 · C_vector · 5a515d71ce860b001aa3fd44（有答案题：否）

- 问题：Wat development zone was established in 1991?
- 参考答案：
- 模型答案：Chengdu Hi-tech Industrial Development Zone
- 引用片段：P12018（gold 片段：P12018，初筛：是）
- 片段原文节选：[P12018] Established in 1988, Chengdu Hi-tech Industrial Development Zone (Chinese: 成都高新技术产业开发区; pinyin: Chéngdū Gāoxīn Jìshù Chǎnyè Kāifā Qū) was approved as one of the first national hi-tech development zones in 1991. In 2000, it was open to APEC and has been recognized as a national advanced hi-tech development zone in succe
- 人工核查结论：部分
- 核查说明：片段说该区 Established in 1988、1991 年 approved 为首批国家级高新区；问 established in 1991 属无答案题，强答

### C016 · C_vector · 573055ee8ab72b1400f9c481（有答案题：是）

- 问题：Who claimed that the Windows 8 would allow the US Government to spy on its users?
- 参考答案：Ni Guangnan
- 模型答案：Ni Guangnan
- 引用片段：P16881（gold 片段：P16881，初筛：是）
- 片段原文节选：[P16881] In May 2014, the Government of China banned the internal purchase of Windows 8-based products under government contracts requiring "energy-efficient" devices. The Xinhua News Agency claimed that Windows 8 was being banned in protest of Microsoft's support lifecycle policy and the end of support for Windows XP (which, a
- 人工核查结论：是
- 核查说明：原文 Ni Guangnan ... warned that Windows 8 could allegedly expose users to surveillance by the United States government

### C017 · C_vector · 571a96bf4faf5e1900b8aae4（有答案题：是）

- 问题：Most people with the surname Ashkenazi, hail from which particular community?
- 参考答案：Syrian Jewish community
- 模型答案：Syrian Jewish community
- 引用片段：P7582（gold 片段：P7582，初筛：是）
- 片段原文节选：[P7582] Several famous people have Ashkenazi as a surname, such as Vladimir Ashkenazy. However, most people with this surname hail from within Sephardic communities, particularly from the Syrian Jewish community. The Sephardic carriers of the surname would have some Ashkenazi ancestors since the surname was adopted by families
- 人工核查结论：是
- 核查说明：原文 most people with this surname hail from ... particularly from the Syrian Jewish community

### C018 · C_vector · 572a45ddaf94a219006aa91d（有答案题：是）

- 问题：In what century did the first Osman I organized military unit form?
- 参考答案：13th century
- 模型答案：late 13th century
- 引用片段：P14271（gold 片段：P14271，初筛：是）
- 片段原文节选：[P14271] The first military unit of the Ottoman State was an army that was organized by Osman I from the tribesmen inhabiting the hills of western Anatolia in the late 13th century. The military system became an intricate organization with the advance of the Empire. The Ottoman military was a complex system of recruiting and fi
- 人工核查结论：是
- 核查说明：原文 in the late 13th century，模型答案更精确

### C019 · B_bm25 · 56e87f7f0b45c0140094ccdc（有答案题：是）

- 问题：How many people were married in Bern in 2000?
- 参考答案：49,873
- 模型答案：49,873
- 引用片段：P3550（gold 片段：P3550，初筛：是）
- 片段原文节选：[P3550] As of 2000[update], there were 59,948 people who were single and never married in the municipality. There were 49,873 married individuals, 9,345 widows or widowers and 9,468 individuals who are divorced.
- 人工核查结论：是
- 核查说明：原文 There were 49,873 married individuals

### C020 · C_vector · 57199c7d4faf5e1900b8a7d6（有答案题：是）

- 问题：Athanasius began his leading role at what age?
- 参考答案：27
- 模型答案：27
- 引用片段：P7386（gold 片段：P7386，初筛：是）
- 片段原文节选：[P7386] Conflict with Arius and Arianism as well as successive Roman emperors shaped Athanasius's career. In 325, at the age of 27, Athanasius began his leading role against the Arians as his bishop's assistant during the First Council of Nicaea. Roman emperor Constantine the Great had convened the council in May–August 325 to
- 人工核查结论：是
- 核查说明：原文 In 325, at the age of 27, Athanasius began his leading role

### C021 · C_vector · 5ace349132bba1001ae49e2a（有答案题：否）

- 问题：BMG was later known as what Ariola what?
- 参考答案：
- 模型答案：Ariola Records
- 引用片段：P2099（gold 片段：P2099，初筛：是）
- 片段原文节选：[P2099] By 1987, CBS was the only "big three" American TV network to have a co-owned record company. ABC had sold its record division to MCA Records in 1979, and in 1986, NBC's parent company RCA was sold to General Electric, who then sold off all other RCA units, including the record division (which was bought by Ariola Recor
- 人工核查结论：否
- 核查说明：原文是 Ariola Records 后来改名 BMG，与问题（BMG 后来叫 Ariola）方向相反；无答案题强答

### C022 · B_bm25 · 5727c7ed2ca10214002d9617（有答案题：是）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 片段原文节选：[P11103] Many historical sites exist throughout the city, including 59 properties listed on the National Register of Historic Places. Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century
- 人工核查结论：是
- 核查说明：原文 17 世纪 crypt 的著名墓葬含 Benedict Arnold 的第一任妻子，位于 New Haven Green 旁教堂下

### C023 · C_vector · 5ad2d6c9d7d075001a42a428（有答案题：否）

- 问题：Who does Christian note disparities among?
- 参考答案：
- 模型答案：Those who identify as Christians in the United States
- 引用片段：P2061（gold 片段：P2061，初筛：是）
- 片段原文节选：[P2061] A wide range of beliefs and practices is found across the world among those who call themselves Christian. Denominations and sects disagree on a common definition of "Christianity". For example, Timothy Beal notes the disparity of beliefs among those who identify as Christians in the United States as follows:
- 人工核查结论：是
- 核查说明：原文 Timothy Beal notes the disparity ... among those who identify as Christians in the United States；该题标为无答案（原主语为 Beal），属强答但引文支持答案

### C024 · C_vector · 5727c7ed2ca10214002d9617（有答案题：是）

- 问题：What famous American traitor has a first wife buried in a 17th century crypt in a New Haven church flanking New Haven Green?
- 参考答案：Benedict Arnold
- 模型答案：Benedict Arnold
- 引用片段：P11103（gold 片段：P11103，初筛：是）
- 片段原文节选：[P11103] Many historical sites exist throughout the city, including 59 properties listed on the National Register of Historic Places. Of these, nine are among the 60 U.S. National Historic Landmarks in Connecticut. The New Haven Green, one of the National Historic Landmarks, was formed in 1638, and is home to three 19th-century
- 人工核查结论：是
- 核查说明：同 C022，引文直接支持

### C025 · B_bm25 · 5726a066708984140094cc32（有答案题：是）

- 问题：Pesticides contribute to what sort of pollution?
- 参考答案：water pollution
- 模型答案：Water pollution and soil contamination
- 引用片段：P9722（gold 片段：P9722，初筛：是）
- 片段原文节选：[P9722] Pesticide use raises a number of environmental concerns. Over 98% of sprayed insecticides and 95% of herbicides reach a destination other than their target species, including non-target species, air, water and soil. Pesticide drift occurs when pesticides suspended in the air as particles are carried by wind to other ar
- 人工核查结论：是
- 核查说明：原文 Pesticides are one of the causes of water pollution ... contribute to soil contamination，模型答的两项均在片段内

### C026 · B_bm25 · 5731185a05b4da19006bcd93（有答案题：是）

- 问题：What is the number range of living bird species?
- 参考答案：9,800 to 10,050
- 模型答案：9,800 to 10,050
- 引用片段：P17347（gold 片段：P17347，初筛：是）
- 片段原文节选：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given t
- 人工核查结论：是
- 核查说明：原文 varies anywhere from 9,800 to 10,050

### C027 · C_vector · 5732172e0fdd8d15006c677f（有答案题：是）

- 问题：What was Greece's 2011 trade surplus?
- 参考答案：10,712.342 million US$
- 模型答案：10,712.342 million US$
- 引用片段：P18005（gold 片段：P18005，初筛：是）
- 片段原文节选：[P18005] Counting shipping as quasi-exports and in terms of monetary value, Greece ranked 4th globally in 2011 having "exported" shipping services worth 17,704.132 million $; only Denmark, Germany and South Korea ranked higher during that year. Similarly counting shipping services provided to Greece by other countries as quasi-
- 人工核查结论：是
- 核查说明：原文 having run a trade surplus of 10,712.342 million US$（2011）

### C028 · B_bm25 · 5a36f03795360f001af1b363（有答案题：否）

- 问题：What was March 22 the latest date for?
- 参考答案：
- 模型答案：The earliest date for Easter
- 引用片段：P6015（gold 片段：P6015，初筛：是）
- 片段原文节选：[P6015] In addition to the change in the mean length of the calendar year from 365.25 days (365 days 6 hours) to 365.2425 days (365 days 5 hours 49 minutes 12 seconds), a reduction of 10 minutes 48 seconds per year, the Gregorian calendar reform also dealt with the accumulated difference between these lengths. The canonical Ea
- 人工核查结论：否
- 核查说明：原文 the earliest date for Easter was fixed at 22 March，与问题问 latest 及模型答案方向相反，与 C008/C021 同判否；无答案题强答

### C029 · B_bm25 · 573072ae396df91900096112（有答案题：是）

- 问题：What roles have interpreters occasionally played in history?
- 参考答案：crucial
- 模型答案：Crucial roles
- 引用片段：P16927（gold 片段：P16927，初筛：是）
- 片段原文节选：[P16927] Interpreters have sometimes played crucial roles in history. A prime example is La Malinche, also known as Malintzin, Malinalli and Doña Marina, an early-16th-century Nahua woman from the Mexican Gulf Coast. As a child she had been sold or given to Maya slave-traders from Xicalango, and thus had become bilingual. Subse
- 人工核查结论：是
- 核查说明：原文 Interpreters have sometimes played crucial roles in history

### C030 · C_vector · 56e797a637bdd419002c41ca（有答案题：是）

- 问题：What was Jim Foster viewing when he came up with the idea for arena football?
- 参考答案：an indoor soccer match
- 模型答案：an indoor soccer match
- 引用片段：P3429（gold 片段：P3429，初筛：是）
- 片段原文节选：[P3429] Jim Foster, a promotions manager with the National Football League, conceived of indoor football while watching an indoor soccer match at Madison Square Garden in 1981. While at the game, he wrote his idea on a 9x12 envelope, with sketches of the field and notes on gameplay. He presented the idea to a few friends at th
- 人工核查结论：是
- 核查说明：同 C004，原文直接支持

### C031 · C_vector · 56e7b49000c9c71400d77529（有答案题：是）

- 问题：Which university library is larger than Nanjing University Library?
- 参考答案：Peking University Library
- 模型答案：Peking University Library
- 引用片段：P3412（gold 片段：P3412，初筛：是）
- 片段原文节选：[P3412] Nanjing Library, founded in 1907, houses more than 10 million volumes of printed materials and is the third largest library in China, after the National Library in Beijing and Shanghai Library. Other libraries, such as city-owned Jinling Library and various district libraries, also provide considerable amount of inform
- 人工核查结论：是
- 核查说明：原文 Nanjing University Library is the second largest ... after Peking University Library

### C032 · C_vector · 5731185a05b4da19006bcd93（有答案题：是）

- 问题：What is the number range of living bird species?
- 参考答案：9,800 to 10,050
- 模型答案：9,800 to 10,050
- 引用片段：P17347（gold 片段：P17347，初筛：是）
- 片段原文节选：[P17347] All modern birds lie within the crown group Aves (alternately Neornithes), which has two subdivisions: the Palaeognathae, which includes the flightless ratites (such as the ostriches) and the weak-flying tinamous, and the extremely diverse Neognathae, containing all other birds. These two subdivisions are often given t
- 人工核查结论：是
- 核查说明：同 C026

### C033 · B_bm25 · 5728ec04ff5b5019007da957（有答案题：是）

- 问题：When was the early Heian?
- 参考答案：the late 8th and early 9th centuries
- 模型答案：784–967
- 引用片段：P11350（gold 片段：P13764，初筛：否）
- 片段原文节选：[P11350] When Emperor Kammu moved the capital to Heian-kyō (Kyōto), which remained the imperial capital for the next 1,000 years, he did so not only to strengthen imperial authority but also to improve his seat of government geopolitically. Nara was abandoned after only 70 years in part due to the ascendancy of Dōkyō and the en
- 人工核查结论：是
- 核查说明：原文 The early Heian period (784–967)，直接支持模型答案；初筛因非 gold 段判否，参考答案写 late 8th–early 9th centuries，故 EM=0

### C034 · C_vector · 572826224b864d19001645a6（有答案题：是）

- 问题：What sound formatting do DVDs use?
- 参考答案：Dolby Digital audio in digital form
- 模型答案：Dolby Digital audio in digital form
- 引用片段：P12996（gold 片段：P12996，初筛：是）
- 片段原文节选：[P12996] Sound could be stored in either analog or digital format and in a variety of surround sound formats; NTSC discs could carry two analog audio tracks, plus two uncompressed PCM digital audio tracks, which were (EFM, CIRC, 16-bit and 44.056 kHz sample rate). PAL discs could carry one pair of audio tracks, either analog or
- 人工核查结论：是
- 核查说明：原文 Dolby Digital ... now common on DVD titles，支持答案主体；digital 音轨描述出自同段

### C035 · C_vector · 56d4f9902ccc5a1400d833c3（有答案题：是）

- 问题：What time of the day did the quake happen?
- 参考答案：02:28:01 PM China Standard Time
- 模型答案：14:28:01.42 China Standard Time
- 引用片段：P0359（gold 片段：P0356，初筛：否）
- 片段原文节选：[P0359] The earthquake had a magnitude of 8.0 Ms and 7.9 Mw. The epicenter was in Wenchuan County, Ngawa Tibetan and Qiang Autonomous Prefecture, 80 km west/northwest of the provincial capital of Chengdu, with its main tremor occurring at 14:28:01.42 China Standard Time (06:28:01.42 UTC), on May 12, 2008 lasting for around 2 m
- 人工核查结论：是
- 核查说明：原文 14:28:01.42 China Standard Time；与 gold 段的 02:28:01 PM 为同一时刻，初筛仅因非 gold 段判否

### C036 · C_vector · 5731450de6313a140071cda3（有答案题：是）

- 问题：What is the EC-130H used for by the US Air Force?
- 参考答案：Electronic Warfare/Jamming
- 模型答案：Electronic Warfare/Jamming
- 引用片段：P17262（gold 片段：P17262，初筛：是）
- 片段原文节选：[P17262] The purpose of electronic warfare is to deny the opponent an advantage in the EMS and ensure friendly, unimpeded access to the EM spectrum portion of the information environment. Electronic warfare aircraft are used to keep airspaces friendly, and send critical information to anyone who needs it. They are often called 
- 人工核查结论：是
- 核查说明：原文 roles ... include Electronic Warfare/Jamming (EC-130H)

### C037 · B_bm25 · 570d1f63b3d812140066d44b（有答案题：是）

- 问题：What building attracted merchants from other countries to Valencia?
- 参考答案：Silk Exchange
- 模型答案：Silk Exchange (Llotja de la Seda)
- 引用片段：P6672（gold 片段：P6672，初筛：是）
- 片段原文节选：[P6672] The 15th century was a time of Islamic economic expansion, known as the Valencian Golden Age, in which culture and the arts flourished. Concurrent population growth made Valencia the most populous city in the Crown of Aragon. Local industry, led by textile production, reached a great development, and a financial instit
- 人工核查结论：是
- 核查说明：原文 the Silk Exchange (Llotja de la Seda) building ... attracted merchants from all over Europe

### C038 · C_vector · 56f97eb89e9bad19000a09c3（有答案题：是）

- 问题：What type of animal has a sense that adapted into sonar?
- 参考答案：bats
- 模型答案：Bats
- 引用片段：P4434（gold 片段：P4434，初筛：是）
- 片段原文节选：[P4434] One of the primary functions of a brain is to extract biologically relevant information from sensory inputs. The human brain is provided with information about light, sound, the chemical composition of the atmosphere, temperature, head orientation, limb position, the chemical composition of the bloodstream, and more. I
- 人工核查结论：是
- 核查说明：原文 the adaptation by bats of the auditory sense into a form of sonar

### C039 · C_vector · 5a63abd47f3c80001a150b01（有答案题：否）

- 问题：What modern ethnic group was formed by 6 migrating tribes?
- 参考答案：
- 模型答案：Germans
- 引用片段：P8918（gold 片段：P8918，初筛：是）
- 片段原文节选：[P8918] The migration-period peoples who later coalesced into a "German" ethnicity were the Germanic tribes of the Saxons, Franci, Thuringii, Alamanni and Bavarii. These five tribes, sometimes with inclusion of the Frisians, are considered as the major groups to take part in the formation of the Germans. The varieties of the G
- 人工核查结论：是
- 核查说明：原文列五支（Saxons、Franci、Thuringii、Alamanni、Bavarii），有时加入 Frisians 共六支，后形成 German 民族；虽标无答案但与本片段相符，属可辩护的强答

### C040 · C_vector · 5ad0cf5b645df0001a2d0466（有答案题：否）

- 问题：What is the capital of Eritrea?
- 参考答案：
- 模型答案：Asmara
- 引用片段：P6968（gold 片段：P6975，初筛：否）
- 片段原文节选：[P6968] Eritrea (/ˌɛrᵻˈtreɪ.ə/ or /ˌɛrᵻˈtriːə/;, officially the State of Eritrea, is a country in East Africa. With its capital at Asmara, it is bordered by Sudan in the west, Ethiopia in the south, and Djibouti in the southeast. The northeastern and eastern parts of Eritrea have an extensive coastline along the Red Sea. The n
- 人工核查结论：是
- 核查说明：原文 With its capital at Asmara；该题在 SQuAD 2.0 标无答案（原上下文无此段），但检索命中 P6968 后事实可答
