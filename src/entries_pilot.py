# -*- coding: utf-8 -*-
"""Pilot entries for the Dansk A2-B2 deck.

Example sentences mark the target expression with {curly braces}; the build
script derives the plain sentence, the cloze sentence and the answer form.
"key" is the permanent identity of a note (lemma + sense). Never change a key
once a deck has been imported, or Anki will treat it as a new note.
"""

E = []
def add(**kw):
    E.append(kw)

# ---------------------------------------------------------------- A2
add(key="bolig", lemma="bolig", cefr="A2", pos="noun", gender="en",
    zh="住房；住所", en="housing, home, place to live",
    infl="en bolig, boligen, boliger, boligerne",
    ipa="ˈboːli", note="Final -g is silent.",
    colloc="finde en bolig; leje en bolig; boligmangel",
    ex="Det er svært at finde en billig {bolig} i København.",
    ex_zh="在哥本哈根很难找到便宜的住房。",
    ex_en="It's hard to find cheap housing in Copenhagen.",
    reg="neutral", topics="housing")

add(key="læge", lemma="læge", cefr="A2", pos="noun", gender="en",
    zh="医生", en="doctor, GP",
    infl="en læge, lægen, læger, lægerne",
    ipa="ˈlɛːjə", note="g after a long vowel becomes [j]; final -e is schwa.",
    colloc="gå til lægen; ringe til lægen; egen læge",
    ex="Jeg ringer til {lægen} klokken otte i morgen.",
    ex_zh="我明天八点给医生打电话。",
    ex_en="I'll call the doctor at eight tomorrow.",
    reg="neutral", topics="health")

add(key="cykel", lemma="cykel", cefr="A2", pos="noun", gender="en",
    zh="自行车", en="bicycle",
    infl="en cykel, cyklen, cykler, cyklerne",
    ipa="ˈsykl̩", note="-el is reduced to a syllabic [l]; k sounds like an unaspirated g. The e drops in cyklen/cykler.",
    colloc="låse sin cykel; cykle på arbejde; cykelsti",
    ex="Husk at låse din {cykel}, når du parkerer ved stationen.",
    ex_zh="在车站停车时记得锁好你的自行车。",
    ex_en="Remember to lock your bike when you park at the station.",
    reg="neutral", topics="transport")

add(key="hente", lemma="hente", cefr="A2", pos="verb",
    zh="取；接（人或物）", en="to fetch, to pick up",
    infl="hente, henter, hentede, hentet",
    ipa="ˈhɛntə", note="",
    colloc="hente børn; hente en pakke; hente nogen på stationen",
    ex="Jeg skal {hente} en pakke i pakkeshoppen efter arbejde.",
    ex_zh="我下班后要去取件点取一个包裹。",
    ex_en="I need to pick up a parcel at the parcel shop after work.",
    reg="neutral", topics="daily-life")

add(key="nå", lemma="nå", cefr="A2", pos="verb",
    zh="赶上；来得及", en="to reach, to make it (in time)",
    infl="nå, når, nåede, nået",
    ipa="ˈnɔːˀ", note="Stød on the vowel. Present tense 'når' sounds the same as the conjunction 'når' (when).",
    colloc="nå toget; nå at gøre noget; nå frem",
    ex="Jeg {nåede} ikke toget, så jeg kom for sent.",
    ex_zh="我没赶上火车，所以迟到了。",
    ex_en="I didn't make the train, so I was late.",
    reg="neutral", topics="transport")

add(key="travlt", lemma="have travlt", cefr="A2", pos="phrase",
    zh="很忙", en="to be busy",
    infl="har travlt, havde travlt, haft travlt (adj. travl, travlt, travle)",
    ipa="ˈhæː ˈtʁɑwˀlt", note="v becomes [w]; stød on the diphthong. Danish says 'have travlt', not 'være travl'.",
    colloc="have travlt; have travlt med noget; en travl dag",
    ex="Jeg {har} meget {travlt} på arbejdet i denne uge.",
    ex_zh="我这周工作很忙。",
    ex_en="I'm very busy at work this week.",
    reg="neutral", topics="work")

add(key="hyggelig", lemma="hyggelig", cefr="A2", pos="adjective",
    zh="舒适的；愉快的", en="cosy, pleasant, nice",
    infl="hyggelig, hyggeligt, hyggelige",
    ipa="ˈhykəli", note="gg sounds like an unaspirated k; final -g is silent.",
    colloc="en hyggelig aften; have det hyggeligt; hyggelig stemning",
    ex="Tak for en {hyggelig} aften!",
    ex_zh="谢谢你，今晚过得很愉快！",
    ex_en="Thanks for a lovely evening!",
    reg="neutral", topics="social,culture")

add(key="tilbud", lemma="tilbud", cefr="A2", pos="noun", gender="et",
    zh="优惠；提议", en="special offer; offer",
    infl="et tilbud, tilbuddet, tilbud, tilbuddene",
    ipa="ˈtelˌbuð", note="i in 'til' is pronounced [e]; final d is soft d [ð].",
    colloc="på tilbud; et godt tilbud; få et tilbud",
    ex="Kaffen er på {tilbud} i Rema i denne uge.",
    ex_zh="这周 Rema 的咖啡在打折。",
    ex_en="Coffee is on offer at Rema this week.",
    reg="neutral", topics="shopping")

add(key="vist", lemma="vist", cefr="A2", pos="adverb",
    zh="好像；大概（说话人不太确定）", en="apparently, I think (softener)",
    infl="(invariable)",
    ipa="ˈvesd", note="i is pronounced [e]; usually unstressed in running speech.",
    colloc="det er vist ...; vist nok",
    ex="Bussen er {vist} forsinket igen.",
    ex_zh="公交车好像又晚点了。",
    ex_en="The bus seems to be late again.",
    reg="spoken", topics="particle,discourse")

add(key="glemme", lemma="glemme", cefr="A2", pos="verb",
    zh="忘记", en="to forget",
    infl="glemme, glemmer, glemte, glemt",
    ipa="ˈɡlɛmə", note="",
    colloc="glemme at gøre noget; glemme noget derhjemme",
    ex="Jeg {glemte} min nøgle derhjemme.",
    ex_zh="我把钥匙忘在家里了。",
    ex_en="I forgot my key at home.",
    reg="neutral", topics="daily-life")

add(key="vejr", lemma="vejr", cefr="A2", pos="noun", gender="et",
    zh="天气", en="weather",
    infl="et vejr, vejret (no plural in this sense)",
    ipa="ˈvɛˀɐ̯", note="j is silent and r is vocalised: sounds like 've-er' with stød.",
    colloc="dårligt vejr; hvordan er vejret?; vejrudsigten",
    ex="Hvordan bliver {vejret} i weekenden?",
    ex_zh="周末天气会怎么样？",
    ex_en="What will the weather be like at the weekend?",
    reg="neutral", topics="daily-life")

add(key="regning", lemma="regning", cefr="A2", pos="noun", gender="en",
    zh="账单", en="bill, check",
    infl="en regning, regningen, regninger, regningerne",
    ipa="ˈʁɑjneŋ", note="eg is pronounced [ɑj]; -ing is [eŋ].",
    colloc="betale regningen; dele regningen; kan vi få regningen?",
    ex="Kan vi få {regningen}, tak?",
    ex_zh="请给我们账单好吗？",
    ex_en="Could we have the bill, please?",
    reg="neutral", topics="shopping,social")

add(key="kø", lemma="kø", cefr="A2", pos="noun", gender="en",
    zh="队列；排队", en="queue",
    infl="en kø, køen, køer, køerne",
    ipa="ˈkøˀ", note="Stød on the vowel.",
    colloc="stå i kø; lang kø; trafikkø",
    ex="Der var lang {kø} i Netto i dag.",
    ex_zh="今天 Netto 排了很长的队。",
    ex_en="There was a long queue in Netto today.",
    reg="neutral", topics="shopping")

add(key="skynde", lemma="skynde sig", cefr="A2", pos="verb",
    zh="赶快；抓紧", en="to hurry",
    infl="skynde sig, skynder sig, skyndte sig, skyndt sig",
    ipa="ˈskønə sɑj", note="nd is pronounced [n]; y here sounds like [ø].",
    colloc="skynde sig; skynd dig!",
    ex="Vi må {skynde} {os}, ellers kommer vi for sent.",
    ex_zh="我们得快点，不然要迟到了。",
    ex_en="We have to hurry, otherwise we'll be late.",
    reg="neutral", topics="daily-life")

add(key="nok", lemma="nok", cefr="A2", pos="adverb",
    zh="大概；可能", en="probably",
    infl="(invariable)",
    ipa="ˈnʌk", note="Unstressed in running speech when it means 'probably'.",
    colloc="det er nok rigtigt; det tror jeg nok",
    ex="Det regner {nok} i morgen.",
    ex_zh="明天大概会下雨。",
    ex_en="It'll probably rain tomorrow.",
    reg="neutral", topics="particle,discourse")

# ---------------------------------------------------------------- B1
add(key="bekymre", lemma="bekymre sig", cefr="B1", pos="verb",
    zh="担心", en="to worry",
    infl="bekymre sig, bekymrer sig, bekymrede sig, bekymret sig",
    ipa="beˈkømˀʁɐ sɑj", note="Stress on the second syllable; final -re becomes [ɐ].",
    colloc="bekymre sig om noget; være bekymret for",
    ex="Du skal ikke {bekymre} {dig} om det.",
    ex_zh="你不用为这件事担心。",
    ex_en="You don't need to worry about it.",
    reg="neutral", topics="emotions")

add(key="udvikling", lemma="udvikling", cefr="B1", pos="noun", gender="en",
    zh="发展；开发", en="development",
    infl="en udvikling, udviklingen, udviklinger, udviklingerne",
    ipa="ˈuðˌvekleŋ", note="ud- is [uð]; i in -vikl- is [e].",
    colloc="en positiv udvikling; udvikling af noget; personlig udvikling",
    ex="Der er sket en positiv {udvikling} på arbejdsmarkedet.",
    ex_zh="劳动力市场出现了积极的发展。",
    ex_en="There has been a positive development in the labour market.",
    reg="neutral", topics="society,news")

add(key="ansøgning", lemma="ansøgning", cefr="B1", pos="noun", gender="en",
    zh="申请；申请书", en="application",
    infl="en ansøgning, ansøgningen, ansøgninger, ansøgningerne",
    ipa="ˈanˌsøˀneŋ", note="g is silent; stød on ø.",
    colloc="sende en ansøgning; ansøgning om noget; skrive en ansøgning",
    ex="Jeg har sendt en {ansøgning} om et studiejob.",
    ex_zh="我已经投了一份学生工的申请。",
    ex_en="I've sent an application for a student job.",
    reg="neutral", topics="work")

add(key="tilmelde", lemma="tilmelde sig", cefr="B1", pos="verb",
    zh="报名；登记", en="to sign up, to register",
    infl="tilmelde sig, tilmelder sig, tilmeldte sig, tilmeldt sig",
    ipa="ˈtelˌmɛlˀə sɑj", note="ld is pronounced [l]; 'til' has [e].",
    colloc="tilmelde sig et kursus; tilmelde sig nyhedsbrevet",
    ex="Du kan {tilmelde} {dig} kurset på hjemmesiden.",
    ex_zh="你可以在网站上报名这门课程。",
    ex_en="You can sign up for the course on the website.",
    reg="neutral", topics="education,public-services")

add(key="aftale", lemma="aftale", cefr="B1", pos="noun", gender="en",
    zh="约定；预约；协议", en="appointment; agreement",
    infl="en aftale, aftalen, aftaler, aftalerne",
    ipa="ˈɑwˌtæːlə", note="af- is pronounced [ɑw].",
    colloc="lave en aftale; have en aftale med; aflyse en aftale",
    ex="Jeg har en {aftale} hos tandlægen på tirsdag.",
    ex_zh="我周二约了牙医。",
    ex_en="I have an appointment at the dentist on Tuesday.",
    reg="neutral", topics="health,daily-life")

add(key="erfaring", lemma="erfaring", cefr="B1", pos="noun", gender="en",
    zh="经验", en="experience",
    infl="en erfaring, erfaringen, erfaringer, erfaringerne",
    ipa="ɐˈfɑːʁeŋ", note="er- is reduced to [ɐ]; stress on the second syllable.",
    colloc="have erfaring med; erfaring inden for; praktisk erfaring",
    ex="Har du {erfaring} med kundeservice?",
    ex_zh="你有客服方面的经验吗？",
    ex_en="Do you have experience with customer service?",
    reg="neutral", topics="work")

add(key="påvirke", lemma="påvirke", cefr="B1", pos="verb",
    zh="影响", en="to affect, to influence",
    infl="påvirke, påvirker, påvirkede, påvirket",
    ipa="ˈpɔˌviɐ̯kə", note="r after i is vocalised; stress on på-.",
    colloc="påvirke noget negativt; blive påvirket af",
    ex="Mørket om vinteren {påvirker} mit humør.",
    ex_zh="冬天的黑暗影响我的情绪。",
    ex_en="The winter darkness affects my mood.",
    reg="neutral", topics="emotions,society")

add(key="sammenligne", lemma="sammenligne", cefr="B1", pos="verb",
    zh="比较", en="to compare",
    infl="sammenligne, sammenligner, sammenlignede, sammenlignet",
    ipa="ˈsɑmənˌliˀnə", note="g is silent; the middle e is often dropped: [ˈsɑmn̩ˌliˀnə].",
    colloc="sammenligne med; sammenlignet med",
    ex="Hvis man {sammenligner} med Aarhus, er huslejen høj i København.",
    ex_zh="和奥胡斯相比，哥本哈根的房租很高。",
    ex_en="Compared with Aarhus, rent is high in Copenhagen.",
    reg="neutral", topics="housing,argumentation")

add(key="iøvrigt", lemma="i øvrigt", cefr="B1", pos="phrase",
    zh="顺便说；此外", en="by the way; moreover",
    infl="(fixed expression)",
    ipa="i ˈøwˀʁit", note="v is pronounced [w]; stød on the diphthong.",
    colloc="i øvrigt; og i øvrigt",
    ex="{I} {øvrigt} kommer jeg lidt senere i dag.",
    ex_zh="对了，我今天会晚一点到。",
    ex_en="By the way, I'll be a bit later today.",
    reg="neutral", topics="discourse")

add(key="alligevel", lemma="alligevel", cefr="B1", pos="adverb",
    zh="还是；无论如何；毕竟", en="anyway, still, after all",
    infl="(invariable)",
    ipa="ˈaliəˌvɛl", note="g is silent; often [ˈaljəˌvɛl] in fast speech.",
    colloc="alligevel ikke; men alligevel",
    ex="Det regnede, men vi cyklede {alligevel}.",
    ex_zh="下雨了，但我们还是骑车去了。",
    ex_en="It was raining, but we cycled anyway.",
    reg="neutral", topics="discourse")

add(key="opdage", lemma="opdage", cefr="B1", pos="verb",
    zh="发现；察觉", en="to discover, to notice",
    infl="opdage, opdager, opdagede, opdaget",
    ipa="ˈʌbˌdæːˀə", note="p before d sounds like [b]; g is silent.",
    colloc="opdage en fejl; opdage at",
    ex="Jeg {opdagede} en fejl på min lønseddel.",
    ex_zh="我发现我的工资单上有个错误。",
    ex_en="I noticed a mistake on my payslip.",
    reg="neutral", topics="work")

add(key="løn", lemma="løn", cefr="B1", pos="noun", gender="en",
    zh="工资", en="pay, salary, wages",
    infl="en løn, lønnen, lønninger, lønningerne",
    ipa="ˈlœnˀ", note="ø is open [œ] before n; stød on the n.",
    colloc="få løn; høj løn; lønforhandling",
    ex="Vi får {løn} den sidste hverdag i måneden.",
    ex_zh="我们在每月最后一个工作日发工资。",
    ex_en="We get paid on the last working day of the month.",
    reg="neutral", topics="work,economy")

add(key="skat", lemma="skat", cefr="B1", pos="noun", gender="en",
    zh="税", en="tax",
    infl="en skat, skatten, skatter, skatterne",
    ipa="ˈskat", note="sk: k is unaspirated after s. Also used for the tax agency (Skat) and as a term of endearment ('skat' = darling).",
    colloc="betale skat; trække fra i skat; Skat (the agency)",
    ex="Man betaler meget i {skat} i Danmark.",
    ex_zh="在丹麦要交很多税。",
    ex_en="You pay a lot of tax in Denmark.",
    reg="neutral", topics="public-services,economy")

add(key="opsige", lemma="opsige", cefr="B1", pos="verb",
    zh="终止（合同）；辞退", en="to give notice, to terminate",
    infl="opsige, opsiger, opsagde, opsagt",
    ipa="ˈʌbˌsiːə", note="g is silent. Irregular past: opsagde [ˈʌbˌsæːðə].",
    colloc="opsige lejligheden; opsige sin stilling; blive opsagt",
    ex="Jeg skal {opsige} min lejlighed med tre måneders varsel.",
    ex_zh="我退租需要提前三个月通知。",
    ex_en="I have to give three months' notice on my flat.",
    reg="neutral", topics="housing,work")

add(key="depositum", lemma="depositum", cefr="B1", pos="noun", gender="et",
    zh="押金", en="deposit",
    infl="et depositum, depositummet, depositummer / deposita",
    ipa="depoˈsiːtum", note="Stress on -si-.",
    colloc="betale depositum; få sit depositum tilbage",
    ex="Udlejeren vil have tre måneders {depositum}.",
    ex_zh="房东要求三个月的押金。",
    ex_en="The landlord wants three months' deposit.",
    reg="neutral", topics="housing")

add(key="henvisning", lemma="henvisning", cefr="B1", pos="noun", gender="en",
    zh="转诊单；参考", en="referral",
    infl="en henvisning, henvisningen, henvisninger, henvisningerne",
    ipa="ˈhɛnˌviˀsneŋ", note="Stød on the i.",
    colloc="få en henvisning til; henvisning fra lægen",
    ex="Lægen gav mig en {henvisning} til en speciallæge.",
    ex_zh="医生给我开了去专科医生那里的转诊单。",
    ex_en="The doctor gave me a referral to a specialist.",
    reg="neutral", topics="health,public-services")

add(key="forsinket", lemma="forsinket", cefr="B1", pos="adjective",
    zh="延误的；晚点的", en="delayed, late",
    infl="forsinket, forsinket, forsinkede",
    ipa="fɐˈseŋˀkəð", note="for- is reduced to [fɐ]; final -et is [əð].",
    colloc="være forsinket; toget er forsinket",
    ex="Toget er {forsinket} på grund af signalfejl.",
    ex_zh="火车因为信号故障晚点了。",
    ex_en="The train is delayed because of a signal fault.",
    reg="neutral", topics="transport")

add(key="umiddelbart", lemma="umiddelbart", cefr="B1", pos="adverb",
    zh="乍看之下；直接地", en="at first glance; immediately",
    infl="(adj. umiddelbar, umiddelbart, umiddelbare)",
    ipa="ˈumiðl̩ˌbɑːˀt", note="dd is soft d; the e before l is usually dropped.",
    colloc="umiddelbart efter; umiddelbart lyder det ...",
    ex="{Umiddelbart} lyder det som en god idé.",
    ex_zh="乍一听，这像是个好主意。",
    ex_en="At first glance it sounds like a good idea.",
    reg="neutral", topics="discourse,argumentation")

add(key="egentlig", lemma="egentlig", cefr="B1", pos="adverb",
    zh="其实；究竟", en="actually, really",
    infl="(adj. egentlig, egentligt, egentlige)",
    ipa="ˈeˀjəntli", note="g becomes [j]; stød on e; final -g is silent. Fast speech: [ˈeˀnli].",
    colloc="hvad laver du egentlig?; egentlig ikke",
    ex="Hvad laver du {egentlig} på arbejdet?",
    ex_zh="你在工作中到底做什么？",
    ex_en="What do you actually do at work?",
    reg="neutral", topics="particle,discourse")

add(key="nemlig", lemma="nemlig", cefr="B1", pos="adverb",
    zh="因为（解释原因）；正是如此", en="you see, because; exactly",
    infl="(invariable)",
    ipa="ˈnɛmli", note="Final -g is silent. 'Nemlig!' alone means 'Exactly!'.",
    colloc="jeg skal nemlig ...; nemlig!",
    ex="Jeg kan ikke komme, jeg skal {nemlig} arbejde.",
    ex_zh="我来不了，因为我要上班。",
    ex_en="I can't come, I have to work, you see.",
    reg="spoken", topics="particle,discourse")

# ---------------------------------------------------------------- B2
add(key="bæredygtig", lemma="bæredygtig", cefr="B2", pos="adjective",
    zh="可持续的", en="sustainable",
    infl="bæredygtig, bæredygtigt, bæredygtige",
    ipa="ˈbɛːɐˌdøkti", note="y in -dygt- is [ø]; final -g is silent.",
    colloc="bæredygtig udvikling; bæredygtig energi",
    ex="Virksomheden vil gøre sin produktion mere {bæredygtig}.",
    ex_zh="这家公司希望让自己的生产更可持续。",
    ex_en="The company wants to make its production more sustainable.",
    reg="neutral", topics="society,environment,news")

add(key="indebære", lemma="indebære", cefr="B2", pos="verb",
    zh="意味着；涉及", en="to involve, to entail",
    infl="indebære, indebærer, indebar, indebåret",
    ipa="ˈenəˌbɛːˀɐ", note="ind- is [en]; d is silent.",
    colloc="indebære at; indebære en risiko",
    ex="Jobbet {indebærer} en del rejseaktivitet.",
    ex_zh="这份工作涉及不少出差。",
    ex_en="The job involves a fair amount of travel.",
    reg="formal", topics="work")

add(key="forudsætning", lemma="forudsætning", cefr="B2", pos="noun", gender="en",
    zh="前提；先决条件", en="prerequisite, condition",
    infl="en forudsætning, forudsætningen, forudsætninger, forudsætningerne",
    ipa="ˈfɒːuðˌsɛtneŋ", note="for- has a long open vowel [ɒː] here; ud- is [uð].",
    colloc="en forudsætning for; på den forudsætning at",
    ex="Dansk er en {forudsætning} for mange job i det offentlige.",
    ex_zh="丹麦语是许多公共部门工作的前提条件。",
    ex_en="Danish is a prerequisite for many public-sector jobs.",
    reg="formal", topics="work,society")

add(key="væsentlig", lemma="væsentlig", cefr="B2", pos="adjective",
    zh="重要的；显著的", en="significant, essential",
    infl="væsentlig, væsentligt, væsentlige",
    ipa="ˈvɛˀsn̩tli", note="The e is dropped: [sn̩]; final -g is silent.",
    colloc="en væsentlig forskel; væsentligt bedre",
    ex="Der er en {væsentlig} forskel på de to tilbud.",
    ex_zh="这两个报价之间有显著差别。",
    ex_en="There's a significant difference between the two offers.",
    reg="formal", topics="argumentation")

add(key="iforholdtil", lemma="i forhold til", cefr="B2", pos="phrase",
    zh="关于；相比于", en="in relation to, regarding; compared with",
    infl="(fixed expression)",
    ipa="i fɐˈhʌlˀ te", note="ld is [l]; 'til' is unstressed [te].",
    colloc="i forhold til løn; i forhold til sidste år",
    ex="Hvad er dine forventninger {i} {forhold} {til} løn?",
    ex_zh="你对薪资有什么期望？",
    ex_en="What are your expectations regarding salary?",
    reg="neutral", topics="work,argumentation")

add(key="debat", lemma="debat", cefr="B2", pos="noun", gender="en",
    zh="辩论；讨论", en="debate",
    infl="en debat, debatten, debatter, debatterne",
    ipa="deˈbat", note="Stress on the last syllable.",
    colloc="den offentlige debat; skabe debat; deltage i debatten",
    ex="Der er en stor {debat} om boligpriserne i København.",
    ex_zh="关于哥本哈根的房价有很大的争论。",
    ex_en="There's a big debate about housing prices in Copenhagen.",
    reg="neutral", topics="society,news")

add(key="holdning", lemma="holdning", cefr="B2", pos="noun", gender="en",
    zh="看法；态度；立场", en="attitude, opinion, stance",
    infl="en holdning, holdningen, holdninger, holdningerne",
    ipa="ˈhʌlneŋ", note="ld is [l]; d is silent.",
    colloc="have en holdning til; ændre holdning",
    ex="Hvad er din {holdning} til det forslag?",
    ex_zh="你对那个提议怎么看？",
    ex_en="What's your view on that proposal?",
    reg="neutral", topics="argumentation,society")

add(key="påstå", lemma="påstå", cefr="B2", pos="verb",
    zh="声称；断言", en="to claim",
    infl="påstå, påstår, påstod, påstået",
    ipa="ˈpɔˌstɔˀ", note="st: t is unaspirated after s; stød on the final vowel.",
    colloc="påstå at; hævde og påstå",
    ex="Regeringen {påstår}, at reformen vil skabe flere job.",
    ex_zh="政府声称这项改革将创造更多就业机会。",
    ex_en="The government claims the reform will create more jobs.",
    reg="neutral", topics="news,argumentation")

add(key="tværtimod", lemma="tværtimod", cefr="B2", pos="adverb",
    zh="恰恰相反", en="on the contrary",
    infl="(invariable)",
    ipa="tvɛɐ̯tiˈmoˀð", note="Stress on the last syllable -mod; final d is soft.",
    colloc="tværtimod!; snarere tværtimod",
    ex="Det var slet ikke kedeligt, {tværtimod}!",
    ex_zh="一点也不无聊，恰恰相反！",
    ex_en="It wasn't boring at all, quite the opposite!",
    reg="neutral", topics="discourse,argumentation")

add(key="udfordring", lemma="udfordring", cefr="B2", pos="noun", gender="en",
    zh="挑战", en="challenge",
    infl="en udfordring, udfordringen, udfordringer, udfordringerne",
    ipa="ˈuðˌfɒːˀdʁeŋ", note="ud- is [uð]; the d in -dring is a hard [d].",
    colloc="en stor udfordring; stå over for en udfordring",
    ex="Den største {udfordring} for mig er at forstå folk, der taler hurtigt.",
    ex_zh="对我来说最大的挑战是听懂说话快的人。",
    ex_en="My biggest challenge is understanding people who talk fast.",
    reg="neutral", topics="education,society")

add(key="bidrage", lemma="bidrage", cefr="B2", pos="verb",
    zh="贡献；促成", en="to contribute",
    infl="bidrage, bidrager, bidrog, bidraget",
    ipa="ˈbiˌdʁɑːˀwə", note="g after a is pronounced [w].",
    colloc="bidrage til; bidrage med",
    ex="Alle kan {bidrage} til at mindske madspild.",
    ex_zh="每个人都可以为减少食物浪费做出贡献。",
    ex_en="Everyone can contribute to reducing food waste.",
    reg="neutral", topics="society,environment")

add(key="ansvarlig", lemma="ansvarlig", cefr="B2", pos="adjective",
    zh="负责的；有责任的", en="responsible",
    infl="ansvarlig, ansvarligt, ansvarlige",
    ipa="anˈsvɑːˀli", note="Stress on -svar-; final -g is silent.",
    colloc="være ansvarlig for; den ansvarlige",
    ex="Hvem er {ansvarlig} for projektet?",
    ex_zh="谁负责这个项目？",
    ex_en="Who is responsible for the project?",
    reg="neutral", topics="work")

add(key="håndtere", lemma="håndtere", cefr="B2", pos="verb",
    zh="处理；应对", en="to handle, to manage",
    infl="håndtere, håndterer, håndterede, håndteret",
    ipa="hʌnˈteːˀɐ", note="hånd- is [hʌn]; d is silent; stress on -te-.",
    colloc="håndtere en situation; håndtere stress",
    ex="Hun er god til at {håndtere} stressede situationer.",
    ex_zh="她很擅长应对压力大的情况。",
    ex_en="She's good at handling stressful situations.",
    reg="neutral", topics="work")

add(key="overveje", lemma="overveje", cefr="B2", pos="verb",
    zh="考虑", en="to consider",
    infl="overveje, overvejer, overvejede, overvejet",
    ipa="ˈɒwɐˌvɑjˀə", note="over- is [ɒwɐ]; -vej- is [vɑj] with stød.",
    colloc="overveje at; overveje sine muligheder",
    ex="Jeg {overvejer} at søge et job i Aarhus.",
    ex_zh="我在考虑申请奥胡斯的工作。",
    ex_en="I'm thinking about applying for a job in Aarhus.",
    reg="neutral", topics="work")

add(key="hensyn", lemma="hensyn", cefr="B2", pos="noun", gender="et",
    zh="顾及；考虑", en="consideration, regard",
    infl="et hensyn, hensynet, hensyn, hensynene",
    ipa="ˈhɛnˌsyˀn", note="Stød on y.",
    colloc="tage hensyn til; af hensyn til",
    ex="Man skal tage {hensyn} til naboerne efter klokken 22.",
    ex_zh="晚上十点以后要顾及邻居。",
    ex_en="You have to show consideration for the neighbours after 10 pm.",
    reg="neutral", topics="housing,social")
