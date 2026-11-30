# SEP – kvízové otázky z přednáškových slidů

Číslo slidu je **číslo stránky v PDF** (číslo vytištěné v rohu slidu se často liší).
Vynecháno: 07_Construction_Fullstack_Developer.pdf (ve zkoušce nebude) a 01_Uvod_A4M33SEP.pdf (jen organizace předmětu).

## Pravidla pro podobu otázek

1. **Formát.** Zadání `**N.M** text`, pod ním dvě možnosti `- A)` a `- B)`, správná je označená ` ✅` na konci řádku, pak řádek `*Slide N*`. Zatím jen dvě možnosti (skript zvládá i víc, ale nepřidávat). Číslo je identifikátor otázky, váží se na něj statistiky skriptu. Dokud otázka zkouší tutéž znalost, číslo jí zůstává (i po přeformulování, výměně špatné možnosti nebo prohození zadání se správnou odpovědí). Začne-li zkoušet jinou, dostane nové (další volné na konci přednášky). Číslo se nepoužije pro jinou znalost; vrátí-li se otázka na tutéž, dostane ho zpět.
2. **Zadání je srozumitelné samo o sobě a určuje odpověď jednoznačně.** Žádné „podle shrnutí“, „na slidu“, „v příkladu“, „v ukázce“, „podle přednášky“. Týká-li se otázka příkladu, grafu nebo případové studie, zadání ji pojmenuje (např. „v případové studii IB České spořitelny“) a uvede údaje potřebné k odpovědi (čísla, kód, zadání). Závisí-li správná odpověď na okolnosti (o jaký systém jde, o jaký druh chyby), zadání ji uvede; u jedné hodnoty za různorodé případy řekne, že jde o průměr (nestačí „Kolik stála jedna chyba?“, když jsou chyby různých druhů). Zadání je gramaticky správně (ne „Kolik a jaká prostředí…“, protože „kolik“ a „jaká“ chtějí jiný pád).
3. **Ptát se na pojem nebo fakt, ne na to, co řekla přednáška.** Zdroj uvést jen u tvrzení konkrétního autora nebo standardu (Fowler, IEEE, ISO/IEC 14764, metodika Profinitu) a pojmenovat ho.
4. **Obě možnosti zhruba stejně dlouhé a stejně konkrétní.** Rozdíl délky do cca 25 %. V celém souboru nesmí být správná možnost systematicky delší ani kratší: tam, kde se délky liší, je správná delší zhruba v polovině otázek, a to i mezi otázkami s nápadnějším rozdílem (nad 10 %). Jinak se dá tipovat podle délky. Má-li jedna možnost konkrétní údaje (čísla, roky, příklady, citace, rozvinutí v závorkách), má je i druhá, jinak správnou odpověď prozradí právě podrobnost.
5. **Špatná odpověď je věrohodná**, ne zjevný nesmysl: záměna se sousedním pojmem (ideálně z téže přednášky), opak, nebo správné tvrzení o něčem jiném. Zároveň nesmí být správná ani obhajitelná jako celek. Pravdivou část obsahovat může, ale celek nesmí být možné považovat za pravdivý (skládá-li se z více tvrzení, nesmí být pravdivá všechna). Ne „nehodí se pro všechny týmy“ jako celá špatná možnost proti správnému „nehodí se pro všechny situace“: týmy jsou situace, takže by celek byl pravdivý.
6. **Možnosti na sobě nezávisí.** Žádné „A i B“, „žádná z uvedených“ ani odkazy na písmeno, skript pořadí míchá.
7. **Pozice správné odpovědi se v souboru střídá** (A a B zhruba půl na půl).
8. **Původ odpovědi patří na řádek se slidem, ne do zadání.** Pokud slide odpověď neuvádí a je doplněná z obecných znalostí nebo vyplývá z čísel, napsat za číslo slidu `· doplněno: důvod`. Zadání tak nic neprozradí.
9. **Zkratky se rozvádějí.** Za zkratku se při prvním výskytu v otázce napíše do závorky její rozvinutí, např. WBS (Work Breakdown Structure); vyskytuje-li se jen v možnostech, rozvádí se v obou. Nerozvádějí se všeobecně známé zkratky (SW, HW, IT, ID, SMS), názvy organizací a norem (ISO, IEEE, NASA, MS) a zkratka, která je předmětem otázky („Co znamená zkratka X?“, „Co je ‚SEP management‘?“), protože její rozvinutí je součástí odpovědi. Nerozvádí se ani tehdy, když by rozvinutí prozradilo odpověď (např. PRINCE2 = „projekty v řízeném prostředí“ v otázce, pro jaké prostředí se metodika hodí).
10. **Otázky na význam zkratky** mají obě možnosti ve tvaru rozvinutí a českého vysvětlení v závorce, aby se nelišily konkrétností. Špatné rozvinutí sedí na zkratku stejně dobře jako správné: každému písmenu odpovídá slovo (nebo část slova, jako W v SoftWare) na stejném místě, aby ho nešlo vyřadit pouhým porovnáním písmen (u SWEBOK nestačí „Software Engineering Benchmark Kit“, protože chybí slovo na O).
11. **Špatná odpověď se správnou soutěží.** Popisuje totéž téma a stejný druh tvrzení (jiný obsah téhož pojmu, sousední pojem, opak), ne jiné téma. Nesmí jít vyřadit jen proto, že neladí s významem pojmu v zadání (např. „jednorázová“ u rámcové smlouvy, „jednou týdně“ u daily scrumu). Kdo látku nezná, nesmí správnou odpověď odvodit z překladu nebo doslovného významu názvů. To platí i pro opak a prohození definic dvou pojmů, když samy názvy říkají, co ke kterému patří (response time je o reakci, fix-time o opravě). Pak se ptát na to, co z názvu neplyne (např. podle čeho se fix-time stanovuje). Správná odpověď neopakuje slova ze zadání víc než špatná.
12. **Obě možnosti mají stejný tón.** Umírněná slova (rozumně, přiměřeně, zpravidla, typicky, do určité míry, „ale“) mají obě možnosti, nebo žádná; totéž platí pro absolutní slova (vždy, nikdy, jen, pouze, každý, všechny, co nejvíc, automaticky). Jinak se správná odpověď pozná podle tónu, ne podle znalosti.
13. **Každý pojem z látky jde z otázek definovat.** Kdo zná správné odpovědi na všechny otázky o pojmu (technice, roli, dokumentu, metrice apod.), musí umět říct, co to je a čím se liší od sousedních pojmů. Každý pojem, který se objeví v zadání nebo v možnostech, proto potřebuje otázku, která ho spojí s jeho definicí v kterémkoli směru („Co je X?“ i „Jak se říká tomu, že …?“), nebo několik otázek, jejichž správné odpovědi definici dohromady pokryjí celou. Nestačí otázky jen na výhody, použití, příklady nebo dílčí vlastnosti, ani samotné rozvinutí zkratky. Ptá-li se některá otázka na jednu část celku s danou skladbou (sloupce registru, fáze, role), musí správné odpovědi vyjmenovat i všechny jeho části (vedle otázky na sloupec „mitigace“ i otázka na seznam sloupců). Jsou-li části samy pojmy (úrovně modelu, fáze cyklu, kvadranty), má navíc každá otázku na svůj obsah, nejen některé z nich (k fázím Do a Act cyklu PDCA patří i Plan a Check, k výčtu úrovní CMM otázka na každou úroveň). Definuje se pojem z látky, ne obecná slova (software, tým, zákazník). Plyne-li z názvu část definice, otázka rozlišuje ve zbytku (pravidlo 11); plyne-li z něj celá, definiční otázka potřeba není. Pokud definici neuvádí slidy, doplnit ji podle pravidla 8.

---

## 01 Softwarový proces a SPI

Soubor: `přednášky/01_zvlast/01_SoftwareProcess.pdf`

**1.1** Co je softwarový proces neboli SDLC (Software Development Lifecycle)?
- A) Množina aktivit nutných ke vzniku software včetně jejich souslednosti, opakování, vstupů a výstupů ✅
- B) Konkrétní metodika řízení softwarového projektu, která předepisuje role, schůzky a nástroje

*Slide 2*

**1.2** Které aktivity je v každém SW procesu nutné udělat vždy?
- A) Specifikaci (co systém bude dělat), architekturu a design, implementaci a validaci ✅
- B) Elicitaci, analýzu, specifikaci a validaci (aktivity práce s požadavky)

*Slide 2*

**1.3** Co patří mezi výhody vodopádu?
- A) Rovnoměrné vytížení rolí (analytik, vývojář, tester), nízká režie a brzké ověření zadání praxí
- B) Jasně definovaný plán, predikovatelnost (čas, rozsah, cena) a snadná koordinace práce ✅

*Slide 4*

**1.4** Co patří mezi nevýhody vodopádu?
- A) Nutnost chápat zadání už na začátku, špatná reakce na změny a pozdní první dodávka zákazníkovi ✅
- B) Nutné kontinuální zapojení členů týmu a silný business vlastník, který průběžně rozhoduje

*Slide 4*

**1.5** Čím se iterativní model liší od vodopádu?
- A) Kratší iterace s verzemi, které nemusí být produkční, a práce s vizí namísto zadání
- B) Systém vzniká v několika verzích dělaných vodopádem a zákazník vidí prototypy dřív ✅

*Slide 5*

**1.6** Jak si iterativní model vede oproti vodopádu v reakci na změny a v rychlosti dodávky?
- A) Lépe než vodopád: změny jdou do dalších verzí, ale jejich dodání není rychlé ✅
- B) Lépe než vodopád: změny jdou do běžící verze, ale rychlost dodání neovlivní

*Slide 5*

**1.7** Jaké nevýhody má agilní přístup?
- A) Nelze predikovat čas, rozsah ani cenu, takže každý termín i rozpočet zůstávají otevřené
- B) Nutné kontinuální zapojení všech členů týmu, silný business vlastník a změna myšlení ✅

*Slide 6*

**1.8** Jak dlouhý bývá sprint ve Scrumu a jak často se koná daily scrum?
- A) Sprint trvá 2–4 týdny a daily scrum se koná každých 24 hodin ✅
- B) Sprint trvá 6–8 týdnů a daily scrum se koná každých 24 hodin

*Slide 8*

**1.9** Co upřednostňuje Agilní manifest?
- A) Krátké iterace před dlouhými, samoorganizaci týmu před řízením shora, automatizované testy před ručním ověřováním a osobní rozhovor před psanou komunikací
- B) Jednotlivce a interakce před procesy a nástroji, fungující software před obsáhlou dokumentací, spolupráci se zákazníkem před vyjednáváním o smlouvě a reakci na změnu před plánem ✅

*Slide 10*

**1.10** Co je podle 12 principů agilního vývoje primárním měřítkem pokroku?
- A) Fungující software, který se průběžně dodává ✅
- B) Story points splněné v jednotlivých iteracích

*Slide 11*

**1.11** Jak 12 principů agilního vývoje definuje jednoduchost (simplicity)?
- A) Jako umění maximalizovat množství práce, která se nedělá ✅
- B) Jako umění dodat co nejvíc funkcí s co nejmenším množstvím kódu

*Slide 11*

**1.12** Jaké jsou důvody pro agilní přístup?
- A) Umožňuje přijímat změny bez zapojení zákazníka, protože zadání si průběžně doplňuje tým
- B) Umožňuje reagovat na změny, pracovat s vizí místo pevného zadání a průběžně zkoušet nápady ✅

*Slide 12 (slide 15: agile není omluva pro absenci procesu)*

**1.13** Co znamená, že tvorba software „není nákup auta“?
- A) Při tvorbě software se na rozdíl od auta platí průběžně po částech, ne jen při převzetí
- B) Business je součástí procesu tvorby software, zadavatel si nepřebírá jen hotový výsledek ✅

*Slide 13*

**1.14** Jaký má být product owner?
- A) Člověk s vizí produktu, s časem se jí věnovat a se schopností dělat rozhodnutí ✅
- B) Člověk, který sbírá požadavky na produkt od zadavatele a rozhodnutí o nich nechává na něm

*Slide 14*

**1.15** Co znamená „doing agile“ místo „being agile“?
- A) Soustředění na dodávky místo na metodiku: tým dodává funkční software a agilní praktiky vynechává
- B) Soustředění na praktiky místo na podstatu: napodobování toho, co funguje jinde, aniž víme proč ✅

*Slides 16–17*

**1.16** Co platí o agilním přístupu jako o „silver bullet“ (univerzálním řešení)?
- A) Nevyřeší všechny problémy organizace: pomůže i bez jasné vize, kterou nahradí průběžná zpětná vazba
- B) Nevyřeší všechny problémy organizace: nepomůže bez jasné vize a nehodí se pro všechny situace ✅

*Slide 18*

**1.17** Co znamená zkratka SPI?
- A) Software Process Improvement, tedy zlepšování softwarového procesu ✅
- B) Software Project Integration, tedy integrace projektů v rámci organizace

*Slide 19*

**1.21** Jak jdou po sobě úrovně CMM (Capability Maturity Model)?
- A) Initial, Defined, Repeatable, Managed, Optimizing
- B) Initial, Repeatable, Defined, Managed, Optimizing ✅

*Slide 23*

**1.22** Co platí o CMMI (Capability Maturity Model Integration)?
- A) Nástupce CMM (Capability Maturity Model) s 5 úrovněmi a 22 key process areas, který existuje ve variantách staged a continuous ✅
- B) Nástupce CMM (Capability Maturity Model) se 3 úrovněmi a 22 key process areas, který existuje ve variantách staged a continuous

*Slide 24*

**1.23** Na co má podle přístupu SEL (Software Engineering Laboratory) při NASA vývojová organizace zaměřit své úsilí o zkvalitňování?
- A) Na zamezení minulých problémů a opakování minulých úspěchů ✅
- B) Na převzetí osvědčených praktik z norem ISO a jejich zavedení v týmech

*Slide 25*

**1.24** Co musí organizace při zlepšování softwarového procesu vědět na samém začátku?
- A) Současný stav vlastního procesu vývoje a jeho charakteristiky ✅
- B) Proces vývoje nejúspěšnějších firem a jak ho převzít

*Slide 27*

**1.25** Co znamená zkratka SDLC?
- A) Software Development Lifecycle (model životního cyklu vývoje software) ✅
- B) System Deployment Lifecycle (model životního cyklu nasazení systému do provozu)

*Slide 2*

**1.26** Co znamená zkratka PDCA?
- A) Prepare-Design-Create-Approve (připrav, navrhni, vytvoř, schval)
- B) Plan-Do-Check-Act (plánuj, proveď, zkontroluj, jednej) ✅

*Slide 20*

**1.27** Co znamená zkratka CMM?
- A) Capability Maturity Model (model zralosti schopností organizace) ✅
- B) Continuous Metrics Method (metoda průběžného sběru metrik o procesu)

*Slide 23 · doplněno: slide zkratku nerozvádí*

**1.28** Co znamená zkratka CMMI?
- A) Capability Metrics and Management Initiative (iniciativa pro metriky a řízení schopností)
- B) Capability Maturity Model Integration (integrovaný model zralosti schopností) ✅

*Slide 24 · doplněno: slide uvádí jen zkratku*

**1.29** Co znamená zkratka KPA v modelu CMMI (Capability Maturity Model Integration)?
- A) Key Process Area (klíčová procesní oblast, kterou musí organizace na dané úrovni zvládat) ✅
- B) Key Performance Attribute (klíčový atribut výkonnosti, kterým se měří projekty)

*Slide 24*

**1.30** Co je product backlog ve Scrumu?
- A) Seznam všech požadavků na produkt, který se před vývojem schválí a uzamkne (např. pro smlouvu)
- B) Prioritizovaný seznam všeho, co se má v produktu udělat (např. požadavky, úpravy a opravy) ✅

*Slide 8 · doplněno: slide ve schématu uvádí jen názvy Product Backlog a Sprint Backlog*

**1.31** Co se dělá ve fázi Act cyklu PDCA (Plan-Do-Check-Act, Demingův cyklus)?
- A) Řešení se rozpracuje do podoby přístupu použitelného i jinde v organizaci ✅
- B) Navržené řešení se poprvé vyzkouší v praxi, aby se ověřila jeho účinnost

*Slide 20*

**1.32** Co se dělá ve fázi Do cyklu PDCA (Plan-Do-Check-Act)?
- A) Navržené řešení se vyzkouší, aby se ověřilo, zda je opravdu účinné ✅
- B) Ověřené řešení se rozpracuje, aby šlo použít i v dalších útvarech

*Slide 20*

**1.33** Do které skupiny přístupů k SPI (Software Process Improvement) patří CMMI (Capability Maturity Model Integration)?
- A) Mezi induktivní přístupy
- B) Mezi preskriptivní přístupy ✅

*Slide 22*

**1.34** Co je vodopádový model?
- A) Model s oddělenými fázemi, které jdou po sobě od analýzy požadavků po provoz a údržbu ✅
- B) Model s fázemi, které běží souběžně a plynule se přelévají od analýzy požadavků po údržbu

*Slide 4*

**1.35** Co je agilní vývoj?
- A) Přístup bez iterací a plánu, v němž tým průběžně řeší to, co byznys zrovna nejvíc potřebuje
- B) Přístup s velmi krátkými iteracemi, verzemi, které nemusí být produkční, a se stálým zapojením týmu ✅

*Slide 6 · doplněno: slide popisuje agilní přístup jen jako změny oproti iterativnímu*

**1.36** Co je Scrum?
- A) Agilní rámec s časově pevnými sprinty a s vlastními rolemi, událostmi a backlogy ✅
- B) Agilní metoda bez sprintů, která plynule řídí tok úkolů a omezuje rozpracovanou práci

*Slide 8 · doplněno: slide obsahuje jen schéma*

**1.37** Co je sprint ve Scrumu?
- A) Závěrečná zrychlená etapa před releasem, v níž tým dokončí a opraví celý produkt
- B) Časově pevná iterace, na jejímž konci má vzniknout použitelný přírůstek produktu ✅

*Slide 8 · doplněno: slide obsahuje jen schéma*

**1.38** Co je daily scrum?
- A) Krátká denní synchronizace vývojářů, kteří si upraví plán práce k cíli sprintu ✅
- B) Krátká denní porada, na které vedoucí zkontroluje práci vývojářů a rozdá jim úkoly

*Slide 8 · doplněno: slide obsahuje jen schéma*

**1.39** Co je product owner ve Scrumu?
- A) Zástupce zákazníka jako vlastníka produktu, který hotový produkt na konci převezme
- B) Role odpovědná za hodnotu produktu, která určuje pořadí položek v product backlogu ✅

*Slide 14 · doplněno: slide uvádí jen vlastnosti product ownera*

**1.40** Co je cyklus PDCA?
- A) Opakovaný cyklus průběžného zlepšování: naplánovat, vyzkoušet, vyhodnotit a zavést ✅
- B) Opakovaný cyklus vývoje verzí software: naplánovat, naprogramovat, otestovat a nasadit

*Slide 20*

**1.41** Co hodnotí modely CMM (Capability Maturity Model) a CMMI (Capability Maturity Model Integration)?
- A) Zralost vyvíjeného produktu, tedy jeho připravenost k nasazení, v postupných úrovních
- B) Zralost procesů organizace, tedy jak řízeně a opakovatelně pracuje, v postupných úrovních ✅

*Slide 23 · doplněno: slidy výslovně neříkají, co modely hodnotí*

**1.42** Čím se u CMMI (Capability Maturity Model Integration) liší reprezentace staged a continuous?
- A) Staged hodnotí zralost organizace jako celku, continuous schopnost v jednotlivých procesních oblastech ✅
- B) Staged hodnotí organizaci jednorázovým auditem po etapách, continuous ji hodnotí průběžně po celý rok

*Slide 24 · doplněno: slide uvádí jen názvy*

**1.43** Z jaké premisy vychází induktivní přístup k SPI (Software Process Improvement)?
- A) Zlepšovat se má podle praktik, které se osvědčily ve velkém počtu jiných organizací
- B) Zlepšovat se má to, co odpovídá stavu, cílům a problémům konkrétní organizace ✅

*Slide 22*

**1.44** Co říká 12 principů agilního vývoje o zákazníkovi, dodávkách a změnách?
- A) Spokojit zákazníka brzkou a průběžnou dodávkou, vítat i pozdní změny, dodávat po týdnech a denně spolupracovat s byznysem ✅
- B) Spokojit zákazníka dodáním sjednaného rozsahu, vítat změny mezi iteracemi, dodávat po čtvrtletích a zvát byznys na hodnocení

*Slide 11*

**1.45** Co říká 12 principů agilního vývoje o lidech a fungování týmu?
- A) Stavět na zkušených lidech s jasnými rolemi, domlouvat se přes backlog, nechat architekta navrhnout řešení a tým hodnotit po releasu
- B) Stavět na motivovaných lidech, kterým se věří, mluvit tváří v tvář, nechat návrh vzejít ze samoorganizovaných týmů a pravidelně se zlepšovat ✅

*Slide 11*

**1.46** Co říká 12 principů agilního vývoje o měření pokroku, tempu a kvalitě?
- A) Měřit pokrok fungujícím softwarem, držet udržitelné tempo, průběžně dbát na techniku a návrh a maximalizovat množství neudělané práce ✅
- B) Měřit pokrok splněnými story points, tempo zvyšovat s růstem zkušeností, techniku a návrh řešit refaktoringem a minimalizovat množství kódu

*Slide 11*

**1.47** Které tři role má Scrum?
- A) Product owner, Scrum manager a analytici (analysts)
- B) Product owner, Scrum master a vývojáři (developers) ✅

*Slide 8 · doplněno: slidy výčet rolí neuvádějí*

**1.48** Které události má Scrum?
- A) Sprint, sprint planning, daily scrum, sprint review a retrospektivu ✅
- B) Sprint, release planning, daily scrum, sprint demo a status meeting

*Slide 8 · doplněno: schéma ukazuje jen sprint a daily scrum*

**1.49** Které tři artefakty má Scrum?
- A) Product backlog, burndown report a dokumentaci (documentation) sprintu
- B) Product backlog, sprint backlog a přírůstek (increment) produktu ✅

*Slide 8 · doplněno: schéma je ukazuje, ale neoznačuje je jako artefakty*

**1.50** Co dělá Scrum master?
- A) Pomáhá týmu i organizaci správně používat Scrum a dbá na odstraňování překážek ✅
- B) Přiděluje vývojářům úkoly, hlídá jejich plnění a o průběhu Scrumu informuje vedení

*Slide 8 · doplněno: slidy tuto roli nepopisují*

**1.51** Co se děje na sprint planningu?
- A) Product owner odhadne položky product backlogu a na sprint je rozdělí vývojářům
- B) Tým stanoví cíl sprintu, vybere položky z product backlogu a rozmyslí, jak je dodat ✅

*Slide 8 · doplněno: slidy tuto událost nepopisují*

**1.52** Co je sprint review?
- A) Setkání na konci sprintu, kde tým se stakeholdery projde výsledek a probere, co dál ✅
- B) Kontrola zdrojového kódu ze sprintu, kterou si vývojáři udělají před jeho uzavřením

*Slide 8 · doplněno: slidy tuto událost nepopisují*

**1.53** Co je retrospektiva ve Scrumu?
- A) Setkání, na kterém stakeholdeři zpětně zhodnotí dodané funkce a rozhodnou o převzetí
- B) Setkání, na kterém tým zhodnotí, jak se mu pracovalo, a domluví se na zlepšeních ✅

*Slide 8 · doplněno: slidy tuto událost nepopisují*

**1.54** Co je sprint backlog?
- A) Cíl sprintu, položky vybrané z product backlogu a plán, jak je tým dodá ✅
- B) Backlog položek, které se v dřívějších sprintech nestihly a čekají na dokončení

*Slide 8 · doplněno: schéma uvádí jen název*

**1.55** Co je přírůstek (increment) ve Scrumu?
- A) Nárůst počtu story points, které tým dokončil, oproti předchozímu sprintu
- B) Hotová a použitelná část produktu, která navazuje na dříve dokončené části ✅

*Slide 8 · doplněno: schéma uvádí jen název „potentially shippable product increment“*

**1.56** Které dva systematické přístupy k SPI (Software Process Improvement) se rozlišují a z čeho vycházejí?
- A) Preskriptivní (správné praktiky jsou známé a předepisují se) a induktivní (vychází se ze stavu a cílů organizace) ✅
- B) Procesní (měří se kroky vývojového procesu a ty se upravují) a produktový (vychází se z chyb v dodaných produktech)

*Slide 22*

**1.57** Čím se vyznačuje nejnižší úroveň modelu CMM (Capability Maturity Model), Initial?
- A) Proces je nahodilý, úspěch stojí na jednotlivcích a úroveň nemá žádné klíčové procesní oblasti ✅
- B) Proces je teprve sepsaný v prvních směrnicích a úroveň má jedinou klíčovou procesní oblast, a to jejich zavádění

*Slide 23 · doplněno: slide u úrovně Initial nemá popis ani oblasti, nahodilost procesu a závislost na jednotlivcích jsou doplněné*

**1.58** Jaký proces a které klíčové procesní oblasti přináší úroveň Repeatable modelu CMM (Capability Maturity Model)?
- A) Standardní proces organizace: jeho správa a definice, školení, integrované řízení, vývoj produktu a peer review
- B) Disciplinovaný proces: požadavky, plánování a sledování projektu, subdodávky, zajištění kvality a konfigurace ✅

*Slide 23*

**1.59** Jaký proces a které klíčové procesní oblasti přináší úroveň Defined modelu CMM (Capability Maturity Model)?
- A) Standardní proces organizace: jeho správa a definice, školení, integrované řízení, vývoj produktu, koordinace skupin a peer review ✅
- B) Popsaný proces projektu: definice požadavků, plánování, sledování, subdodávky, zajištění kvality a konfigurace

*Slide 23*

**1.60** Jaký proces a které klíčové procesní oblasti přináší úroveň Managed modelu CMM (Capability Maturity Model)?
- A) Disciplinovaný proces: řízení požadavků a plánu projektu a sledování jeho postupu
- B) Předvídatelný proces: kvantitativní řízení procesu a řízení kvality softwaru ✅

*Slide 23*

**1.61** Jaký proces a které klíčové procesní oblasti přináší úroveň Optimizing modelu CMM (Capability Maturity Model)?
- A) Neustále se zlepšující proces: prevence defektů a řízení změn technologií i procesu ✅
- B) Neustále se zlepšující proces: kvantitativní řízení procesu a řízení kvality softwaru

*Slide 23*

**1.62** Co se dělá ve fázi Plan cyklu PDCA (Plan-Do-Check-Act)?
- A) Naplánuje se, jak už ověřené řešení rozšířit do dalších útvarů a kdo za to bude odpovídat
- B) Prověří se současná výkonnost a problémy, navrhne se řešení a naplánuje se jeho provedení ✅

*Slide 20*

**1.63** Co se dělá ve fázi Check cyklu PDCA (Plan-Do-Check-Act)?
- A) Zhodnotí se výsledky testu, posoudí se jejich dosažení a řeší se, co brání zlepšení ✅
- B) Zkontroluje se, zda týmy zavedené řešení dodržují, a tam, kde ne, se zjedná náprava

*Slide 20*

**1.64** Co jsou vývojáři (developers) ve Scrumu?
- A) Členové týmu, kteří ve sprintu společně vytvářejí použitelný přírůstek produktu ✅
- B) Programátoři, kteří píší kód, zatímco testování zajišťuje samostatná role mimo tým

*Slide 8 · doplněno: slidy tuto roli nepopisují*

---

## 02 Odhady, nabídky, měření a historie

Soubor: `přednášky/02_ProposalsEstimationsMeasurement.pdf`

**2.1** K čemu slouží RFI?
- A) Ke zmapování terénu; není závazné pro žádnou stranu, termíny i ceny jsou jen rámcové ✅
- B) Ke zmapování terénu; dodavatele zavazuje ke všem termínům i cenám z jeho odpovědi

*Slide 6*

**2.2** Co platí pro RFP (Request For Proposal)?
- A) Poptává dodávku podle konkretizovaného zadání s cenou a harmonogramem, ale zpravidla dodavatele nezavazuje
- B) Poptává dodávku podle konkretizovaného zadání s cenou a harmonogramem a bývá závazné pro dodavatele ✅

*Slide 6*

**2.3** Jaké módy spolupráce (způsoby účtování) se u zakázek rozlišují?
- A) License Fee, Maintenance & Support a Service Fee
- B) Fix Time Fix Price, Time & Material a Success Fee ✅

*Slide 7*

**2.5** Co má dodavatel uvést v části „Compliance“ své nabídky na RFP (Request For Proposal)?
- A) Seznam referenčních projektů a certifikací, kterými prokazuje schopnost zadání splnit
- B) Tabulku požadavků zadání, které jeho nabídka nesplňuje, s popisem a navrženou alternativou ✅

*Slide 9*

**2.6** Při otevírání obálek veřejné zakázky (portál MSp) se ceny 14 nabídek na totéž zadání pohybovaly od 4,4 do 13,4 mil. Kč. Co to ilustruje?
- A) Že dodavatelé totéž zadání v nabídkách odhadnou podobně a ceny liší jejich denní sazby
- B) Že se ceny nabídek na totéž zadání v realitě výběrových řízení liší i několikanásobně ✅

*Slide 10*

**2.7** Co je potřeba ujasnit, než se začne odhadovat pracnost?
- A) Co přesně se odhaduje (jen implementace, nebo vše), jaké jsou omezující podmínky a jaká metoda odhadu se použije ✅
- B) Kolik lidí bude pracovat (jen vývojáři, nebo celý tým), kolik stojí jejich den a kdy projekt začne

*Slide 12*

**2.9** Jak se říká tomu, že nejistota odhadu je největší na začátku projektu a zužuje se, jak se upřesňuje zadání a projekt postupuje?
- A) Klín nejistoty
- B) Kužel nejistoty ✅

*Slide 13 · doplněno: slide uvádí jen pojem*

**2.10** Které metody lze použít k odhadu pracnosti?
- A) Top-down a bottom-up, dekompozice, výpočet z počitatelných veličin, odhad z historických dat a T-shirt ✅
- B) Burndown, velocity a earned value, které se počítají z naměřených dat v průběhu projektu

*Slide 14*

**2.11** Z čeho vychází základní model COCOMO (Constructive Cost Model)?
- A) Z velikosti systému v KLOC (tisících řádků kódu) a typu projektu (organic, semi-detached, embedded) ✅
- B) Z počtu user stories a velocity (story points za sprint) týmu, ze kterých se spočítá počet iterací (sprintů)

*Slide 15*

**2.12** Kdy nejsou standardizované metodiky odhadu, např. funkční body, COCOMO (Constructive Cost Model) nebo Putnam, vhodné?
- A) Při sériové výrobě podobných projektů s ověřenými koeficienty
- B) U nových technologií, jazyků nebo oblastí a podle fáze projektu ✅

*Slide 16*

**2.13** K čemu slouží okrajové podmínky v nabídce?
- A) Určují rozpětí, v němž se smí pohybovat pracnost a cena, např. dolní a horní mez v člověkodnech
- B) Vymezují předpoklady, za nichž odhad a cena platí, např. co dodá zákazník a co se stane při změně požadavků ✅

*Slide 18*

**2.14** Tým dostal od PM (project manager) úkol odhadnout změnové řízení a odpověděl „5,5 MD (man-day)“. Na dotazy PM přiznal, že se nezeptal klienta, nerozdělil analýzu a realizaci, nepočítal dodávku a rizika kryje „nějaká rezerva“. Jaký závěr z toho plyne?
- A) Odhad bez metodiky snadno opomene části práce (ověření zadání, analýzu, dodávku, rizika) ✅
- B) Drobné změny má odhadovat PM sám (analýzu, dodávku i rizika), bez zapojení týmu

*Slide 19*

**2.15** Do kolika a jakých kategorií člení odhad metodika Profinitu?
- A) Do čtyř: analýza, design, implementace a testování, přičemž rizika se počítají zvlášť
- B) Do osmi: analýza, design, implementace, testování, project management, tvorba dodávky, ostatní a záruka ✅

*Slide 20*

**2.16** Jak se podle metodiky Profinitu prezentuje odhad?
- A) Jedním číslem v člověkodnech, aby byl pro zákazníka jednoznačný
- B) Rozsahem: minimum, maximum a expertní předpoklad, což vyjadřuje rizika ✅

*Slide 20*

**2.17** Proč je revize odhadu nutná?
- A) Protože vývojáři bývají přirozeně optimističtí a odhad často tvoří jiní lidé, než kdo ho realizuje ✅
- B) Protože odhady bývají naopak příliš pesimistické a revize je zkracuje, aby byla nabídka konkurenceschopná

*Slide 22*

**2.18** Proč vytvářet historii projektu?
- A) Pro audit a archivaci smluv (records management), aby šlo doložit, co projekt dodal a za kolik
- B) Jako zdroj metrik pro odhady, okrajových podmínek, rizik a poučení (lessons learned) pro další projekty ✅

*Slide 24*

**2.19** Co je nutnou podmínkou pro využití historie projektů?
- A) Přepočet dřívějších projektů na jednu míru (funkční body), aby šly porovnávat
- B) Existence naměřených dat (čas, pracnost, rozsah) z dříve dokončených projektů ✅

*Slide 26*

**2.20** Které čtyři základní metriky projektu se měří?
- A) Time (kalendářní čas), Size (rozsah), Effort (pracnost) a Quality (jakost) ✅
- B) Cost (náklady), Velocity (rychlost týmu), LOC (řádky kódu) a Bugs (počet chyb)

*Slide 28*

**2.21** Jak funguje odhad pracnosti analogií s dříve dokončeným projektem?
- A) Převezme se pracnost, kterou měl podobný projekt uvedenou v nabídce (např. za obrazovky), bez dalších úprav
- B) Pracnost se odvodí z naměřených dat podobného projektu (např. z počtu obrazovek) a upraví se podle rozdílů ✅

*Slide 32*

**2.22** Co znamená zkratka FTFP?
- A) Fix Time Fix Price (pevný termín, pevná cena) ✅
- B) Fixed Team, Flexible Price (pevný tým, pružná cena)

*Slide 7 (zkratka FTFP: přednáška 03, slide 2)*

**2.25** Co je team lease (bodyshop)?
- A) Pronájem týmu zákazníkovi, který dodavatel sám řídí (dodavatel ručí za dohodnutý výsledek práce)
- B) Pronájem lidí zákazníkovi, kteří pracují pod jeho vedením (dodavatel dodává kapacitu, ne výsledek) ✅

*Slide 7 · doplněno: slide uvádí jen název*

**2.26** Co znamená zkratka COCOMO?
- A) Code Complexity Model (model složitosti zdrojového kódu)
- B) Constructive Cost Model (konstruktivní model nákladů) ✅

*Slide 15 · doplněno: slide uvádí jen zkratku a vzorce*

**2.27** Co znamená zkratka KLOC?
- A) Kilo lines of code (tisíce řádků kódu) ✅
- B) Kilo lines of comments (tisíce řádků komentářů)

*Slide 15 · doplněno: slide uvádí jen zkratku, používá se ve vzorcích COCOMO*

**2.28** Co znamená zkratka MD v odhadech pracnosti?
- A) Mean Duration (průměrná doba trvání jednoho úkolu přepočtená na dny)
- B) Man-day (člověkoden, práce jedné osoby za jeden pracovní den) ✅

*Slide 19 · doplněno: slide uvádí jen zkratku*

**2.30** Co je odhad metodou T-shirt?
- A) Položkám se přiřadí velikosti (S, M, L, XL), které mají ve firemní tabulce předem daný počet člověkodnů
- B) Položkám se přiřadí hrubé relativní velikosti (S, M, L, XL), které se na pracnost převedou až později ✅

*Slide 14 · doplněno: slide uvádí jen název*

**2.31** Kdo u módu spolupráce Time & Material nese riziko, že práce zabere víc času, než se čekalo?
- A) Dodavatel
- B) Zákazník ✅

*Slide 7 · doplněno: slide uvádí jen název*

**2.32** Co je COCOMO?
- A) Parametrický model, který z počtu řádků kódu počítá pracnost, dobu vývoje a počet lidí ✅
- B) Expertní metoda, při které tým o ceně opakovaně hlasuje, dokud se na ní neshodne

*Slide 15 · doplněno: slide uvádí jen vzorce*

**2.33** Co v modelu COCOMO (Constructive Cost Model) znamená typ projektu organic?
- A) Projekt, jehož rozsah během vývoje postupně narůstá podle nových požadavků
- B) Menší projekt zkušeného týmu ve známém prostředí s volnějšími požadavky ✅

*Slide 15 · doplněno: slide uvádí jen název typu a koeficienty*

**2.34** Co v modelu COCOMO (Constructive Cost Model) znamená typ projektu semi-detached?
- A) Mezistupeň mezi typy organic a embedded velikostí týmu i přísností omezení ✅
- B) Projekt, jehož část týmu pracuje odděleně od zbytku, například u zákazníka

*Slide 15 · doplněno: slide uvádí jen název typu a koeficienty*

**2.35** Co v modelu COCOMO (Constructive Cost Model) znamená typ projektu embedded?
- A) Projekt vestavěný do většího programu, jehož plánem a rozpočtem se řídí
- B) Projekt svázaný přísnými omezeními hardwaru, softwaru, předpisů a provozu ✅

*Slide 15 · doplněno: slide uvádí jen název typu a koeficienty*

**2.36** Co jsou funkční body?
- A) Míra velikosti software podle funkcí poskytovaných uživateli, nezávislá na technologii ✅
- B) Míra velikosti software podle počtu funkcí a metod naprogramovaných ve zdrojovém kódu

*Slide 15 · doplněno: slide uvádí jen název*

**2.37** Co popisuje Putnamův model?
- A) Rozdělení projektů do tří typů podle omezení, které mají vlastní sady koeficientů
- B) Vztah velikosti systému k pracnosti, produktivitě týmu a době vývoje v jedné rovnici ✅

*Slide 15 · doplněno: slide uvádí jen vzorec*

**2.38** Co je závazná pracnost?
- A) Pracnost, ke které se dodavatel zavázal a za jejíž překročení nese odpovědnost ✅
- B) Odhad pracnosti, který dodavatel zpřesní až po podpisu smlouvy

*Slide 13 · doplněno: slide uvádí jen pojem*

**2.39** K čemu slouží RFQ (Request for Quotation)?
- A) K poptání orientační ceny ve chvíli, kdy zadavatel teprve zjišťuje, co by chtěl
- B) K poptání cenové nabídky na plnění, které už má zadavatel přesně specifikované ✅

*Slide 6 · doplněno: slidy RFQ neuvádějí*

**2.40** Co je application management outsourcing?
- A) Převzetí podpory a správy aplikace zákazníka externím dodavatelem ✅
- B) Pronájem vývojářů aplikací, jejichž práci po dobu zakázky řídí zákazník

*Slide 7 · doplněno: slide uvádí jen „aplikační podpora / převzetí“*

**2.41** Co je chybou při poptávání software?
- A) Oslovit velký počet dodavatelů, aby mezi nimi vznikla silná konkurence ✅
- B) Předepsat dodavatelům podobu odpovědí, aby šly snadno mezi sebou porovnat

*Slide 8*

**2.42** Jak spolu souvisí odhad, závazná pracnost a cena?
- A) Jde o různé veličiny: závazek i cena se z odhadu spočítají pevným vzorcem se sazbou a rezervou
- B) Jde o různé veličiny: závazek a cena z odhadu vycházejí a vznikají samostatným rozhodnutím ✅

*Slide 13 · doplněno: slide uvádí jen, že se tyto tři veličiny liší*

**2.43** Pracnost E se v základním modelu COCOMO (Constructive Cost Model) počítá jako `E = a_b · KLOC^(b_b)`, kde KLOC (tisíce řádků kódu) je velikost systému, a_b násobící koeficient a b_b exponent podle typu projektu. Jaké koeficienty má typ organic?
- A) `a_b = 2,4` a `b_b = 1,05` ✅
- B) `a_b = 3,6` a `b_b = 1,20`

*Slide 15*

**2.44** Pracnost E se v základním modelu COCOMO (Constructive Cost Model) počítá jako `E = a_b · KLOC^(b_b)`, kde KLOC (tisíce řádků kódu) je velikost systému, a_b násobící koeficient a b_b exponent podle typu projektu. Jaké koeficienty má typ semi-detached?
- A) `a_b = 2,4` a `b_b = 1,05`
- B) `a_b = 3,0` a `b_b = 1,12` ✅

*Slide 15*

**2.45** Pracnost E se v základním modelu COCOMO (Constructive Cost Model) počítá jako `E = a_b · KLOC^(b_b)`, kde KLOC (tisíce řádků kódu) je velikost systému, a_b násobící koeficient a b_b exponent podle typu projektu. Jaké koeficienty má typ embedded?
- A) `a_b = 3,6` a `b_b = 1,20` ✅
- B) `a_b = 3,0` a `b_b = 1,12`

*Slide 15*

**2.46** Jaké varianty modelu COCOMO (Constructive Cost Model) se rozlišují?
- A) Organic, semi-detached, embedded a novější COCOMO II
- B) Basic, intermediate, detailed a novější COCOMO II ✅

*Slide 15*

**2.47** Z jakých částí se skládá nabídka podle vzorové struktury RFP (Request For Proposal)?
- A) Z odborné (návrh řešení, součinnost zadavatele, compliance, harmonogram a rizika) a z komerční ✅
- B) Z odborné (návrh řešení, referenční projekty, certifikace dodavatele a složení týmu) a ze smluvní

*Slide 9*

**2.48** Co znamená zkratka RFI?
- A) Release For Integration (vydání k integraci)
- B) Request For Information (žádost o informace) ✅

*Slide 6*

**2.49** Co je Time & Material?
- A) Zákazník platí skutečně odpracované hodiny nebo dny podle dohodnutých sazeb a nese riziko, že práce zabere víc času ✅
- B) Zákazník platí pevnou cenu za dohodnutý výsledek a riziko delší práce nese dodavatel

*Slide 7 · doplněno: slide uvádí jen název*

**2.50** Co je Success Fee?
- A) Odměna dodavatele závislá na dosaženém výsledku, např. na úspoře nebo přínosu pro zákazníka ✅
- B) Pevná částka za hodiny, která se nemění ani při změně rozsahu zakázky

*Slide 7 · doplněno: slide uvádí jen název*

**2.51** Co se v nabídce uvádí jako návrh řešení?
- A) Popis toho, jak dodavatel zadání splní, včetně detailního popisu řešení ✅
- B) Seznam požadavků zadání, které dodavatel nesplní, s navrženou alternativou

*Slide 9*

**2.52** Co se v nabídce uvádí jako součinnost zadavatele?
- A) Seznam toho, co musí zákazník dodat nebo zajistit, např. přístupy, místnosti nebo HW ✅
- B) Odhad vlastní pracnosti dodavatele rozepsaný podle rolí jeho týmu a fází projektu

*Slide 9*

**2.53** Co se v nabídce uvádí jako harmonogram implementace?
- A) Plán aktivit a termínů, včetně předpokládané součinnosti zadavatele a doporučení pro implementaci ✅
- B) Rozpis ceny na jednotlivé členy týmu a jejich denní sazby po fázích projektu

*Slide 9*

**2.54** Co je v nabídce komerční část?
- A) Samostatný dokument s cenou, platebními podmínkami a dalšími smluvními podmínkami ✅
- B) Samostatný dokument s technickým návrhem řešení a popisem architektury systému

*Slide 9*

**2.55** Co se v nabídce uvádí jako rizika řešení?
- A) Možné problémy, které mohou ohrozit realizaci, spolu s doporučením, jak je eliminovat ✅
- B) Seznam referenčních projektů a certifikací, kterými dodavatel dokládá schopnosti

*Slide 9*

**2.56** Co znamená metoda odhadu top-down?
- A) Celkový odhad projektu se rozdělí na dílčí části ✅
- B) Odhady jednotlivých částí se sečtou do celkové pracnosti

*Slide 14*

**2.57** Co znamená metoda odhadu bottom-up?
- A) Odhady jednotlivých částí se sečtou do celkové pracnosti ✅
- B) Celkový odhad projektu se rozdělí na dílčí části

*Slide 14*

**2.58** Co je dekompozice v odhadu pracnosti?
- A) Rozdělení práce na menší části, např. podle funkčních celků, které se odhadnou zvlášť ✅
- B) Odvození pracnosti z naměřených dat podobného dokončeného projektu

*Slide 14*

**2.59** Co znamená odhad z počitatelných veličin?
- A) Pracnost se spočítá z počtu věcí, například obrazovek, modulů nebo tabulek, a jejich průměrné pracnosti ✅
- B) Pracnost se určí podle zkušeností experta bez rozpadu na části

*Slide 14*

**2.60** Co je basic COCOMO?
- A) Nejjednodušší varianta, která počítá pracnost jen z velikosti systému v KLOC a typu projektu ✅
- B) Varianta, která k velikosti přidává řadu nákladových faktorů a jejich koeficienty

*Slide 15 · doplněno: slide uvádí jen název variant*

**2.61** Co je intermediate COCOMO?
- A) Varianta, která k velikosti přidává řadu nákladových faktorů (cost drivers) ✅
- B) Varianta, která počítá pracnost zvlášť pro každou fázi projektu a faktory uplatňuje na jednotlivé moduly

*Slide 15 · doplněno: slide uvádí jen název variant*

**2.62** Co je detailed COCOMO?
- A) Varianta, která počítá pracnost zvlášť pro každou fázi projektu a faktory uplatňuje na jednotlivé moduly ✅
- B) Nejjednodušší varianta, která počítá pracnost jen z velikosti systému v KLOC a typu projektu

*Slide 15 · doplněno: slide uvádí jen název variant*

**2.63** Co je COCOMO II?
- A) Novější verze modelu COCOMO s úpravami pro moderní vývojové postupy ✅
- B) Model pro výpočet pracnosti z počtu user stories a velocity týmu

*Slide 15 · doplněno: slide uvádí jen název variant*

**2.64** Co zahrnuje kategorie Analýza v odhadu Profinitu?
- A) Práci na zjištění a popisu toho, co má systém dělat ✅
- B) Práci na kódování a programování jednotlivých funkcí systému

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.65** Co zahrnuje kategorie Design v odhadu Profinitu?
- A) Návrh řešení a architektury systému, včetně návrhu rozhraní a datového modelu ✅
- B) Ověřování, zda systém splňuje požadavky, spouštěním testovacích scénářů

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.66** Co zahrnuje kategorie Implementace v odhadu Profinitu?
- A) Programování a vytváření kódu podle návrhu ✅
- B) Ověřování hotového systému a hlášení nalezených chyb

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.67** Co zahrnuje kategorie Testování v odhadu Profinitu?
- A) Ověřování, zda systém funguje podle specifikace, včetně testů a oprav chyb ✅
- B) Programování a vytváření kódu podle návrhu

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.68** Co zahrnuje kategorie Project management v odhadu Profinitu?
- A) Plánování, řízení a komunikace projektu, včetně koordinace týmu a reportingu ✅
- B) Ověřování, zda výsledek odpovídá specifikaci, a hlášení chyb zákazníkovi

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.69** Co zahrnuje kategorie Tvorba dodávky v odhadu Profinitu?
- A) Příprava a balení výsledného řešení do podoby předané zákazníkovi, např. instalace a nasazení ✅
- B) Odhad rizik a rezerva pro nepředvídané události

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.70** Co zahrnuje kategorie Ostatní v odhadu Profinitu?
- A) Pracnost, která nepatří do jiné kategorie, např. konzultace nebo školení ✅
- B) Práce na programování a testování jednotlivých modulů systému

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.71** Co zahrnuje kategorie Záruka v odhadu Profinitu?
- A) Podpora a opravy chyb po předání systému v dohodnutém záručním období ✅
- B) Příprava a balení výsledného řešení do podoby předané zákazníkovi

*Slide 20 · doplněno: slide uvádí jen názvy kategorií*

**2.72** Co je metrika Time (čas) v měření projektu?
- A) Kalendářní čas trvání projektu nebo jeho části ✅
- B) Počet hodin, které členové týmu skutečně odpracovali

*Slide 28 · doplněno: slide uvádí jen název*

**2.73** Co je metrika Size (rozsah) v měření projektu?
- A) Míra velikosti výsledku, např. počtem řádků kódu nebo funkčních bodů ✅
- B) Počet chyb nalezených při testování a v provozu

*Slide 28 · doplněno: slide uvádí jen název*

**2.74** Co je metrika Effort (pracnost) v měření projektu?
- A) Práce vynaložená na projekt, vyjádřená v člověkodnech nebo člověkohodinách ✅
- B) Kalendářní čas, za který je projekt dokončen

*Slide 28 · doplněno: slide uvádí jen název*

**2.75** Co je metrika Quality (jakost) v měření projektu?
- A) Míra kvality výsledku, např. počtem a závažností chyb nalezených po předání ✅
- B) Míra velikosti výsledku, např. počtem řádků kódu nebo funkčních bodů

*Slide 28 · doplněno: slide uvádí jen název*

**2.76** Co je expertní předpoklad v odhadu?
- A) Nejpravděpodobnější hodnota odhadu, kterou určí zkušený odborník ✅
- B) Nejvyšší možná hodnota odhadu, kterou tým nepřekročí

*Slide 20 · doplněno: slide uvádí jen název*

---

## 03 Requirements Engineering

Soubor: `přednášky/03_Requirements_Engineering_Intro_2024_VŠ.pdf`

**3.1** Co pokrývá Requirements Engineering podle definice Kotonya a Sommerville?
- A) Všechny aktivity spojené s objevováním, dokumentováním a udržováním množiny požadavků na systém ✅
- B) Všechny kroky od sepsání specifikace požadavků po její předání týmu před návrhem a vývojem

*Slide 3*

**3.2** Proč je specifikace požadavků důležitá?
- A) Slouží jako formální schválení projektu, jehož obsah se při implementaci už příliš nemění
- B) Je zadáním pro design a vývoj a definuje rozsah dodávky, který je parametrem ceny díla ✅

*Slide 5*

**3.3** Z čeho se skládá věcný obsah IT požadavku?
- A) Z aktora, akce a vymezujících kritérií (conditions & constraints) ✅
- B) Z priority, vlastníka a odhadu pracnosti (priority, owner, effort)

*Slide 8*

**3.5** Jak se dělí požadavky podle fokusu (šíře záběru)?
- A) Na funkční (capabilities) a nefunkční (conditions, constraints) požadavky
- B) Na byznysové (high-level), uživatelské a systémové (technická realizace, low-level) ✅

*Slide 9*

**3.6** Jak se dělí požadavky podle zaměření?
- A) Na funkční (capabilities, conditions, constraints) a nefunkční (conditions, constraints, např. výkon a použitelnost) ✅
- B) Na byznysové (pohled zadavatele), uživatelské (pohled uživatele) a systémové (pohled technické realizace, např. návrh řešení, platforma)

*Slide 9*

**3.9** Jak se klasifikuje požadavek „Systém musí být k dispozici v režimu 24x7“ podle fokusu a zaměření?
- A) Jako uživatelský a funkční, protože popisuje činnost (práci), kterou uživatel se systémem dělá
- B) Jako byznysový a nefunkční, protože vyjadřuje vlastnost (dostupnost) požadovanou organizací ✅

*Slide 11*

**3.10** Z jakého typu požadavků a na jaký typ převádí analytik požadavky v procesu requirements engineering?
- A) Z byznysových požadavků zadavatele na uživatelské požadavky ✅
- B) Z uživatelských požadavků na byznysové požadavky zadavatele

*Slides 12, 16–17*

**3.11** Co znamená „5 W’s“ v requirements engineeringu?
- A) Pět fází procesu RE (Requirements Engineering): Who, What, When, Where a Why, které na sebe navazují
- B) What & Why (co a proč vznikne), Who (zadavatel a stakeholdeři), Where & When (omezení, termíny, standardy) ✅

*Slide 15*

**3.12** Co je po kontextu nejdůležitějším vstupem do specifikace uživatelských požadavků?
- A) Zadání a vymezení rozsahu (scope): čeho se specifikace týká a čeho ne ✅
- B) Odhad pracnosti a rozpočet (budget): z nich plyne, jak podrobná bude specifikace

*Slide 16*

**3.13** Jaký má být výstup requirements engineering?
- A) Strukturovaný model systému v UML (Unified Modeling Language), srozumitelný především vývojářům a architektům
- B) Uživatelsky srozumitelný dokument: funkční specifikace, katalog nefunkčních požadavků a často mockup (model obrazovek) ✅

*Slide 17*

**3.14** Jaké jsou fáze procesu RE (Requirements Engineering)?
- A) Elicitace, analýza, specifikace a verifikace/validace, doplněné o management požadavků ✅
- B) Plánování, odhad, prioritizace a schválení požadavků, doplněné o management požadavků

*Slides 18–19*

**3.15** Mohou se fáze procesu RE (Requirements Engineering) překrývat?
- A) Ano, mohou se překrývat a iterativně opakovat, jak se požadavky upřesňují ✅
- B) Ano, mohou se překrývat a dokončená fáze se pak uzavře, takže se neopakuje

*Slide 19*

**3.17** Jakou výzvu při elicitaci požadavků připomíná Johariho okno?
- A) Že u požadavků často platí „co stakeholder, to jiný názor“ a priority se liší
- B) Že „nevíme, že to nevíme“, což se často týká samozřejmých a nevídaných požadavků ✅

*Slide 20*

**3.18** Jaké otázky klást při elicitaci?
- A) Otevřené, protože nutí stakeholdera k přemýšlení, místo aby jen potvrzoval ✅
- B) Uzavřené, protože stakeholder odpoví jen ano či ne a nezabíhá jinam

*Slide 20*

**3.19** Co je technika „zrcadla“ při elicitaci?
- A) Zopakovat stakeholderovi vlastními slovy „tomu, co říkáte, rozumím takto…“ ✅
- B) Napodobovat stakeholdera a „mluvit jeho jazykem“, aby se uvolnil a mluvil

*Slide 20*

**3.20** Jaký je cíl a výstup analýzy požadavků?
- A) Ověřit, zda jsou stated requirements formálně i věcně správné; výstupem je specifikace odsouhlasená zadavatelem
- B) Dát stated requirements smysl a zjistit, co klient skutečně potřebuje; výstupem jsou strukturované real requirements ✅

*Slide 22*

**3.21** Jakým znázorněním se při analýze doporučuje modelovat procesy?
- A) Vývojovými diagramy procesů (flowcharts), ideálně v jednoduché modelovací notaci bez drah, aby je přečetl i laik
- B) Procesními mapami (workflows), ideálně swim lane diagramy v notaci BPMN (Business Process Model and Notation) ✅

*Slides 22, 25*

**3.22** Co je výsledkem dekompozice požadavků?
- A) Top-down struktura budoucí funkční specifikace, např. strom požadavků nebo mentální mapa ✅
- B) Seznam tříd, metod a tabulek k implementaci požadavků, např. diagram tříd nebo datový model

*Slides 22, 30*

**3.23** Jaká je výhoda a nevýhoda specifikace jako strukturovaného dokumentu (funkční specifikace)?
- A) Výhoda: exaktní a formalizovaný popis systému; nevýhoda: pro uživatele bývá suchý a nesrozumitelný
- B) Výhoda: uživatelé mu zpravidla dobře rozumí; nevýhoda: při větším rozsahu se špatně aktualizuje ✅

*Slide 33*

**3.24** Co je mockup?
- A) Prototyp se zjednodušenou logikou a zpravidla testovacími daty, ze kterého se postupně vyvine produkt
- B) Model budoucího systému: obrazovky, jejich tok a prokliky, bez funkcionalit a zpravidla bez dat ✅

*Slide 33*

**3.25** V jakém rodě se mají formulovat funkční požadavky?
- A) V činném, např. „Uživatel musí zadat heslo“ ✅
- B) V trpném, např. „Heslo musí být zadáno“

*Slide 34*

**3.26** Co znamená MoSCoW?
- A) Must have, Should have, Could have, Won’t have ✅
- B) Must have, Should have, Could have, Want to have

*Slide 34*

**3.27** Co musí obsahovat nefunkční požadavek?
- A) Metriku a měřitelná kritéria, např. „kratší než 30 s“ ✅
- B) Aktora a akci, např. „Uživatel zadá 8místné heslo“

*Slide 36*

**3.28** Jakou roli mají mít use cases ve specifikaci požadavků?
- A) Mají být základem specifikace; jsou exaktní, zadavatel jim zpravidla rozumí a ostatní popisy je doplňují
- B) Mají být součástí specifikace, ne jejím základem; zadavatel jim rozumí, ale bývají přeceňovány ✅

*Slide 38*

**3.29** Jaká je hlavní past nástrojů CASE (Computer-Aided Software Engineering) a UML (Unified Modeling Language) při specifikaci?
- A) Zachycují hlavně strukturu dat a ne chování systému, takže zadavatel nevidí, jak bude systém fungovat
- B) Svádějí k fragmentovanému pohledu bez hlubších souvislostí a zadavateli bývají suché a nesrozumitelné ✅

*Slide 38*

**3.30** Která vlastnost patří mezi doporučení IEEE pro specifikaci požadavků?
- A) Traceable: lze dohledat vazby k zdroji požadavku a k testům ✅
- B) Minimal: obsahuje nejnutnější požadavky bez jejich detailů

*Slide 40*

**3.31** Co platí o formě specifikace, kterou čtou zadavatel, analytik a vývojář?
- A) Vyjádření přizpůsobit publiku, nelpět na dogmatech a použít selský rozum (common sense) ✅
- B) Psát ji formálně v UML (Unified Modeling Language), aby byla jednoznačná

*Slides 41–43*

**3.32** Co je trasovatelnost požadavků (IEEE)?
- A) Míra, do jaké lze zjistit, kdo a kdy který požadavek v procesu RE (Requirements Engineering) změnil
- B) Míra, do jaké lze stanovit vztah mezi dvěma či více produkty procesu RE (Requirements Engineering) ✅

*Slide 44*

**3.33** Na jaké otázky pomáhá odpovědět trasovatelnost požadavků?
- A) Kdo požadavek naprogramoval a kdy ho nasadil, kolik hodin zabral a kolik chyb v něm našli všichni testeři
- B) Kdo požadavek zadal a proč, zda návrh pokrývá všechny požadavky, jaký dopad má změna a zda existují testy ✅

*Slide 44*

**3.34** Jaký je cíl verifikace a validace požadavků?
- A) Minimalizovat pravděpodobnost překvapení při vývoji a převzetí ✅
- B) Získat od zadavatele podpis, který schvaluje a uzamyká rozsah

*Slide 46*

**3.35** Co se při verifikaci a validaci zkoumá otázkou „Gold-plating?“
- A) Zda návrh i testy pokrývají požadavky se zlatou, tedy nejvyšší prioritou
- B) Zda požadavky popisují to, co je skutečně potřeba, a nepřidávají funkce navíc ✅

*Slide 46*

**3.36** Kdo vede workshop „Představení požadavků“ a jak se evidují připomínky stakeholderů?
- A) Vede ho sponzor projektu; připomínky k požadavkům se pak píšou do zápisu
- B) Vede ho autor požadavků; připomínky se vedou v tabulce, aby byly trasovatelné ✅

*Slide 47*

**3.37** Jak se v průběhu procesu RE (Requirements Engineering) mění možnost reagovat na změny?
- A) Zmenšuje se a nepřímo úměrně tomu roste potřeba formalizovat řízení změn ✅
- B) Zvětšuje se s přibývajícími informacemi a formální řízení změn ubývá

*Slides 48, 51*

**3.38** Lze proces specifikace požadavků odhadovat a plánovat?
- A) Ano, stejně přesně jako vývoj, protože rozsah typicky předem plyne z počtu požadavků
- B) Ano, ale do určité míry, protože rozsah typicky není jasný a staví se na předpokladech ✅

*Slide 48*

**3.39** Co je výsledkem plánování a odhadu v requirements engineering?
- A) Plán, odhad pracnosti a úplný seznam požadavků
- B) Plán, odhad pracnosti a jasně formulované předpoklady ✅

*Slides 49–50*

**3.40** Jak zacházet se změnami požadavků po schválení specifikace?
- A) Spravovat je podle procesu řízení změn projektu, nebo alespoň ve sdíleném spreadsheetu ✅
- B) Předávat je analytikovi, který rozhodne o jejich přijetí a rovnou upraví specifikaci

*Slide 51*

**3.41** Jaký přístup k analýze se doporučuje v agilní organizaci?
- A) Cílový stav dopředu neřešit a nechat ho postupně vzniknout z iterací a zpětné vazby
- B) Mít aspoň v hrubých obrysech jasný cílový stav a ostatní detaily upřesňovat postupně ✅

*Slide 53*

**3.42** Co platí o fixaci rozsahu u projektů?
- A) U projektů s pevnou cenou je méně důležitá, protože cena hlídá rozsah sama; neúspěch bývá z odhadů
- B) Je pro projekty zásadní a je nejčastější netriviální příčinou neúspěchu; i přes úsilí bývá šedá zóna ✅

*Slide 54*

**3.43** Proč má analytik přizpůsobit výrazové prostředky publiku?
- A) Protože sebedokonalejší analýza nemá cenu, pokud jí zadavatel nebo vývojář nerozumí ✅
- B) Protože zadavatelé bývají netechničtí a nejlépe jim vyhovují obrázky, schémata a mockupy místo textu

*Slide 55*

**3.45** Co znamená zkratka BRD u vstupů do specifikace požadavků?
- A) Business Requirements Document (dokument s byznysovými požadavky zadavatele) ✅
- B) Basic Requirements Diagram (diagram základních požadavků uživatelů)

*Slide 16 (též zkratka BRQ)*

**3.46** Co znamená zkratka SRS?
- A) System Reliability Standard (norma spolehlivosti systému)
- B) Software Requirements Specification (specifikace požadavků na software) ✅

*Slide 33 · doplněno: slide uvádí jen zkratku*

**3.47** Co znamená zkratka UML?
- A) Unified Modeling Language (jednotný jazyk pro modelování software) ✅
- B) Universal Markup Language (univerzální značkovací jazyk pro dokumenty)

*Slide 38 · doplněno: slide uvádí jen zkratku*

**3.48** Co znamená zkratka CASE v pojmu nástroje CASE?
- A) Computer-Aided Software Engineering (softwarové inženýrství podporované počítačem) ✅
- B) Computer-Assisted System Evaluation (počítačem podporované hodnocení kvality systému)

*Slides 33, 38 · doplněno: slide uvádí jen zkratku*

**3.49** Co znamená zkratka BPMN?
- A) Business Plan Management Notation (notace pro řízení obchodního plánu)
- B) Business Process Model and Notation (notace pro modelování obchodních procesů) ✅

*Slide 24 · doplněno: slide uvádí jen „BPMN 2.0“*

**3.50** Co znamená ER v pojmu ER diagram?
- A) Entity-Relationship (entita a vztah mezi entitami) ✅
- B) Event-Response (událost a reakce systému)

*Slide 27 · doplněno: slide uvádí „E-R diagram“ a „entitní modelování“*

**3.51** Co znamená AS-IS a TO-BE při zjišťování požadavků?
- A) AS-IS je požadavek přijatý tak, jak je, TO-BE požadavek, který se teprve má upřesnit
- B) AS-IS je stav, jak věc funguje dnes, TO-BE je stav, jak má fungovat po změně ✅

*Slide 20*

**3.52** Co je stakeholder?
- A) Kdokoli, koho projekt či systém ovlivňuje nebo kdo je může ovlivnit (např. zákazník, uživatel, investor, regulátor) ✅
- B) Kdokoli, kdo má o projektu rozhodovací pravomoc nebo ho financuje (např. sponzor, investor, vedení zadavatele)

*Slide 15 · doplněno: slide uvádí jen pojem*

**3.54** Čím se liší verifikace a validace požadavků?
- A) Verifikace ověřuje formální a technickou správnost (úplnost, slučitelnost, realizovatelnost), validace že požadavky odpovídají potřebám zákazníka ✅
- B) Verifikace ověřuje, že požadavky odpovídají potřebám zákazníka (spokojenost), validace formální a technickou správnost (úplnost, slučitelnost, realizovatelnost)

*Slide 46 · doplněno: slide uvádí verifikaci a validaci společně*

**3.55** Jakého druhu mohou být vymezující kritéria (conditions & constraints) v požadavku na IT systém?
- A) Kvantitativní, např. „do 3 sekund“; kvalitativní údaje patří do popisu akce
- B) Kvantitativní i kvalitativní, např. „do 3 sekund“ nebo „v novém okně“ ✅

*Slide 8*

**3.56** Které kategorie požadavků se rozlišují podle míry očekávání?
- A) Očekávané, neočekávané, vyslovené a nevyslovené
- B) Běžné, nevídané, samozřejmé a zbytečné ✅

*Slide 9*

**3.57** Ve které fázi procesu RE (Requirements Engineering) vznikají „real requirements“?
- A) Ve fázi specifikace, při sepsání požadavků do dokumentu
- B) Ve fázi analýzy, při zpracování zjištěných informací ✅

*Slide 22*

**3.58** Co je aktor v požadavku na IT systém?
- A) Člověk v určité roli, který akci provádí; systém ani událost aktorem nejsou
- B) Osoba, událost nebo věc, která akci provádí; aktorem tedy může být i systém ✅

*Slide 8*

**3.59** Co jsou vymezující kritéria požadavku?
- A) Podmínky a omezení, které upřesňují, jak nebo za jakých okolností se akce provede ✅
- B) Pravidla, podle kterých se rozhodne, zda požadavek ještě patří do rozsahu projektu

*Slide 8*

**3.60** Co jsou byznysové (business) požadavky?
- A) Požadavky na obchodní funkce, se kterými uživatelé v systému denně pracují
- B) Požadavky z pohledu zadavatele či organizace, formulované na nejvyšší úrovni ✅

*Slide 9*

**3.61** Co jsou uživatelské (user) požadavky?
- A) Požadavky vyjádřené z pohledu toho, kdo bude se systémem v budoucnu pracovat ✅
- B) Požadavky, které budoucí uživatelé sami sepíšou a v hotové podobě předají dodavateli

*Slide 9*

**3.62** Co jsou systémové požadavky?
- A) Požadavky na to, co má systém umět pro uživatele, např. vyhledávání a tisk
- B) Požadavky z pohledu technické realizace, např. návrh řešení a platforma ✅

*Slide 9*

**3.63** Co jsou funkční požadavky?
- A) Požadavky na to, co systém umí, tedy na akce, jejich podmínky a omezení ✅
- B) Požadavky na to, aby systém spolehlivě fungoval a neměl neplánované výpadky

*Slide 9*

**3.64** Co jsou nefunkční požadavky?
- A) Požadavky na organizaci dodávky, např. termíny, rozpočet a složení týmu
- B) Požadavky na vlastnosti systému, např. spolehlivost, výkon a použitelnost ✅

*Slide 9*

**3.65** Co je funkční specifikace?
- A) Strukturovaný dokument s diagramy, kterým se zdokumentují uživatelské požadavky ✅
- B) Technický dokument pro vývojáře, který popisuje funkce, třídy a rozhraní v kódu

*Slide 33*

**3.66** Co je use case (případ užití)?
- A) Konkrétní případ pro testování se vstupními daty a očekávanou reakcí systému
- B) Popis interakce aktora se systémem, kterou chce dosáhnout určitého cíle ✅

*Slides 22–23 · doplněno: slidy ukazují jen diagram*

**3.67** K čemu slouží MoSCoW?
- A) K určení priority požadavků podle toho, jak nutné je jejich splnění ✅
- B) K ověření, že jsou požadavky formulovány jednoznačně a bez chyb

*Slide 36*

**3.68** Co ve swim lane diagramu představují jednotlivé dráhy?
- A) Po sobě jdoucí fáze, kterými proces postupně prochází
- B) Role či aktéry, kteří dané kroky procesu provádějí ✅

*Slide 25 · doplněno: slide ukazuje jen diagram*

**3.69** Co je Johariho okno?
- A) Model čtyř oblastí podle toho, co o věci víme my a co o ní vědí ostatní ✅
- B) Matice čtyř skupin stakeholderů podle jejich vlivu na projekt a zájmu o něj

*Slide 20 · doplněno: slide uvádí jen název*

**3.70** Co jsou nástroje CASE?
- A) Nástroje pro správu testovacích případů a evidenci výsledků jednotlivých testů
- B) Nástroje pro modelování software na úrovni analýzy, návrhu a zčásti realizace ✅

*Slide 38*

**3.71** Co se v agilní analýze myslí „intelektuálním dluhem“?
- A) Dluh z toho, že se dodává dřív, než je aspoň v obrysech jasný cílový stav ✅
- B) Dluh z toho, že znalosti o systému zůstávají v hlavách a nikde nejsou zapsané

*Slides 53, 55 · doplněno: slidy pojem přímo nedefinují*

**3.72** Co je elicitace požadavků?
- A) Shromažďování informací o požadavcích, jehož výstupem jsou strukturované a ověřené požadavky (real requirements)
- B) Shromažďování informací o požadavcích, jehož výstupem jsou zatím nestrukturované informace (stated requirements) ✅

*Slide 20*

**3.73** Jaké vlastnosti má mít specifikace požadavků podle doporučení IEEE?
- A) Correct, unambiguous, complete, consistent, ranked, verifiable, modifiable a traceable ✅
- B) Correct, unambiguous, complete, concise, reusable, testable, minimal a approved

*Slide 40*

**3.74** Které vlastnosti specifikovaných požadavků se prověřují při jejich verifikaci a validaci?
- A) Věcná správnost, priorita, pracnost realizace, schválení zadavatelem a formální správnost
- B) Věcná správnost, proveditelnost, testovatelnost, trasovatelnost a formální správnost ✅

*Slide 46*

**3.75** Co je požadavek (requirement) v IT kontextu?
- A) Popis toho, co má být implementováno, tedy jak se má systém chovat nebo jakou vlastnost má mít ✅
- B) Popis toho, jak má být systém implementován, tedy zvolená technologie, platforma a návrh tříd

*Slide 7*

**3.76** Co je v požadavku na IT systém akce (capability)?
- A) Omezení, za jakých okolností se činnost provede, např. „do 2 sekund“ nebo „v novém okně“
- B) Sloveso popisující, co aktor dělá, např. „zobrazí“, „označí“ nebo „stiskne“ ✅

*Slide 8*

**3.77** Co je v requirements engineeringu kontext?
- A) Shrnutí toho, co je očekáváno, za jakých podmínek a s jakými omezeními ✅
- B) Seznam uživatelských rolí a jejich oprávnění, který se připojuje ke specifikaci

*Slide 15*

**3.78** K čemu slouží 5 W's v requirements engineeringu?
- A) K rozdělení požadavků na funkční a nefunkční, aby se snadno zařadily do kategorií
- B) K popisu kontextu: co má vzniknout a proč, kdo je zadavatel a jaká jsou omezení a termíny ✅

*Slide 15*

**3.79** Co je fáze specifikace v procesu RE?
- A) Zdokumentování real requirements tak, jak je v daném kontextu vyžadováno ✅
- B) Ověření, zda jsou specifikované požadavky věcně a formálně správné

*Slide 19*

**3.80** Co je fáze management požadavků v procesu RE?
- A) Jednorázová kontrola a schválení hotové specifikace před předáním týmu k návrhu
- B) Průběžná činnost: odhadování, plánování a řízení změn požadavků ✅

*Slide 19*

**3.81** Čím se liší stated requirements od real requirements?
- A) Stated jsou nestrukturované informace, jak zákazník problém vysvětlil; real jsou strukturované požadavky, které vzniknou analýzou ✅
- B) Stated jsou požadavky schválené zadavatelem k podpisu; real jsou požadavky, které tým navrhne sám při návrhu řešení

*Slides 20, 22*

**3.82** Co je profilování uživatelů (user profiling)?
- A) Měření, jak často jednotliví uživatelé systém používají, a řazení funkcí podle jejich využití
- B) Vymezení skupin (profilů, rolí) budoucích uživatelů podle toho, co dělají a co pro to potřebují ✅

*Slide 22*

**3.83** Co je entitní modelování (Entity-Relationship modelling)?
- A) Znázornění základních datových entit a jejich vazeb, např. v diagramu Entity-Relationship ✅
- B) Znázornění posloupnosti akcí jednotlivých skupin uživatelů a jejich logických vazeb

*Slide 22*

**3.84** Co znamená, že je požadavek podle IEEE jednoznačný (unambiguous)?
- A) Obsahuje významné požadavky, reakce na vstupy a definice použitých pojmů
- B) Lze z něj vyvodit jeden výklad, takže jej čtenáři chápou stejně ✅

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.85** Co znamená, že je specifikace podle IEEE úplná (complete)?
- A) Obsahuje všechny významné požadavky, reakce na vstupy a definice použitých pojmů ✅
- B) Všechny požadavky jsou seřazeny podle důležitosti a/nebo stability a jsou očíslované

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.86** Co znamená, že je specifikace podle IEEE konzistentní (consistent)?
- A) Lze z něj vyvodit jeden výklad, takže jej čtenáři chápou stejně
- B) Požadavky si navzájem neodporují, takže nevznikají vzájemné konflikty ✅

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.87** Co znamená, že je požadavek podle IEEE správný (correct)?
- A) Přesně odpovídá skutečně požadované funkci nebo potřebě ✅
- B) Lze jej ověřit inspekcí, analýzou, demonstrací nebo testem

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.88** Co znamená, že je požadavek podle IEEE ověřitelný (verifiable)?
- A) Struktura a styl umožňují změny provést snadno, úplně a konzistentně
- B) Lze jej ověřit inspekcí, analýzou, demonstrací nebo testem ✅

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.89** Co znamená, že je požadavek podle IEEE snadno měnitelný (modifiable)?
- A) Struktura a styl umožňují změny provést snadno, úplně a konzistentně ✅
- B) Lze jej dohledat k jeho zdroji a k navazujícím produktům, např. k testům

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.90** Co znamená, že je specifikace podle IEEE seřazená (ranked)?
- A) Požadavky jsou rozděleny do skupin podle fokusu, tedy byznysové, uživatelské a systémové
- B) Požadavky jsou seřazeny podle důležitosti a/nebo stability, takže je jasné, co řešit dřív ✅

*Slide 40 · doplněno: slide uvádí jen název vlastnosti*

**3.91** Co je běžný (normal) požadavek?
- A) Požadavek, který má být splněn přesně tak, jak byl specifikován, bez dalšího očekávání ✅
- B) Požadavek, jehož splnění se předpokládá, a jehož nesplnění je výrazně negativně vnímáno

*Slide 9*

**3.92** Co je nevídaný (exciting) požadavek?
- A) Požadavek, který má být splněn přesně tak, jak byl specifikován, bez dalšího očekávání
- B) Požadavek, ve jehož splnění se příliš nedoufá, ale jehož splnění je vnímáno výrazně pozitivně ✅

*Slide 9*

**3.93** Co je samozřejmý (expected) požadavek?
- A) Požadavek, jehož splnění se předpokládá, a jehož nesplnění je výrazně negativně vnímáno ✅
- B) Požadavek, ve jehož splnění se příliš nedoufá, ale jehož splnění je vnímáno výrazně pozitivně

*Slide 9*

**3.94** Co je zbytečný (indifferent) požadavek?
- A) Požadavek, který má být splněn přesně tak, jak byl specifikován, bez dalšího očekávání
- B) Požadavek, kterým se nemá smysl zabývat, protože neovlivní hodnotu systému ✅

*Slide 9*

---

## 04 Projektové řízení

Soubor: `přednášky/04_ProjectManagement.pdf`

**4.1** Jak definuje projekt metodika PRINCE2 (PRojects IN Controlled Environments)?
- A) Dočasné úsilí vynaložené na vytvoření unikátního produktu, služby nebo jiného měřitelného výsledku
- B) Dočasná organizace vytvořená za účelem dodání jednoho či více byznys produktů podle odsouhlaseného Business Case ✅

*Slide 4*

**4.2** Jaké jsou charakteristiky projektu (na rozdíl od procesu)?
- A) Mění se, je dočasný, unikátní a obsahuje velkou míru nejistoty ✅
- B) Je dočasný, unikátní a má od začátku pevně daný plán, rozsah i postup

*Slide 4*

**4.3** Co je specifické pro SW projekty?
- A) Mladý obor, v němž jsou zadání zpravidla přesná, protože software jde popsat formálně, ale chybí zkušení lidé
- B) Mladý a nestabilní obor, často nerealistická zadání vzhledem k termínům, nejasná vize a změny rozsahu ✅

*Slide 7*

**4.4** Která chyba patří mezi „10 nejsmrtelnějších chyb ve vývoji SW“ podle plakátu firmy Construx?
- A) Přehnaně optimistické harmonogramy a záměna odhadů s cíli ✅
- B) Nedostatečná dokumentace a střídání technologií

*Slide 8*

**4.5** Co musí PM (project manager) v každém okamžiku vědět?
- A) Co se na projektu aktuálně děje ✅
- B) Kdo co na projektu bude dělat do konce

*Slide 10*

**4.6** Které aspekty projektu se řídí (projektový trojúhelník)?
- A) Čas, náklady a rozsah, s kvalitou uprostřed; vždy jde o kompromis s riziky i benefity ✅
- B) Analýza, vývoj a testování s kvalitou uprostřed; vždy jde o jejich kompromis

*Slide 11*

**4.7** Co platí o PMI (Project Management Institute) a PMBOK (Project Management Body of Knowledge)?
- A) Je to spíše zkouška pro vedoucí projektů než sada standardů
- B) Je to spíše sada standardů než metodika řízení projektů ✅

*Slide 13*

**4.9** U jakého druhu projektu je hlavním měřítkem úspěchu nízká chybovost?
- A) U sondy na Mars nebo u life-critical systémů ✅
- B) U marketingové akce nebo termínu ze zákona

*Slide 18*

**4.10** Co musí každý PM (project manager) vědět o tom, kdy jeho projekt uspěje?
- A) Jak je úspěch právě jeho projektu definován (business case, termín, spokojenost klientů, nízká chybovost) ✅
- B) Že se úspěch u jeho i jiných projektů měří stejně (dodržený termín, rozpočet, dohodnutý rozsah, kvalita)

*Slide 18*

**4.11** Mezi kterými třemi úrovněmi řízení je nutné styl řízení rozlišovat?
- A) Mezi strategickou, taktickou a operativní ✅
- B) Mezi portfoliovou, programovou a projektovou

*Slide 20*

**4.12** Co platí o vynucování z pozice síly při řízení týmu?
- A) Funguje jen krátkodobě; nejhorší je pozice síly bez daných termínů
- B) Funguje jen krátkodobě; nejhorší je pozice síly bez přijmutí odpovědnosti ✅

*Slide 22*

**4.14** Co platí o projektovém plánu při řízení projektu?
- A) Plán typicky zastará velmi rychle, proto je potřeba prioritizovat, hlídat rizika a rychle reagovat ✅
- B) Plán typicky zastará velmi rychle, proto se vyplatí plánovat hrubě a rizika řešit, až nastanou

*Slide 24*

**4.15** Čím se projektové řízení primárně zabývá?
- A) Plánováním: tvorbou detailních harmonogramů a jejich pravidelnou aktualizací
- B) Komunikací: jasné informace nahoru i dolů a schopnost prodat myšlenku týmu i klientům ✅

*Slide 25*

**4.16** Co znamená „management by wandering around“?
- A) PM (project manager) obchází lidi a namátkově kontroluje, zda pracují na zadaných úkolech
- B) PM (project manager) se pohybuje mezi lidmi a průběžně s nimi neformálně komunikuje ✅

*Slide 25*

**4.17** Jak má PM (project manager) zacházet s informacemi?
- A) Používat je pro řízení, ne z pozice síly; otevřenost je lepší, ale vyžaduje cit ✅
- B) Používat je pro řízení, ne z pozice síly; lepší je ale informace dávkovat

*Slide 26*

**4.18** Jak má PM (project manager) plánovat?
- A) Podle požadavků zákazníka: tak podrobně a tak často aktualizovat, jak vyžaduje zadání nebo smlouva
- B) Podle poměru úsilí a přínosu: podrobnost a aktualizace, dokud jejich přínos převyšuje úsilí ✅

*Slide 27*

**4.19** Jak má PM (project manager) řešit konflikty?
- A) Udržet se v profesionální rovině a sám rozhodnout dřív, než spor vyroste
- B) Udržet se v profesionální rovině a pojmenovat věci pravými jmény ✅

*Slide 29*

**4.20** Co chce nadřízený slyšet, když na projektu vznikne problém?
- A) Návrhy, jak problém řešit, nejen informaci, že nastal, aby nadřízený mohl rozhodnout ✅
- B) Rozbor příčin, nejen informaci, že problém nastal, aby nadřízený mohl navrhnout řešení

*Slide 30*

**4.21** Co je „SMTP management“?
- A) PM (project manager), který jen přeposílá e-maily mezi týmem a zákazníkem ✅
- B) PM (project manager), který ke každému kroku týmu vyžaduje formální e-mailový protokol

*Slides 33–34*

**4.22** Co je „SEP management“?
- A) „Software Engineering Process“: PM (project manager) lpí na procesu
- B) „Someone else’s problem“: PM (project manager) přehazuje problémy na jiné ✅

*Slides 33–34*

**4.23** Co patří k základní práci projektového manažera?
- A) Řídit své lidi, držet původní plán, mít jasno v termínech, závazcích, zdrojích a rizicích a reportovat nahoru, dolů dávat úkoly
- B) Starat se o své lidi, mít aktuální plán, mít jasno v termínech, závazcích, zdrojích a rizicích a jasně reportovat dolů i nahoru ✅

*Slide 36*

**4.24** Jak postupovat při eskalaci problému?
- A) Najít člověka, kterého problém trápí a zajímá a který ho může ovlivnit ✅
- B) Předat problém nadřízenému, kterého určuje organizační struktura

*Slide 40*

**4.25** Co patří k efektivní schůzce?
- A) Agenda a cíle v pozvánce, moderování, dodržení času a vždy zápis ✅
- B) Agenda v pozvánce, volná diskuse, probrání všech bodů a vždy zápis

*Slide 41*

**4.26** Jaký je vztah plánu projektu a harmonogramu?
- A) Plán je širší: vedle harmonogramu obsahuje výkazy práce, hlášené chyby, reporty a zápisy ze schůzek
- B) Plán je širší: vedle harmonogramu obsahuje rozpad práce, odhady, předpoklady, zdroje, milníky a nabídku ✅

*Slide 45*

**4.27** Na jak velké úkoly se při tvorbě WBS (Work Breakdown Structure) typicky rozkládá práce v plánu projektu?
- A) Na menší úkoly po 1–5 MD (man-day), které lze dobře sledovat ✅
- B) Na velké celky po 20–40 MD (man-day), aby plán nebyl příliš rozdrobený

*Slide 45*

**4.28** Co se sleduje vykazováním práce?
- A) Pracovní doba lidí a práce přesčas jako podklad pro mzdy
- B) Odvedená práce, zbývající práce a komentáře k jejím výkyvům ✅

*Slide 45*

**4.30** Co musí PM (project manager) zvládnout, aby stíhal všechny své povinnosti?
- A) Práci s nástroji pro řízení projektů, aby šel každý plán rychle měnit
- B) Organizaci vlastního času; každý má své limity a hrozí riziko vyhoření ✅

*Slide 51*

**4.31** Co znamená zkratka PMBOK?
- A) Project Management Body of Knowledge (soubor znalostí a standardů projektového řízení) ✅
- B) Project Management Business Optimization Kit (sada nástrojů pro optimalizaci projektů)

*Slide 13 · doplněno: slide uvádí jen zkratku*

**4.32** Co znamená zkratka PMI?
- A) Project Management Index (ukazatel, který měří úspěšnost řízení projektů v organizaci)
- B) Project Management Institute (instituce, která vydává soubor standardů projektového řízení) ✅

*Slide 13 · doplněno: slide uvádí jen zkratku*

**4.33** Co znamená zkratka PRINCE2?
- A) PRojects IN Controlled Environments (projekty v řízeném prostředí) ✅
- B) PRoject Resources and INtegrated Cost Estimation (zdroje a náklady)

*Slides 14–15 · doplněno: slide uvádí jen zkratku*

**4.34** Co znamená zkratka SAFe?
- A) Standard Agile Framework (standardizovaný agilní rámec)
- B) Scaled Agile Framework (framework pro škálování agilního vývoje) ✅

*Slide 16*

**4.35** Co znamená zkratka ROI?
- A) Rate Of Improvement (míra zlepšení procesu)
- B) Return On Investment (návratnost investice) ✅

*Slide 18 · doplněno: slide uvádí jen zkratku*

**4.36** Co je „NMF management“ jako způsob, jak nebýt dobrým PM (project manager)?
- A) „Not my fault“ / „someone else’s fault“: PM svádí chyby na jiné ✅
- B) „Not my function“ / „someone else’s function“: PM odmítá práci mimo svou roli

*Slides 33–34*

**4.37** Co je „MSOD management“ jako způsob, jak nebýt dobrým PM (project manager)?
- A) „Meetings, scheduling, ongoing delegation“: PM jen plánuje schůzky k projektu a deleguje
- B) „Microsoft Office driven“: PM řídí projekt jen tabulkami a dokumenty z MS Office ✅

*Slides 33–34*

**4.38** Co je „IYB management“ jako způsob, jak nebýt dobrým PM (project manager)?
- A) „I am your boss“: PM spoléhá hlavně na svou pozici nadřízeného ✅
- B) „I am your buddy“: PM se snaží být hlavně kamarád týmu

*Slides 33–34*

**4.39** Co je „ICDM management“ jako způsob, jak nebýt dobrým PM (project manager)?
- A) „I can delegate most“: PM deleguje téměř všechno na tým
- B) „I cannot decide myself“: PM sám nerozhoduje a vše posouvá výš ✅

*Slides 33–34*

**4.40** Co je „WSD management“ jako způsob, jak nebýt dobrým PM (project manager)?
- A) „Workshop driven“: PM řeší všechno svoláváním workshopů ✅
- B) „Weekly status driven“: PM řídí projekt jen týdenními statusy

*Slides 33–34*

**4.41** Jak metodika PRINCE2 (PRojects IN Controlled Environments) člení řízení projektu?
- A) Na deset znalostních oblastí projektu (např. rozsah, čas a rizika), jejichž řízení běží souběžně
- B) Na navazující procesy (např. zahájení, řízení etapy, dodávka produktu a uzavření projektu) ✅

*Slide 15 · doplněno: slide ukazuje jen diagram procesního modelu*

**4.42** Co se podle principu 4D dělá s úkolem, který je urgentní, ale málo důležitý?
- A) Delegate: předá se někomu jinému ✅
- B) Delete: vypustí se ze seznamu úkolů

*Slide 23*

**4.43** K čemu slouží skill–will matice?
- A) K volbě způsobu vedení a rozvoje člověka podle toho, co umí a o co má zájem ✅
- B) K rozdělení úkolů v plánu projektu podle toho, kdo co umí a o co má zájem

*Slide 49 · doplněno: slide uvádí jen název matice u profesního rozvoje*

**4.44** Co je princip 4D v práci projektového manažera?
- A) Třídění úkolů podle důležitosti a urgence na Do, Delay, Delegate a Delete ✅
- B) Postup dodávky ve čtyřech navazujících krocích Define, Design, Develop a Deploy

*Slide 23*

**4.45** Co je Business Case projektu?
- A) Popis obchodní situace zákazníka, ze které vzešlo jeho zadání projektu
- B) Zdůvodnění projektu porovnáním očekávaných přínosů s náklady a riziky ✅

*Slide 18 · doplněno: slide Business Case jen zmiňuje*

**4.46** Které chyby z plakátu Construx „10 nejsmrtelnějších chyb ve vývoji SW“ se týkají očekávání, plánování a rizik?
- A) Nereálná očekávání, zbožná přání, opuštění plánování pod tlakem a nedostatečné řízení rizik ✅
- B) Nereálná očekávání, přehnaně detailní plánování, odkládání rozhodnutí a přeceňování rizik

*Slide 8*

**4.47** Které chyby z plakátu Construx „10 nejsmrtelnějších chyb ve vývoji SW“ se týkají rozsahu, pracovních podmínek a kvality?
- A) Pozlacování rozsahu (gold plating), časté střídání lidí v týmu, chybějící školení a nízká kvalita nástrojů
- B) Bobtnání rozsahu (feature creep), přílišný multitasking, hlučné přeplněné kanceláře a šizení kvality ✅

*Slide 8*

**4.48** Čím se zabývá strategická úroveň řízení?
- A) Dlouhodobými cíli a směrem organizace, rozhodnutími s dopadem na roky dopředu ✅
- B) Denním přidělováním úkolů členům týmu a kontrolou jejich plnění

*Slide 20 · doplněno: slide uvádí jen názvy úrovní*

**4.49** Čím se zabývá taktická úroveň řízení?
- A) Stanovováním dlouhodobé vize a směru, na který navazují všechny plány
- B) Převodem strategických cílů do střednědobých plánů a programů a přidělením zdrojů ✅

*Slide 20 · doplněno: slide uvádí jen názvy úrovní*

**4.50** Čím se zabývá operativní úroveň řízení?
- A) Každodenním řízením práce týmu: přidělováním úkolů, kontrolou plnění a řešením překážek ✅
- B) Stanovováním směru organizace a rozhodováním o investicích na roky dopředu

*Slide 20 · doplněno: slide uvádí jen názvy úrovní*

**4.51** Co se podle principu 4D dělá s úkolem, který je důležitý i urgentní?
- A) Udělá se ihned a osobně, protože je důležitý a urgentní ✅
- B) Předá se jinému člověku, protože je urgentní, ale nemusí ho dělat PM

*Slide 23 · doplněno: slide ukazuje jen matici a názvy kvadrantů*

**4.52** Co se podle principu 4D dělá s úkolem, který je důležitý, ale není urgentní?
- A) Smaže se ze seznamu úkolů, protože není urgentní a netřeba ho dělat
- B) Odloží se na pozdější termín, kdy se mu dá věnovat čas a pozornost ✅

*Slide 23 · doplněno: slide ukazuje jen matici a názvy kvadrantů*

**4.53** Co je Critical Path Method (CPM)?
- A) Sekvenční metoda, která z návazností úkolů určí nejdelší cestu projektem a tím jeho minimální délku ✅
- B) Agilní metoda, která řídí práci v krátkých iteracích a průběžně upravuje rozsah

*Slide 13 · doplněno: slide uvádí jen název*

**4.54** Co je Critical Chain Project Management (CCPM)?
- A) Metoda, která z návazností úkolů určí nejdelší cestu projektem bez ohledu na dostupné zdroje
- B) Metoda, která zohledňuje omezené zdroje a místo rezerv u úkolů používá společnou rezervu projektu ✅

*Slide 13 · doplněno: slide uvádí jen název*

**4.55** Co je Kanban?
- A) Agilní metoda, která vizualizuje tok úkolů na tabuli a omezuje množství rozpracované práce ✅
- B) Agilní metoda s pevnými iteracemi, na jejichž konci vzniká přírůstek produktu

*Slide 13 · doplněno: slide uvádí jen název*

**4.56** Co je Extreme Programming (XP)?
- A) Agilní metodika zaměřená na řízení vývoje ve velkých organizacích s mnoha týmy
- B) Agilní metodika zaměřená na inženýrské praktiky, např. párové programování a časté testování ✅

*Slide 13 · doplněno: slide uvádí jen název*

**4.57** Co je Lean?
- A) Přístup, který odstraňuje plýtvání a soustředí se na hodnotu pro zákazníka ✅
- B) Přístup, který snižuje variabilitu a chybovost procesu pomocí statistických metod

*Slide 14 · doplněno: slide uvádí jen název*

**4.58** Co je Six Sigma?
- A) Přístup, který odstraňuje plýtvání a soustředí se na hodnotu pro zákazníka
- B) Přístup, který snižuje variabilitu a chybovost procesu pomocí statistických metod ✅

*Slide 14 · doplněno: slide uvádí jen název*

**4.59** Co je SAFe (Scaled Agile Framework)?
- A) Rámec pro škálování agilního vývoje na mnoho týmů v celé organizaci ✅
- B) Metodika pro řízení projektů v řízeném prostředí, členěná do navazujících procesů

*Slide 16 · doplněno: slide ukazuje jen stručnou charakteristiku*

**4.60** Co se podle principu 4D dělá s úkolem, který není důležitý ani urgentní?
- A) Odloží se na pozdější termín, kdy se mu dá věnovat čas a pozornost
- B) Vypustí se ze seznamu úkolů, protože není důležitý ani urgentní ✅

*Slide 23 · doplněno: slide ukazuje jen matici a názvy kvadrantů*

**4.61** Co je earned value?
- A) Hodnota skutečně odvedené práce k danému okamžiku, vyjádřená v plánované ceně nebo pracnosti ✅
- B) Skutečné náklady vynaložené na projekt k danému okamžiku

*Slide 45 · doplněno: slide uvádí jen název*

**4.62** Co je WBS (Work Breakdown Structure)?
- A) Harmonogram projektu, který ukazuje návaznosti úkolů a nejdelší cestu projektem
- B) Hierarchický rozpad práce projektu na menší úkoly, ze kterých se odvozuje plán ✅

*Slides 45, 49 · doplněno: slidy ukazují jen název a ilustraci*

**4.63** Jak má být PM (project manager) kompetentní v oblasti projektového řízení a řízené domény?
- A) Musí zvládat nástroje projektového řízení a rozumět řízené doméně, aniž by se pouštěl do technických detailů ✅
- B) Stačí mu zvládat nástroje projektového řízení, protože řízené doméně rozumí tým a technické detaily řeší on

*Slide 29*

**4.64** Co je coaching?
- A) Předávání vlastních zkušeností a hotových rad zkušenějším kolegou
- B) Vedení člověka k tomu, aby sám našel řešení a rozvinul své schopnosti ✅

*Slide 51 · doplněno: slide uvádí jen název*

**4.65** Co je mentoring?
- A) Předávání zkušeností zkušenějším kolegou, který radí a sdílí vlastní zkušenosti ✅
- B) Vedení člověka k tomu, aby sám našel řešení, bez hotových rad

*Slide 51 · doplněno: slide uvádí jen název*

---

## 05 Architektura a design

Soubor: `přednášky/05_ArchitectureDesign.pdf`

**5.1** Čím se zabývá business (process) architecture?
- A) Obchodní strategií, řízením, organizací a obchodními procesy ✅
- B) Obchodními aplikacemi, které podporují obchodní procesy

*Slide 2*

**5.2** Čím se zabývá information architecture?
- A) Informačními systémy a jejich propojením, např. rozhraními, výměnou zpráv a integrací
- B) Organizací a správou dat, např. referenčními daty, jejich analýzou a datovým skladem ✅

*Slide 2*

**5.3** Čím se liší softwarová architektura od designu?
- A) Architektura (strategický design) realizuje nefunkční požadavky, design (taktický) funkční požadavky ✅
- B) Architektura (strategický design) realizuje funkční požadavky, design (taktický) nefunkční požadavky

*Slide 3*

**5.4** Co patří do taktického designu?
- A) Programovací paradigmata, styly, principy a standardy
- B) Vzory, programovací idiomy a postupy refaktoringu ✅

*Slide 3*

**5.5** Kdo je autorem výroku „Architecture is about the important stuff. Whatever that is…“?
- A) Martin Fowler, autor článku Who needs an Architect? ✅
- B) Melvin Conway, autor zákona o architektuře systémů

*Slide 3*

**5.6** Komu slouží Process view v modelu 4+1 a co řeší?
- A) Systémovým inženýrům; řeší topologii a komunikaci
- B) Integrátorům; řeší výkon a škálovatelnost ✅

*Slide 5*

**5.7** Co je „+1“ v modelu 4+1?
- A) Scénáře, které propojují čtyři pohledy ✅
- B) Datový pohled na model uložených dat

*Slide 5*

**5.8** Co říká Conwayův zákon?
- A) Organizace navrhují systémy, které odrážejí jejich vlastní komunikační strukturu ✅
- B) Složitý fungující systém se vyvinul z jednoduchého fungujícího systému

*Slide 7*

**5.9** Co říká Gallův zákon?
- A) Fungující složitý systém se vyvinul z jednoduchého fungujícího; od nuly navržený nefunguje ✅
- B) Přidání lidí do zpožděného projektu ho ještě více zpozdí, protože roste režie komunikace

*Slide 8*

**5.10** Proč je potřeba enterprise architektura?
- A) Velké společnosti mají stovky vývojářů a bez ní nesjednotí styl kódu
- B) Velké společnosti mají tisíce aplikací a bez ní je těžké udržet pořádek ✅

*Slide 9*

**5.11** Jaké vrstvy má ArchiMate?
- A) Prezentační, aplikační a datovou vrstvu
- B) Business, aplikační a technologickou vrstvu ✅

*Slide 9*

**5.12** Jaké vrstvy má typická logická struktura vícevrstvé aplikace?
- A) Prezentační, aplikační a datovou vrstvu, průřezově doplněné o bezpečnost, sledování a komunikaci ✅
- B) Business, aplikační a technologickou vrstvu, doplněné produkty a službami zákazníkům

*Slide 14*

**5.13** Co zachycuje fyzická struktura (deployment diagram) systému, např. PaySec?
- A) Rozdělení kódu do souborů, balíčků a knihoven (frontend, backend, backoffice, reporting) a závislosti mezi nimi
- B) Rozmístění komponent na servery (frontend, aplikační, databázový, backoffice, reporting) a komunikaci mezi nimi ✅

*Slides 15–20*

**5.14** Jaký je doporučený postup návrhu: čím začít a kdy skončit?
- A) Napsat implementaci; je-li příliš složitá, přidat další vrstvu abstrakce a pokračovat
- B) Definovat kontrakt; je-li jasné, jak ho naplnit, je hotovo, jinak dekomponovat na jednodušší úkoly ✅

*Slide 26*

**5.15** Jakou soudržnost a provázanost modulů chceme?
- A) Vysokou soudržnost (high cohesion) a volnou provázanost (loose coupling) ✅
- B) Vysokou soudržnost (high cohesion) a těsnou provázanost (tight coupling)

*Slide 27*

**5.16** Je lepší rozdělit metody ověřHeslo, vytvořUživatele, tiskniFakturu a tiskniObjednávku do tříd Service1 (ověřHeslo + tiskniFakturu) a Service2 (vytvořUživatele + tiskniObjednávku), nebo do tříd UserService (ověřHeslo + vytvořUživatele) a PrintService (tiskniFakturu + tiskniObjednávku)?
- A) První: metody v každé třídě pokrývají víc oblastí (širší záběr), takže třídy jsou univerzálnější
- B) Druhé: metody ve třídě věcně souvisí (vysoká soudržnost) a každá třída závisí jen na jedné další třídě ✅

*Slides 28–29*

**5.17** Co je výhodou volné provázanosti (loose coupling)?
- A) Snazší dohledání, kdo koho volá, méně rozhraní, kratší kód a přímější tok řízení
- B) Odolnost vůči změnám okolí, snazší pochopení, znovupoužitelnost a testovatelnost ✅

*Slide 30*

**5.18** Co je skrytá vazba, na kterou je třeba si dát pozor?
- A) Časová vazba: metoda musí být volána až po jiné metodě, což plyne jen z komentáře ✅
- B) Vazba přes rozhraní: třída volá implementaci, kterou ve svém kódu vůbec nevidí

*Slide 30*

**5.19** Co je cílem zapouzdření (encapsulation)?
- A) Znemožnit okolí záviset na implementačních detailech a chránit vnitřní stav před vnějšími zásahy ✅
- B) Seskupit související třídy do jednoho balíčku, aby se snadno přenášely mezi projekty

*Slide 31*

**5.20** Co je ultimátní podobou zapouzdření?
- A) Gettery a settery (accessors), které hlídají veškerý přístup ke stavu
- B) Rozhraní (interface), ve kterém implementační detaily vůbec nejsou ✅

*Slide 31*

**5.21** Jak je v moderním návrhu hodnocena dědičnost implementace?
- A) Jako vhodná; platí „prefer inheritance over composition“
- B) Jako nevhodná; platí „prefer composition over inheritance“ ✅

*Slide 32*

**5.22** Třída java.sql.Timestamp dědí od java.util.Date a její metoda equals není vůči Date symetrická. Co tento příklad ilustruje?
- A) Problém dědičnosti implementace: Timestamp nelze obecně brát jako instanci Date ✅
- B) Problém diamantové dědičnosti: Timestamp dědí z více tříd, takže equals je nejednoznačná

*Slide 32*

**5.23** Co je technický dluh?
- A) Volba snadného řešení místo koncepčního, za kterou se v budoucnu platí pracností ✅
- B) Souhrn známých, zatím neopravených chyb v produktu, které čekají v backlogu na vývojáře

*Slide 33*

**5.24** Co nástroje měřící technický dluh v kódu (např. SonarQube) nezahrnují?
- A) Duplicity a chybějící testy
- B) Špatná architektonická rozhodnutí ✅

*Slide 33*

**5.25** Do kterého kvadrantu technického dluhu (Fowler) patří postoj „We must ship now and deal with consequences“?
- A) Lehkovážný a úmyslný (reckless, deliberate)
- B) Rozumný a úmyslný (prudent, deliberate) ✅

*Slide 35*

**5.26** Co charakterizuje kvadrant technického dluhu prudent + inadvertent?
- A) Typický projev zkušeností získaných až při realizaci projektu ✅
- B) Dluh ze změny zadání po dodání, kterou tým nemohl předvídat

*Slide 35*

**5.27** Na co je třeba dát pozor u návrhových vzorů?
- A) Na jejich pozdní zavedení: vzory se mají zvolit už v návrhu, protože refaktoring k nim se nevyplatí
- B) Na počáteční nadšení a nadbytečné užívání: přibývá indirection, úrovní abstrakce a složitosti ✅

*Slide 36*

**5.29** Co je typický symptom porušení SRP (Single Responsibility Principle)?
- A) Inline komentáře typu „// krok 2: teď uděláme …“ uvnitř jedné metody ✅
- B) Mnoho drobných tříd typu „Name2Utils“, které mají jedinou metodu

*Slide 39*

**5.30** Co vystihuje teorie rozbitých oken (Broken Windows) ve vývoji SW?
- A) Jedna chyba v kódu vyvolá řetěz dalších selhání („padá to jak domino“)
- B) Zanedbaný kód svádí k dalšímu zanedbávání („stejně už je to zprasený“) ✅

*Slides 40–41*

**5.31** Co říká princip Fail Fast?
- A) Při chybě selhat co nejdříve; čím dřív program skončí, tím méně výkonu zbytečně spotřebuje
- B) Při chybě selhat co nejdříve; čím dřív se chyba zachytí, tím víc informací lze poskytnout ✅

*Slide 42*

**5.32** Kdy je nejhorší na chybu přijít?
- A) Až po databázovém commitu, kdy už jsou chybná data uložena ✅
- B) Za běhu před commitem, kdy výjimka vyvolá rollback celé transakce

*Slide 42*

**5.33** Co znamenají zkratky YAGNI, KISS a POGE?
- A) You Ain’t Gonna Need It, Keep It Simple Stupid a Principle of Good Enough ✅
- B) You Ain’t Gonna Need It, Keep It Simple Stupid a Plan Of Good Estimation

*Slide 43*

**5.34** Co platí o self-documenting code?
- A) Čitelný kód nahrazuje dokumentaci i komentáře, které by stejně zastarávaly
- B) Neznamená absenci dokumentace; čitelný kód nenahradí koncepční dokumentaci ✅

*Slide 44*

**5.35** Kdy je metoda nebo funkce příliš dlouhá?
- A) Když má víc než deset řádků
- B) Když se celá nevejde na obrazovku ✅

*Slide 45*

**5.36** Co se doporučuje u vlastní implementace cache, transakcí nebo zámků?
- A) Nedělat to a raději použít existující ověřené řešení ✅
- B) Začít jednoduchou verzí a rozšiřovat ji až podle potřeby

*Slide 46*

**5.37** Co nelze do kódu přidat dodatečně?
- A) Bezpečnost a thread-safety, které je nutné navrhnout od začátku ✅
- B) Optimalizaci výkonu a logování, které je nutné navrhnout předem

*Slide 46*

**5.38** V kódu `if (typ == ZALOZENI_SMLOUVY) { zalozSmlouvu(); } else { zrusSmlouvu(); }` není ošetřen žádný jiný typ žádosti. Proč jde o „programming by coincidence“?
- A) Podmínka funguje jen náhodou, protože typy žádostí ošetřuje if místo polymorfismu; patří sem vzor Strategy
- B) Else větev mlčky předpokládá jen dva typy žádosti; správně se má ošetřit každý typ a pro neznámý vyhodit výjimku ✅

*Slides 48–51*

**5.39** Proč je řádek `entity.id = new EntityId(this.allEntities.size())` chyba?
- A) Volání size() musí projít všechny entity v kolekci, takže se ID generuje příliš dlouho
- B) Po odebrání entity se velikost kolekce sníží a může vzniknout duplicitní ID; fungovalo to jen náhodou ✅

*Slide 54 · doplněno: slide ukazuje jen kód*

**5.40** V jakém pořadí čte uživatel vaši metodu?
- A) Jméno metody, typy a jména parametrů, Javadoc a až nakonec kód ✅
- B) Javadoc, jméno metody, typy a jména parametrů a až nakonec kód

*Slide 56*

**5.41** Co může znamenat, že se vám nedaří vymyslet vhodný název metody?
- A) Špatný návrh: metoda dělá víc věcí, nebo nemáte jasno, co má dělat ✅
- B) Že je potřeba název prodloužit, aby popsal jednotlivé kroky metody

*Slide 63*

**5.42** Co říká pravidlo „One Word per Concept“?
- A) Koncept z domény má mít v celém kódu vlastní třídu pojmenovanou jediným slovem, např. Order nebo User
- B) Pro jeden koncept používat v celém kódu jedno slovo, ne střídat fetch, retrieve, get, read a find ✅

*Slide 65*

**5.44** Proč nejsou vhodné parametry typu boolean?
- A) Zabírají v paměti víc místa než enum a zpomalují volání, např. `newTable(name, db, true)`
- B) Při volání není zřejmé, co `true` znamená; čitelnější je enum, např. `TableType.GLOBAL_TEMPORARY` ✅

*Slide 68*

**5.46** Co znamená zkratka MDM v oblasti information architecture?
- A) Master Document Management (správa závazných verzí dokumentů organizace)
- B) Master Data Management (správa referenčních dat organizace) ✅

*Slide 2 · doplněno: slide uvádí jen zkratku*

**5.47** Co znamená zkratka BI v oblasti information architecture?
- A) Business Intelligence (analýza obchodních dat pro rozhodování) ✅
- B) Business Integration (propojení obchodních aplikací)

*Slide 2 · doplněno: slide uvádí jen zkratku*

**5.48** Co znamená zkratka DWH v oblasti information architecture?
- A) Data Workflow Hub (centrální rozhraní pro datové toky)
- B) Data Warehouse (datový sklad pro analytická data) ✅

*Slide 2 · doplněno: slide uvádí jen zkratku*

**5.49** Co znamená zkratka OOP?
- A) Object-Oriented Programming (objektově orientované programování) ✅
- B) Optimized Object Processing (optimalizované zpracování objektů v paměti)

*Slide 32 · doplněno: slide uvádí jen zkratku*

**5.50** Co je „GoF“ v souvislosti s návrhovými vzory?
- A) Group of Frameworks (sada frameworků a knihoven s hotovými návrhovými vzory)
- B) Gang of Four (čtyři autoři knihy s katalogem základních návrhových vzorů) ✅

*Slide 36 · doplněno: slide uvádí jen „GOF“*

**5.51** Co znamená zkratka DRY?
- A) Don't Repeat Yourself (neopakuj se) ✅
- B) Develop Rapidly, Yield (dodávej)

*Slide 38*

**5.52** Co znamená zkratka SRP?
- A) Single Resource Policy (každý zdroj má právě jednu politiku přístupu)
- B) Single Responsibility Principle (každý celek dělá jen jednu věc) ✅

*Slide 39*

**5.53** Co je návrhový vzor (design pattern)?
- A) Vzorová ukázka kódu pro běžnou úlohu, kterou vývojář zkopíruje do svého návrhu a upraví podle potřeby (např. z dokumentace knihovny)
- B) Znovupoužitelné řešení opakujícího se problému v návrhu, které slouží jako společný jazyk vývojářů (např. vzory z knihy Gang of Four) ✅

*Slide 36*

**5.54** Kdy dva stejně vypadající úseky kódu neporušují princip DRY (Don't Repeat Yourself)?
- A) Když leží v různých třídách nebo modulech, které na sobě navzájem nezávisejí
- B) Když vyjadřují dvě různá pravidla, která se mohou měnit nezávisle na sobě ✅

*Slide 38 · doplněno: slide ukazuje jen příklad s opakovaným řetězcem*

**5.55** Proč je „stringly typed“ kód problém?
- A) Špatný formát ani záměnu hodnot nezachytí kompilátor a projeví se až za běhu ✅
- B) Řetězce zabírají hodně paměti a jejich zpracování znatelně zpomaluje celý program

*Slide 66 · doplněno: slide dopad výslovně neuvádí*

**5.56** Jaké riziko přináší Primitive Obsession?
- A) Vzniká mnoho drobných objektů, které zatěžují paměť a zpomalují běh celého programu
- B) Kontroly a pravidla hodnot se rozptýlí po kódu a opakují se na více místech ✅

*Slides 69–72 · doplněno: slidy riziko výslovně neuvádějí*

**5.57** Co je enterprise architektura?
- A) Architektura celé organizace: její cíle, procesy k jejich dosažení a technologie, které je podporují ✅
- B) Architektura velké podnikové aplikace: její vrstvy, komponenty a jejich rozmístění na jednotlivé servery

*Slide 9*

**5.58** Co je ArchiMate?
- A) Nástroj, který ze zdrojového kódu aplikace sám generuje diagramy její architektury
- B) Jazyk pro modelování enterprise architektury, který ji zachycuje ve více vrstvách ✅

*Slide 9 · doplněno: slide uvádí jen vrstvy*

**5.59** Co je model 4+1?
- A) Popis architektury čtyřmi pohledy pro různé čtenáře, které propojují scénáře ✅
- B) Popis architektury čtyřmi vrstvami aplikace, které doplňuje vrstva společných služeb

*Slide 5*

**5.60** Komu slouží logical view v modelu 4+1 a co řeší?
- A) Programátorům; řeší správu softwaru
- B) Koncovým uživatelům; řeší funkcionalitu ✅

*Slide 5*

**5.61** Co je soudržnost (cohesion) modulu?
- A) Míra, do jaké spolu věci uvnitř jednoho modulu věcně souvisejí ✅
- B) Míra, do jaké modul drží s ostatními pohromadě přes volání a sdílená data

*Slide 28 · doplněno: slide obsahuje jen obrázek*

**5.62** Co je provázanost (coupling) modulu?
- A) Míra, do jaké jsou metody a data uvnitř modulu mezi sebou propojené
- B) Míra, do jaké modul závisí na svém okolí, tedy na jiných modulech ✅

*Slide 30*

**5.63** Co je kontrakt třídy nebo metody v návrhu software?
- A) To, co smí okolí od třídy či metody očekávat a co samo musí splnit, bez ohledu na implementaci ✅
- B) Dohoda vývojářů o tom, kdo třídu či metodu naprogramuje, bude ji udržovat a kdo ji smí měnit

*Slides 23–26 · doplněno: slidy ukazují jen kód a postup návrhu*

**5.64** Co je rozhraní (interface) v objektovém návrhu?
- A) Vrstva aplikace s obrazovkami a prvky, přes které ji ovládá uživatel nebo správce
- B) Popis kontraktu, tedy toho, co lze volat, oddělený od implementačních detailů ✅

*Slide 31*

**5.65** Co je refaktoring?
- A) Úprava vnitřní struktury kódu, která nemění jeho vnější chování ✅
- B) Přepsání částí kódu, které opraví chyby a doplní chybějící funkce

*Slide 3 · doplněno: slide uvádí jen název*

**5.66** Co je programovací idiom?
- A) Obecné řešení opakujícího se problému v návrhu tříd, nezávislé na jazyce
- B) Ustálený způsob, jak v konkrétním jazyce zapsat drobnou častou úlohu ✅

*Slide 3 · doplněno: slide uvádí jen název*

**5.67** Co je architektonický styl?
- A) Obecný způsob uspořádání celého systému, např. do vrstev nebo mikroslužeb ✅
- B) Soubor pravidel pro zápis celého kódu, např. pro odsazování a pojmenování

*Slide 3 · doplněno: slide uvádí jen název*

**5.68** Co je „programming by coincidence“?
- A) Situace, kdy dva vývojáři nezávisle na sobě napíšou téměř shodné řešení
- B) Spoléhání na to, že kód funguje, aniž autor ví proč a za jakých podmínek ✅

*Slides 47–54 · doplněno: slidy ukazují jen příklady*

**5.69** Co je dědičnost implementace (implementation inheritance)?
- A) Třída dědí od předka hotový kód a stav, aby je nemusela psát znovu ✅
- B) Třída převezme z rozhraní signatury metod a jejich těla napíše sama

*Slide 32 · doplněno: slide pojem nedefinuje*

**5.70** Co je kompozice (composition) jako způsob znovupoužití kódu?
- A) Třída skládá své chování z více předků najednou tím, že od nich dědí
- B) Objekt si drží jiný objekt a práci mu předává, místo aby od jeho třídy dědil ✅

*Slide 32 · doplněno: slide pojem nedefinuje*

**5.71** Co je polymorfismus v objektovém programování?
- A) Stejné volání se u objektů různých tříd provede podle jejich vlastní implementace ✅
- B) Jeden objekt během svého života mění třídu a s ní i sadu metod, které nabízí

*Slide 32 · doplněno: slide uvádí jen název*

**5.72** Co řeší návrhový vzor Strategy?
- A) Postupný plán, jak starý systém krok za krokem nahradit novým bez jeho odstávky
- B) Zaměnitelné varianty algoritmu za společným rozhraním místo větvení podmínkami ✅

*Slide 36 · doplněno: slidy vzor Strategy nepopisují*

**5.73** Jaké základní typy architektury se rozlišují a co je zastřešuje?
- A) Softwarová, business, IT (system) a informační architektura; zastřešuje je enterprise architektura ✅
- B) Softwarová, hardwarová, datová a bezpečnostní (security) architektura; zastřešuje je systémová architektura

*Slide 2*

**5.74** Čím se zabývá information technology (system) architecture?
- A) Vnitřním členěním aplikací organizace na vrstvy, moduly a komponenty
- B) Hardwarovou a softwarovou infrastrukturou nutnou pro chod organizace ✅

*Slide 2*

**5.75** Co patří do strategického designu?
- A) Programovací paradigmata, architektonické styly, principy a standardy ✅
- B) Návrhové vzory, programovací idiomy a postupy refaktoringu zdrojového kódu

*Slide 3*

**5.76** Které pohledy tvoří model 4+1?
- A) Logical, data, deployment a security view, k nim scénáře
- B) Logical, development, process a physical view, k nim scénáře ✅

*Slide 5*

**5.77** Komu slouží physical view v modelu 4+1 a co řeší?
- A) Systémovým inženýrům; řeší topologii a komunikaci ✅
- B) Integrátorům; řeší nasazení a komunikaci

*Slide 5*

**5.78** Podle jakých dvou hledisek dělí Fowler technický dluh do kvadrantů?
- A) Architektonický, nebo v kódu (architecture, code) a úmyslný, nebo neúmyslný (deliberate, inadvertent)
- B) Lehkovážný, nebo rozumný (reckless, prudent) a úmyslný, nebo neúmyslný (deliberate, inadvertent) ✅

*Slide 35*

**5.79** Do kterého kvadrantu technického dluhu (Fowler) patří postoj „We don't have time for design“?
- A) Lehkovážný a úmyslný (reckless, deliberate) ✅
- B) Rozumný a úmyslný (prudent, deliberate)

*Slide 35*

**5.80** Do kterého kvadrantu technického dluhu (Fowler) patří postoj „What's layering?“?
- A) Rozumný a neúmyslný (prudent, inadvertent)
- B) Lehkovážný a neúmyslný (reckless, inadvertent) ✅

*Slide 35*

**5.81** Komu slouží development view v modelu 4+1 a co řeší?
- A) Programátorům a správcům softwaru; řeší jeho členění do modulů, balíčků a knihoven ✅
- B) Koncovým uživatelům; řeší, jaké funkce systém uživatelům poskytuje a jak s ním pracují

*Slide 5 · doplněno: slide uvádí jen názvy pohledů*

**5.82** Co doporučuje IEEE 1471 pro popis softwarové architektury?
- A) Popsat architekturu z více pohledů, které odpovídají potřebám různých zainteresovaných stran ✅
- B) Popsat architekturu jediným diagramem, který zachycuje všechny komponenty a jejich vazby

*Slide 6 · doplněno: slide uvádí jen názvy pohledů*

**5.83** Co je softwarová architektura?
- A) Struktura systému a dokumentace popisující tuto strukturu pro zainteresované strany ✅
- B) Návod, jak naprogramovat jednotlivé funkce systému včetně použitých návrhových vzorů

*Slide 2*

**5.84** Co je v ArchiMate business vrstva?
- A) Vrstva produktů a služeb poskytovaných zákazníkům ✅
- B) Vrstva aplikací a aplikačních komponent, které podporují procesy

*Slide 9*

**5.85** Co je v ArchiMate aplikační vrstva?
- A) Vrstva infrastruktury, tedy uzlů, zařízení a systémového softwaru
- B) Vrstva aplikací, tedy aplikačních komponent ✅

*Slide 9*

**5.86** Co je v ArchiMate technologická vrstva?
- A) Vrstva infrastruktury, tedy uzlů, zařízení a systémového softwaru ✅
- B) Vrstva produktů a služeb poskytovaných zákazníkům

*Slide 9*

**5.87** Co obsahuje prezentační vrstva v logické struktuře vícevrstvé aplikace?
- A) Komponenty uživatelského rozhraní a komponenty procesu uživatelského rozhraní ✅
- B) Komponenty pro přístup k datům a k externím datovým službám

*Slide 14*

**5.88** Co obsahuje aplikační vrstva v logické struktuře vícevrstvé aplikace?
- A) Komponenty pro přístup k datům, uložené procedury a datové úložiště
- B) Komponenty a entity aplikační logiky, rozhraní služeb a průřezové funkce ✅

*Slide 14*

**5.89** Co obsahuje datová vrstva v logické struktuře vícevrstvé aplikace?
- A) Komponenty pro přístup k datům a externím službám, uložené procedury a datové úložiště ✅
- B) Komponenty a entity aplikační logiky, rozhraní služeb a průřezové funkce

*Slide 14*

**5.90** Co je dekompozice (decomposition) v návrhu software?
- A) Rozdělení složitého úkolu nebo systému na několik jednodušších částí ✅
- B) Vynechání detailů a ponechání jen podstatných vlastností pojmu

*Slide 27 · doplněno: slide uvádí jen název*

**5.91** Co je abstrakce (abstraction) v návrhu software?
- A) Rozdělení složitého úkolu nebo systému na několik jednodušších částí
- B) Vynechání detailů a ponechání jen podstatných vlastností pojmu ✅

*Slide 27 · doplněno: slide uvádí jen název*

**5.92** Jaké jsou základy dobrého objektově orientovaného návrhu?
- A) Dekompozice, abstrakce, vysoká soudržnost, volná provázanost a zapouzdření ✅
- B) Dědičnost, polymorfismus, vysoká soudržnost, těsná provázanost a zapouzdření

*Slide 27*

**5.93** Co je volná provázanost (loose coupling)?
- A) Stav, kdy modul co nejméně závisí na svém okolí ✅
- B) Stav, kdy věci uvnitř modulu spolu věcně těsně souvisejí

*Slide 30*

**5.94** Co říká výrok „premature optimization is the root of all evil“?
- A) Příliš brzká optimalizace bez změřeného problému škodí návrhu i čitelnosti kódu ✅
- B) Výkon se má optimalizovat až po nasazení, aby vývoj nezpomalovaly testy výkonu

*Slide 46 · doplněno: slide výrok jen cituje*

**5.95** Co je Primitive Obsession?
- A) Používání primitivních typů, např. String nebo int, místo vlastních typů pro pojmy z domény ✅
- B) Nadměrné používání návrhových vzorů tam, kde by stačilo jednoduché řešení

*Slides 69–72*

**5.96** Co znamená „stringly typed“ kód?
- A) Kód, který používá textové řetězce místo vhodných datových typů, např. pro čísla nebo složené objekty ✅
- B) Kód v jazyce s dynamickým typováním, kde se typy kontrolují až za běhu

*Slide 66*

**5.97** Proč je nevhodné mít u metody příliš mnoho parametrů?
- A) Metoda je nepřehledná a při volání se snadno zamění pořadí hodnot ✅
- B) Volání takové metody znatelně zpomaluje program, protože se předává mnoho hodnot

*Slide 68 · doplněno: slide uvádí jen nepřehlednost*

**5.98** Jaké má být jméno parametru metody?
- A) Popisuje, co parametr představuje v kontextu použití, např. sourceGraph a targetGraph ✅
- B) Co nejkratší, např. g1 a g2, aby se hlavička metody vešla na jeden řádek

*Slide 66*

**5.99** Co říká Cheathamův „pozměňovací návrh“ ke Conwayovu zákonu?
- A) Skupina N lidí napíše kompilátor COBOLu s N−1 průchody, protože jeden musí být manažer ✅
- B) Skupina N lidí napíše kompilátor COBOLu s N průchody, protože každý vytvoří jeden

*Slide 7*

---

## 06 Testování

Soubor: `přednášky/06_Testing.pdf`

**6.1** Co patří mezi cíle testování?
- A) Ověřit splnění requirementů, najít chyby, odhadnout pracnost jejich oprav a reportovat stav
- B) Ověřit splnění requirementů, získat důvěru v SW, najít chyby před produkcí a reportovat stav ✅

*Slide 3*

**6.2** Jaké je postavení testování v managementu kvality?
- A) Testování a zajišťování (prokazování) kvality jsou v managementu kvality jedno a totéž
- B) Testování je součástí zajišťování (prokazování) kvality v rámci managementu kvality ✅

*Slide 4*

**6.3** Lze testováním prokázat, že v produktu neexistují defekty?
- A) Ne, testováním lze ukázat přítomnost defektů, ne jejich absenci ✅
- B) Ano, testováním s úplným pokrytím kódu lze prokázat absenci defektů

*Slide 6 · doplněno: slide jen klade otázku*

**6.4** Čím se liší statické a dynamické testování?
- A) Statické testování spočívá v revizích a kontrole (zadání, designu, vývoje); dynamické spouští SW a je možné až po dokončení vývoje ✅
- B) Statické testy běží na stále stejných datech (např. jedné kopii databáze), dynamické na měnících se datech a v různých prostředích

*Slide 7*

**6.5** Jaký je cíl statického testování?
- A) Najít problémy, které se projeví teprve za běhu, a to v každém prostředí, kde SW poběží
- B) Brzy odhalit problémy v každé fázi SW cyklu, a tím zabránit zdražení a prodloužení dodávky ✅

*Slide 7*

**6.6** Co říká V-model?
- A) Každý hotový produkt převezme od vývoje oddělený tým testerů
- B) Ke každé vývojové aktivitě existuje odpovídající testovací činnost ✅

*Slide 8*

**6.7** Která testovací činnost odpovídá ve V-modelu fázi Requirements?
- A) User acceptance testy (akceptační testy) ✅
- B) System testy (testy systému jako celku)

*Slide 8*

**6.8** Co je testovací případ (test case)?
- A) Množina podmínek, za nichž tester určí, zda systém funguje; vstupní podmínky a kroky akce/reakce ✅
- B) Stručný popis oblasti, která se bude testovat; co se má ověřit, bez kroků a očekávaných reakcí

*Slide 10*

**6.9** Co je testovací prostředí?
- A) Neprodukční prostředí s přesnou kopií produkce a reálnými daty
- B) Neprodukční prostředí, na kterém běží vývojová verze aplikace ✅

*Slide 10*

**6.10** Co je problém při použití kopie produkčních dat jako testovacích dat?
- A) Obsahují osobní a citlivé údaje a hrozí, že se test dotkne skutečných klientů (např. e-maily, SMS) ✅
- B) Chybí v nich okrajové a chybné hodnoty, protože je produkce nepustí (např. špatný telefon)

*Slide 11 · doplněno: slide jen klade otázku*

**6.11** Jaký nárok klade na testovací proces iterativní vývoj?
- A) Nový testovací plán v každém cyklu, aby se pokaždé znovu stanovily cíle a nástroje testování
- B) Množství regresních testů v každém cyklu, aby se opakovaně ověřily dříve hotové funkce ✅

*Slide 13*

**6.12** Ve které testovací činnosti probíhá mimoděk i revize zadání?
- A) V rámci testovací analýzy ✅
- B) Při psaní testovacích scénářů

*Slide 15*

**6.13** Co je výstupem testovací analýzy?
- A) High-level zadání pro napsání testů, tedy co všechno se bude testovat ✅
- B) Detailní testovací scénáře se všemi kroky, reakcemi a daty

*Slide 15*

**6.14** Vývojář při testování problému s SMS spustil na produkci `update ib_users set mobile = '777001122'` bez `where`. Jaké je hlavní poučení?
- A) Netestovat na produkci; změny dat při testování patří jen do testovacího prostředí ✅
- B) Na produkci měnit data jen v transakci a s podmínkou where, aby šla změna vrátit

*Slide 17*

**6.15** Které testy patří mezi funkční a které mezi nefunkční?
- A) Funkční: smoke, sanity, systémové, akceptační a regresní; nefunkční: použitelnosti, bezpečnosti a výkonu ✅
- B) Funkční: smoke, sanity, systémové, akceptační a použitelnosti; nefunkční: regresní, bezpečnosti a výkonu

*Slides 19–21*

**6.16** Co je smoke test?
- A) Ověření, že je aplikace rámcově funkční, zaměřené na hlavní stávající funkce ✅
- B) Ověření, že nové funkčnosti nebo opravy fungují natolik, že má smysl pokračovat v testování

*Slide 20*

**6.17** Co je sanity test?
- A) Test odolnosti systému při extrémní zátěži nebo selhání částí systému („stress test“)
- B) Ověření, že nové funkčnosti či opravy fungují natolik, že má smysl pokračovat („předávka vývojem do testů“) ✅

*Slide 20*

**6.18** Co ověřuje regresní test?
- A) Že nahlášená chyba je po opravě skutečně pryč v místě, kde se projevila
- B) Že části systému, které měly zůstat nedotčeny, zůstaly nedotčeny ✅

*Slide 21*

**6.21** Jak se provádějí výkonové testy?
- A) Automatickými nástroji, např. JMeter, dieseltest nebo qaload ✅
- B) Automatickými nástroji, např. Selenium, JUnit nebo Mockito

*Slide 22*

**6.22** Registr vozidel (2012) byl vyvinut, otestován a nasazen, ale po ranním náběhu uživatelů se zpomalil a nakonec zastavil. Jaký typ testů pravděpodobně chyběl?
- A) Jednouživatelské testy rychlosti, které najdou pomalá místa v kódu aplikace
- B) Testy s reálným počtem současných uživatelů, které odhalí limity systému ✅

*Slide 23 · doplněno: slide jen klade otázku „Co se stalo?“*

**6.23** Co je negativní test?
- A) Ověření, že se SW chová správně i při „nepřípustných“ hodnotách a operacích ✅
- B) Test, který skončil „negativně“, tedy chybou, a odhalil defekt v SW

*Slide 25*

**6.24** Co platí pro black box testování?
- A) Testuje se proti rozhraní bez znalosti implementace; důkladnost se měří strukturálním pokrytím kódu
- B) Testuje se proti rozhraní bez znalosti implementace; testy vycházejí z požadavků a jsou robustnější ✅

*Slide 25*

**6.25** Proč jsou white box testy křehčí než black box?
- A) Protože změna implementace testy rozbije, jsou svázané s tím, jak je kód napsaný ✅
- B) Protože testy vyžadují víc vstupních dat, jejichž příprava se musí opakovat

*Slide 25*

**6.26** Co platí pro třídy ekvivalence?
- A) Hodnota může patřit do více překrývajících se tříd; 100% pokrytí znamená test pro každou platnou třídu
- B) Každá hodnota patří právě do jedné třídy; 100% pokrytí znamená test pro každou třídu, platnou i neplatnou ✅

*Slide 26*

**6.27** Systém prodává jízdenky: děti do 6 let zdarma, mládež a studenti do 26 let za 150 Kč, dospělí od 18 do 60 let za 800 Kč, důchodci od 60 let za 40 Kč. Co je na tomto zadání z hlediska tříd ekvivalence problém?
- A) Třídy jsou příliš široké (např. dospělí do 60 let), takže zadání musí mládež i dospělé dělit po pěti letech
- B) Třídy se překrývají (mládež do 26 zasahuje do dětí i dospělých, věk 60 patří dvěma třídám), takže zadání je nutné upřesnit ✅

*Slide 26 · doplněno: slide jen klade otázku „Kolik testů?“*

**6.28** Heslo musí mít 8 až 15 znaků. Které délky hesla ověří analýza hraničních hodnot?
- A) Délky 7, 8, 15 a 16 znaků, tedy hranice a nejbližší hodnoty mimo třídu ✅
- B) Hraniční délky 8 a 15 znaků a prostřední hodnotu 12, která zastupuje třídu

*Slide 27 · doplněno: slide jen klade otázku „Kolik testů?“*

**6.29** Kdy lze použít analýzu hraničních hodnot?
- A) Pokud třída ekvivalence obsahuje konečný počet hodnot, které lze vypsat
- B) Pokud jsou hodnoty ve třídě ekvivalence numerická nebo sekvenční data ✅

*Slide 27*

**6.30** Přihlášení závisí na třech podmínkách (ID v pořádku?, heslo v pořádku?, ověřovací kód v pořádku?), každá je ano/ne. Kolik kombinací má úplná rozhodovací tabulka?
- A) 8, tedy 2³ (každá podmínka může být ano nebo ne) ✅
- B) 6, tedy 3 × 2 (každá podmínka má dvě hodnoty)

*Slide 28*

**6.31** Které kombinace z rozhodovací tabulky lze vyřadit?
- A) Ty, které mají malý dopad, zadávají se zřídka, nebo jsou možné, ale špatně automatizovatelné
- B) Ty, které neovlivňují výsledek, nemohou nastat, nebo jsou možné, ale nedosažitelné ✅

*Slide 29*

**6.32** Jaký je vztah pokrytí rozhodování a pokrytí příkazů?
- A) 100% pokrytí rozhodování zaručuje 100% pokrytí příkazů, ale ne naopak ✅
- B) 100% pokrytí příkazů zaručuje 100% pokrytí rozhodování, ale ne naopak

*Slide 30*

**6.33** Které techniky testování jsou založené na zkušenostech?
- A) Odhadování chyb a průzkumné (exploratory) testování, které stojí na zkušenosti testera ✅
- B) Testování tříd ekvivalence a hraničních hodnot (boundary values), které stojí na zkušenosti

*Slide 31*

**6.34** Varianta I našla před releasem 100 stejně závažných chyb (všechny ve funkci A) a později unikly 3 × 16 = 48 chyb (po 16 ve funkcích B, C, D). Varianta II našla před releasem 74 chyb (50 ve funkci A a po 8 ve funkcích B, C, D) a později unikla dalších 74 chyb. Která varianta je lepší?
- A) Varianty jsou rovnocenné: co která našla před releasem a co jí později uniklo, dá stejný součet
- B) Varianta I: našla před releasem víc chyb a později jich k uživatelům uniklo méně ✅

*Slides 32–33 · doplněno: slide odpověď výslovně neuvádí, vyplývá z čísel*

**6.35** Graf Lazice a Mastorakise zobrazuje relativní náklady na opravu defektu podle fáze jeho vzniku a fáze opravy. Co z něj plyne?
- A) Nejdražší jsou defekty vzniklé při implementaci, protože se hůř opravují (až 40násobek ceny)
- B) Čím později po svém vzniku se defekt opraví, tím dražší oprava je (až 368násobek základní ceny) ✅

*Slide 34*

**6.36** Co je chybou při návrhu testovacích případů?
- A) Malá diverzita technik, příliš detailní skripty, exploratory testing bez vzdělání a ignorování rizik ✅
- B) Hlášení chyb bez postupu k nasimulování, vynechávání retestů a zavírání neověřených defektů

*Slide 38*

**6.37** Co hrozí, když se s testováním začne příliš brzy, před dodáním stabilní verze?
- A) Testeři si na chyby zvyknou a ve stabilní verzi je přehlédnou
- B) Nestabilní SW a zbytečně vynaložený čas a práce testerů ✅

*Slide 40*

**6.38** Jaké je základní pravidlo bug reportingu?
- A) Evidovat všechna issues v nástrojích jednotlivých týmů a hlásit je tak, aby šlo určit viníka
- B) Evidovat všechna issues na jednom místě pravdy a hlásit je tak, aby je šlo nasimulovat a opravit ✅

*Slide 41*

**6.39** Jak měřit rozsah testování?
- A) Kombinací více metrik (pokrytí, pracnost, výsledky, rizika), protože žádná sama není dokonalá ✅
- B) Procentem pokrytých řádků kódu (code coverage), protože je objektivní a měřitelné

*Slide 44*

**6.40** Proč automatizovat exekuci testů?
- A) Opakovatelnost a konzistence, levné opakování v různých prostředích a efektivní regresní testování ✅
- B) Odhalí víc chyb než ruční testování, protože projdou i kombinace, na které by tester nepřišel

*Slide 47*

**6.41** Jaké jsou nevýhody automatizace regresních testů?
- A) Skripty testů hlídají hlavně nové funkce, takže ty dřívější se musí dál procházet ručně
- B) Tvorba testů je drahá, vyžaduje zkušené lidi a stabilní rozhraní a vyplatí se až po delší době ✅

*Slide 49*

**6.42** Na čem závisí, zda má automatizace testů smysl?
- A) Na pass rate (podílu úspěšných testů): čím častěji ruční testy neprocházejí, tím víc se vyplatí je automatizovat
- B) Na ROI (Return On Investment), tedy návratnosti investice: zda se vynaložená práce vrátí při opakovaném spouštění ✅

*Slide 49*

**6.43** Co znamená zkratka QM v oblasti testování?
- A) Quality Measurement (měření kvality produktu, např. počtu defektů na tisíc řádků)
- B) Quality Management (management kvality: plánování, řízení, zlepšování) ✅

*Slide 4*

**6.44** Co znamená zkratka UAT?
- A) User Acceptance Test (akceptační test, kterým zadavatel ověřuje systém) ✅
- B) Unit Automation Test (automatizovaný test jednotlivých modulů)

*Slide 8 · doplněno: slide V-modelu uvádí „User acceptance tests“ bez zkratky, zkratka UAT je na slidu 11 přednášky 10*

**6.45** Co znamená zkratka SIT v testování?
- A) Software Installation Test (test instalace SW)
- B) System Integration Test (systémový integrační test) ✅

*Slide 20 · doplněno: zkratka SIT je na slidu 13 přednášky 08*

**6.46** Co je testovací plán (test plan)?
- A) Dokument s rozpisem exekuce testů: které testovací případy kdo a kdy spustí a jak jednotlivé běhy dopadly
- B) Dokument s cíli a přístupem k testování: nástroje, techniky, prostředí, co testovat a co ne, harmonogram a role ✅

*Slide 10*

**6.47** Kterým testem se ověřuje, že se zátěž správně rozloží mezi servery?
- A) Výkonovým (performance) testem ✅
- B) Zátěžovým (stress) testem

*Slide 22*

**6.48** Kterým testem se ověřuje, jak systém ošetří chybové stavy (error handling)?
- A) Výkonovým (performance) testem
- B) Zátěžovým (stress) testem ✅

*Slide 22*

**6.49** Co je QA (Quality Assurance), tedy zajišťování kvality?
- A) Činnosti, které prokazují, že produkt splní požadovanou kvalitu; patří k nim testování ✅
- B) Závazek dodavatele, že po dobu záruky bezplatně opraví vady kvality; patří k němu hotline

*Slide 4 · doplněno: slide uvádí jen „zajišťování / prokazování kvality“*

**6.50** Co je unit test?
- A) Test jedné dodávané jednotky, např. modulu i s jeho napojením na okolní systémy
- B) Test nejmenší samostatné části kódu, např. metody, odděleně od zbytku systému ✅

*Slide 8 · doplněno: slide unit testy jen uvádí ve schématu*

**6.51** Co ověřuje integrační test?
- A) Že spolu komponenty nebo systémy správně komunikují přes svá rozhraní ✅
- B) Že se po sloučení změn do hlavní větve aplikace bez chyb zkompiluje

*Slide 20 · doplněno: slide integrační testy jen zmiňuje*

**6.52** Co je systémový test?
- A) Ověření, že operační systém a infrastruktura pod aplikací fungují správně
- B) Ověření funkčnosti programu jako celku, případně i jeho vazeb na okolí ✅

*Slide 20*

**6.53** Co je penetrační test?
- A) Ověření odolnosti systému proti narušení hackerským útokem ✅
- B) Ověření, do jaké hloubky testy pronikly do vnitřních větví kódu

*Slide 22*

**6.54** Co je white box testování?
- A) Testování, při kterém zadavatel vidí do jeho průběhu i dílčích výsledků
- B) Testování se znalostí toho, jak je testovaný software implementován ✅

*Slide 25*

**6.55** Co vyjadřuje pokrytí příkazů?
- A) Jaký podíl příkazů ve zdrojovém kódu testy alespoň jednou provedly ✅
- B) Jaký podíl příkazů, které může uživatel aplikaci zadat, testy zkusily

*Slide 30 · doplněno: slide pojem nedefinuje*

**6.56** Co znamená 100% pokrytí rozhodování?
- A) Testy prošly všemi kombinacemi dílčích podmínek rozhodování
- B) Testy prošly všemi možnými výsledky rozhodovacích míst v kódu ✅

*Slide 30 · doplněno: slide popisuje jen ověření všech možností v místech rozhodování*

**6.57** Co je třída ekvivalence?
- A) Skupina vstupních hodnot, u nichž se čeká stejné zpracování i stejný výsledek ✅
- B) Skupina testovacích případů, které ověřují stejnou funkci a lze je zaměnit

*Slide 26*

**6.58** Co obsahuje rozhodovací tabulka při testování?
- A) Varianty technického řešení a bodovaná kritéria, podle kterých se vybírá
- B) Kombinace vstupních podmínek a k nim výsledky, které mají nastat ✅

*Slide 28*

**6.59** Co je průzkumné (exploratory) testování?
- A) Neformální testy, které se navrhují a vyhodnocují dynamicky během testování ✅
- B) Úvodní testování před projektem, které zkoumá zadání a hledá v něm nejasnosti

*Slide 31*

**6.60** Které testovací činnosti odpovídají ve V-modelu postupně aktivitám business case, requirements, functional design a design & coding?
- A) Akceptační testy, systémové testy, integrační testy a nakonec unit testy s analýzou kódu
- B) Ověření produktu, akceptační testy, systémové a integrační testy, unit testy s analýzou kódu ✅

*Slide 8*

**6.61** Na jaké činnosti se dělí testovací proces?
- A) Plánování, průběžné řízení, analýza, napsání testů, exekuce a dokončení s reportováním ✅
- B) Plánování, školení testerů, analýza, napsání testů, nasazení verze a monitoring v provozu

*Slides 14–16*

**6.62** Na jaké skupiny se dělí techniky testování a co do nich patří?
- A) Black box (třídy ekvivalence, hraniční hodnoty, průzkumné testy), white box (pokrytí) a zkušenostní (odhad chyb, rozhodovací tabulky)
- B) Black box (třídy ekvivalence, hraniční hodnoty, rozhodovací tabulky), white box (pokrytí) a zkušenostní (odhad chyb, průzkumné testy) ✅

*Slides 26–31*

**6.63** Co se dělá při průběžném vyhodnocování a řízení testování?
- A) Porovnává se, jak testování postupuje oproti plánu testů, a řízení zasahuje tak, aby se plán naplnil ✅
- B) Sepisují se testovací scénáře z testovací analýzy a určují se k nim testovací data

*Slide 14*

**6.64** Co se dělá při napsání testů?
- A) Spouštějí se testy a vyhodnocuje se, zda se aplikace chová podle očekávání; chyby se hlásí a retestují
- B) Napíšou se testovací scénáře z testovací analýzy včetně testovacích dat, obvykle v nástroji typu HP ALM ✅

*Slide 15*

**6.65** Co se dělá při provedení (exekuci) testů?
- A) Spouštějí se testy a vyhodnocuje se, zda se aplikace chová podle očekávání; chyby se hlásí a retestují ✅
- B) Napíšou se testovací scénáře z testovací analýzy včetně testovacích dat, obvykle v nástroji typu HP ALM

*Slide 16*

**6.66** Co patří k dokončení a reportování testování?
- A) Plánuje se harmonogram testů a stanoví se, které nástroje a techniky se použijí
- B) Dokončí se testy před koncem milníku, uzavřou se defekty a sepíše se report, co se stihlo ✅

*Slide 16*

**6.67** Co se dělá při plánování testování?
- A) Definují se cíle a přístup k testování s ohledem na omezující podmínky, např. harmonogram a techniky ✅
- B) Vyhodnocuje se, jak testování postupuje oproti plánu, a průběh se reportuje vyšším instancím

*Slide 14*

**6.68** Co jsou testovací data (test data)?
- A) Data speciálně určená k použití v rámci testovacího případu ✅
- B) Kopie produkčních dat, ze kterých se při testu čerpají vstupy

*Slide 10*

**6.69** Co ověřuje výkonový (performance) test?
- A) Že výpočty netrvají déle, než je požadováno, a systém obslouží stanovený počet uživatelů ✅
- B) Že je systém odolný vůči vyčerpání paměti či disku nebo pádu části systému

*Slide 22*

**6.70** Co ověřuje zátěžový (stress) test?
- A) Že výpočty netrvají déle, než je požadováno, a systém obslouží stanovený počet uživatelů
- B) Že je systém robustní: odolá vyčerpání paměti či disku nebo pádu části systému ✅

*Slide 22*

**6.71** Co jsou funkční testy?
- A) Testy ověřující, zda systém dělá, co by měl vzhledem k zadání ✅
- B) Testy hodnotící, jak se systém chová, např. jeho použitelnost, bezpečnost a výkonnost

*Slide 19*

**6.72** Co jsou nefunkční testy?
- A) Testy ověřující, zda systém dělá, co by měl vzhledem k zadání
- B) Testy hodnotící nefunkční charakteristiky systému, tedy jak se systém chová ✅

*Slide 19*

**6.73** Co je pozitivní test?
- A) Ověření, že funguje to, co fungovat má, při přípustných hodnotách a operacích ✅
- B) Test, který skončil úspěšně, tedy bez nalezení defektu v testovaném SW

*Slide 25*

**6.74** Co jsou hraniční hodnoty v analýze hraničních hodnot?
- A) Hodnoty ležící uprostřed třídy ekvivalence, které ji nejlépe zastupují
- B) Minimální a maximální (první a poslední) hodnoty třídy ekvivalence ✅

*Slide 27*

**6.75** Co je odhadování chyb (error guessing)?
- A) Technika, která předvídá výskyt chyb podle znalosti typických omylů vývojářů a dřívějších selhání aplikace ✅
- B) Technika, která z historie projektů odhaduje počet chyb zbývajících po testování

*Slide 31*

**6.76** Co je testovací analýza?
- A) Napsání testovacích scénářů z high-level zadání včetně potřebných testovacích dat
- B) Analyzování zadání za účelem určení, co vše se bude testovat v rámci konkrétního požadavku ✅

*Slide 15*

**6.77** Co je testovací proces?
- A) Postup určující, jak se bude testovat, aby se dosáhlo cíle, s využitím sady testovacích činností ✅
- B) Soupis testovacích případů, které se postupně provádějí a jejichž výsledky se evidují

*Slide 13*

**6.78** Co je retest?
- A) Opakování celé sady testů po změně, aby se ověřilo, že nic dalšího nepřestalo fungovat
- B) Opakování testu, který odhalil chybu, po její opravě, aby se ověřilo, že chyba zmizela ✅

*Slide 16 · doplněno: slide uvádí jen „retest opravy“*

**6.79** Co je bug tracking (trouble ticketing)?
- A) Evidence a sledování nalezených chyb od nahlášení po opravu na jednom místě ✅
- B) Měření, kolik chyb vývojáři zavedou při psaní kódu, pro hodnocení jejich práce

*Slide 41 · doplněno: slide uvádí jen název*

**6.80** Lze otestovat všechny varianty vstupních podmínek?
- A) Ne, otestovat všechny varianty je kromě triviálních případů nemožné, proto se vybírají vhodné techniky a priority ✅
- B) Ano, při dostatečném počtu testovacích případů a čase lze ověřit všechny varianty

*Slide 6 · doplněno: slide jen klade otázku*

**6.81** Je vhodné testovat stále nad stejnými daty?
- A) Ano, stejná data zajistí opakovatelnost, a proto je lepší je neměnit
- B) Ne, stejné testy nad stejnými daty časem přestanou nacházet nové chyby, proto se obměňují ✅

*Slide 6 · doplněno: slide jen klade otázku*

**6.82** Je testování kreativní a náročná práce?
- A) Ano, vyžaduje kreativitu, znalost systému a promyšlený výběr testů ✅
- B) Ne, jde o mechanické opakování předem daných kroků bez potřeby zkušeností

*Slide 6 · doplněno: slide jen klade otázku*

**6.83** Kdy má automatizace testů často smysl?
- A) U akceptačních testů a průzkumného testování, kde se testy často mění
- B) U smoke, stress a performance testování, kde se testy opakují a vyplatí se ✅

*Slide 49*

---

## 08 Jak efektivně testovat internetové bankovnictví

Soubor: `přednášky/08_Testing_case_study_2025_2.pdf`

Případová studie testování internetového bankovnictví (IB) České spořitelny.

**8.1** Jaký podíl pracnosti velkých releasů IB (internetového bankovnictví) v letech 2013–2019 připadal na vývoj a jaký na testování?
- A) Vývoj cca 20–30 %, testování cca 30–50 % ✅
- B) Vývoj cca 60–70 %, testování cca 10–15 %

*Slide 14*

**8.2** Čím se v testování IB (internetové bankovnictví) liší CT (Core test) a CTF (Core test final)?
- A) CT se spouští jen pro kritické funkcionality, CTF pro všechny
- B) CT se spouští pro všechny funkcionality, CTF jen pro kritické ✅

*Slide 13*

**8.3** Jak se v testování IB (internetové bankovnictví) měnil podíl neúspěšných testů v jednotlivých kolech?
- A) Klesal z cca 40 % u integračních testů a 30 % u SIT1 (první kolo systémových integračních testů) až k 12 % u CT (Core test) a 8 % u CTF (Core test final)
- B) Klesal z cca 70 % u integračních testů a 15 % u SIT1 (první kolo systémových integračních testů) až k 2 % u CT (Core test) a 0 % u CTF (Core test final) ✅

*Slide 15*

**8.4** Kolik testovacích prostředí je při testování IB (internetové bankovnictví) potřeba minimálně a která to jsou?
- A) Tři: AT (vývojové), INT (integrační) a PRS (podpora produkce) ✅
- B) Tři: AT (vývojové), INT (integrační) a PERF (výkonnostní testy)

*Slide 16*

**8.5** Jak vypadal původní stav projektu IB (internetové bankovnictví) před změnou metodiky?
- A) Dokumentace v Enterprise Architectu, testy v HP ALM (Application Lifecycle Management) a miniteamy odpovědné za dodávku funkcionality
- B) Textová dokumentace psaná inkrementálně, vývoj oddělený od testů a testy v Excelu s až 7 překrývajícími se koly ✅

*Slides 19–20*

**8.6** Co v projektu IB (internetové bankovnictví) znamenalo heslo „V EA (Enterprise Architect) je pravda“?
- A) Z modelu v nástroji Enterprise Architect se generuje kód aplikace, takže se od něj nemůže lišit
- B) Enterprise Architect obsahuje závazný popis chování aplikace, verzovaný po releasech ✅

*Slide 23*

**8.7** K čemu se v projektu IB (internetové bankovnictví) používal po změně metodiky HP ALM (Application Lifecycle Management)?
- A) K testovacím scénářům, defektům a requirementům a k monitoringu pomocí grafů ✅
- B) K evidenci defektů a jejich reportingu, zatímco scénáře a požadavky zůstaly v Excelu

*Slide 23*

**8.8** Jaké byly přínosy nové metodiky, tedy Enterprise Architectu a HP ALM (Application Lifecycle Management), v projektu IB (internetové bankovnictví)?
- A) Snadná identifikace testů ke změně, dohledání regresních a core testů, reporty a vazba chyb na testy, prakticky bez vstupních nákladů ✅
- B) Automatické generování testů ze specifikace a zkrácení testovacích kol na polovinu za cenu nákladných licencí

*Slide 35*

**8.9** Jak byly v projektu IB (internetové bankovnictví) organizačně uspořádány miniteamy?
- A) Každý miniteam (analýza, vývoj, testy) odpovídal za jednu vrstvu architektury aplikace
- B) Každý miniteam (analýza, vývoj, testy) odpovídal za dodávku určité funkcionality ✅

*Slide 37*

**8.10** Co jsou Dry Run testy?
- A) Neformální testy před SIT (systémové integrační testy): odstranění showstopperů a základní proklikání funkcionality, i na vývojovém prostředí s mocky ✅
- B) Neformální testy po SIT (systémové integrační testy): zákazník si v nich nanečisto vyzkouší budoucí akceptaci na integračním prostředí

*Slide 40*

**8.11** Jak fungovalo mockování integrací a kdy se použije?
- A) Dummy odpověď vrací přímo kód frontendu upravený pro testovací build; použije se při nefunkční integraci, chybějících datech nebo zpoždění protistrany
- B) Request se zachytí na úrovni WebLogicu a vrátí se dummy odpověď; použije se při nefunkční integraci, chybějících datech nebo zpoždění protistrany ✅

*Slide 41*

**8.12** Jaké nevýhody měla automatizace testů v IB (internetové bankovnictví)?
- A) Velká pracnost (tvorba i údržba skriptů) a náchylnost na stav testovacího prostředí ✅
- B) Nutnost drahých licencí (nákup i obnova) a nižší pokrytí funkcí než při ručním testování

*Slide 42*

**8.13** Kolik stála v projektu IB (internetové bankovnictví) jedna chyba v průměru přes všechny kategorie příčin?
- A) Zhruba půl člověkodne, tedy 0,5 MD (man-day) ✅
- B) Zhruba pět člověkodnů, tedy 5 MD (man-day)

*Slide 43 · doplněno: slide uvádí jednu cenu chyby nad grafem všech kategorií, že jde o průměr, z toho vyplývá*

**8.14** Jak se v projektu IB (internetové bankovnictví) vyvíjel počet chyb na dev MD (man-day vývojáře) mezi verzemi v26 a v29?
- A) Klesl z 2,48 (v26) na 0,81 (v29) ✅
- B) Klesl z 3,26 (v26) na 1,58 (v29)

*Slide 45*

**8.15** Jaké byly přínosy organizačních změn (miniteamů) v projektu IB (internetové bankovnictví)?
- A) Rychlejší vývoj funkcí, nižší náklady projektu na licence a méně defektů v produkci
- B) Vyšší kvalita při předání do testů, méně kol a testů, nižší chybovost a méně lidí na projektu ✅

*Slide 44*

**8.16** Čím lze podle případové studie IB (internetové bankovnictví) ještě dál zefektivnit už dobře nastavené testování?
- A) Měřením, vyhodnocováním a zlepšováním ✅
- B) Rozšířením automatizace a mockování

*Slide 51*

**8.17** Co znamená zkratka IB v případové studii testování?
- A) Interní banka (bankovní útvar pro vnitřní účetnictví a toky mezi pobočkami)
- B) Internetové bankovnictví (bankovní služby dostupné klientům přes internet) ✅

*Slides 1, 3*

**8.18** Co znamená zkratka EA v projektu IB (internetové bankovnictví)?
- A) Enterprise Application (podniková aplikace, kterou klienti banky používají denně)
- B) Enterprise Architect (nástroj pro modelování a dokumentaci chování aplikace) ✅

*Slide 2*

**8.19** Co znamená zkratka ALM v nástroji HP ALM?
- A) Automated Load Measurement (automatizované měření zátěže)
- B) Application Lifecycle Management (správa životního cyklu aplikace) ✅

*Slide 2*

**8.20** Co je showstopper při testování?
- A) Defekt tak závažný, že brání pokračovat v testování nebo nasazení (např. nelze se přihlásit) ✅
- B) Defekt, kvůli kterému zákazník odmítne akceptaci, i když testovat lze dál (např. chybný report)

*Slide 40 · doplněno: slide uvádí jen název*

**8.21** Co je Core test (CT) v testování IB (internetové bankovnictví)?
- A) Test jádra aplikace, tedy spodních vrstev kódu bez uživatelského rozhraní
- B) Kolo po regresních testech, které ověřuje hlavní scénáře i neměněných funkcí ✅

*Slide 13 · doplněno: slide uvádí jen pořadí testovacích kol a jejich rozsah*

**8.22** Jakými testovacími koly a v jakém pořadí procházely releasy IB (internetové bankovnictví)?
- A) Dry Run, integrační testy, SIT (systémové integrační testy) 1 a 2, regresní testy, Core test a Core test final ✅
- B) Dry Run, SIT (systémové integrační testy) 1 a 2, integrační testy, Core test, regresní testy a Core test final

*Slide 13*

**8.23** Jak se v případové studii IB (internetové bankovnictví) změnil počet lidí v testovacím týmu?
- A) Z 33 lidí na 10–15 lidí ✅
- B) Z 10–15 lidí na 33 lidí

*Slide 38*

**8.24** Které hlavní role má testovací tým v případové studii IB (internetové bankovnictví)?
- A) Test architekt, test koordinátor a test analytik
- B) Test manager, test lead a test analytik nebo tester ✅

*Slide 38*

**8.25** Co dělá test manager?
- A) Řídí testování na úrovni celého projektu: plán, zdroje, rozpočet a komunikaci s vedením ✅
- B) Vede skupinu testerů, přiděluje jim úkoly a hlídá postup testů v dané oblasti

*Slide 38 · doplněno: slide uvádí jen názvy rolí*

**8.26** Co dělá test lead?
- A) Řídí testování na úrovni celého projektu: plán, zdroje, rozpočet a komunikaci s vedením
- B) Vede skupinu testerů, přiděluje jim úkoly a hlídá postup testů v dané oblasti ✅

*Slide 38 · doplněno: slide uvádí jen názvy rolí*

**8.27** Co dělá test analytik (tester)?
- A) Analyzuje zadání, navrhuje a píše testy, spouští je a hlásí chyby ✅
- B) Vede skupinu testerů, přiděluje jim úkoly a hlídá postup testů v dané oblasti

*Slide 38 · doplněno: slide uvádí jen názvy rolí*

**8.28** Co je asistovaná akceptace?
- A) Akceptační testování zadavatelem, při kterém mu tým testerů pomáhá a vysvětluje chování systému ✅
- B) Automatizované akceptační testy, které se spouštějí bez zásahu testera

*Slide 10 · doplněno: slide uvádí jen název činnosti*

**8.29** Jaké výhody měla automatizace testů v případové studii IB (internetové bankovnictví)?
- A) Odstranění potřeby testovacích prostředí a nižší pracnost údržby testů
- B) Odstranění rutiny, násobně rychlejší exekuce a zápis výsledků přímo do HP ALM včetně screenů ✅

*Slide 42*

**8.30** Jaké nástroje se používaly pro automatizaci testů v případové studii IB (internetové bankovnictví)?
- A) Původně HP UFT/QTP s VBScriptem, poté Selenium ✅
- B) Původně Selenium, poté HP UFT/QTP s VBScriptem

*Slide 42*

**8.31** Jaké informace o chování aplikace byly v případové studii IB (internetové bankovnictví) uloženy v Enterprise Architectu?
- A) Zdrojový kód, build skripty, konfigurace prostředí a testovací data
- B) Analýza a technický design, activity diagramy, obrazovky a flow obrazovek ✅

*Slides 24–28*

**8.32** Jakou architekturu má IB (internetové bankovnictví) z pohledu testování?
- A) Čtyřvrstvá architektura, jejíž druhá vrstva je společná pro více frontendů ✅
- B) Třívrstvá architektura, v níž má každý frontend vlastní druhou vrstvu

*Slide 8*

**8.33** Co je S24 v případové studii internetového bankovnictví České spořitelny?
- A) Business 24, internetové bankovnictví pro firemní klienty
- B) Servis 24, internetové bankovnictví pro občany, které už bylo ukončeno ✅

*Slide 4 · doplněno: slide uvádí jen název a „RIP“*

**8.34** Co je B24 v případové studii internetového bankovnictví České spořitelny?
- A) Business 24, internetové bankovnictví pro firemní klienty ✅
- B) Servis 24, internetové bankovnictví pro občany, které už bylo ukončeno

*Slide 5 · doplněno: slide uvádí jen název*

---

## 09 Rozvoj a údržba systémů

Soubor: `přednášky/09_Maintenance.pdf`

**9.1** Co je adaptivní údržba (ISO/IEC 14764)?
- A) Přizpůsobování funkcí SW novým přáním uživatelů
- B) Udržení použitelnosti SW v měnícím se prostředí ✅

*Slide 4*

**9.3** Graf růstu počtu řádků kódu jednoho systému (2003–2017) ukazuje, že po prvních letech iniciálního vývoje kód dál roste. Co z toho plyne pro životní cyklus SW?
- A) Iniciální vývoj na začátku života SW byl podceněný a pak se dodělával
- B) Většina života SW probíhá v údržbě a rozvoji, ne v iniciálním vývoji ✅

*Slide 5*

**9.4** Jaký model SDLC (Software Development Lifecycle) typicky odpovídá údržbě?
- A) Miniwaterfall: velká znalost systému, menší rozsah změn a velká efektivita ✅
- B) Agilní sprinty: malé změny, velká znalost systému a málo plánování předem

*Slide 8*

**9.5** Co je minimálně potřeba z dokumentace pro údržbu?
- A) Kód s komentáři (např. Javadoc), testy (lze z nich poznat rozsah) a postupy nasazení
- B) Specifikace (uhlídat rozsah), architektura a design (abyste je mohli ctít) a jasné postupy ✅

*Slide 10*

**9.6** Jaké má být vývojové prostředí v údržbě?
- A) Maximálně podobné produkci a podobně používané, s continuous integration a smoke testy ✅
- B) Maximálně izolované od okolních systémů, s mocky integrací, nočním buildem a unit testy

*Slide 13*

**9.7** Jak hrozí v údržbě „plíživé ničení“ architektury?
- A) Nerespektováním původní architektury a nesystematickým zaváděním nových konceptů ✅
- B) Častým nasazováním, kvůli němuž se nestíhá dokumentace architektury

*Slide 14*

**9.8** Která klasická situace v údržbě je z pohledu konfiguračního řízení kritická?
- A) Vývoj nové funkce pro příští release
- B) Oprava chyby nalezené v produkci ✅

*Slide 16*

**9.9** Co platí o testování větších systémů v údržbě?
- A) Prakticky stačí testovat změněné části, proto lze regresní testy vést ručně a plánovat je podle nálezů
- B) Ručně to prakticky nejde, proto jsou potřeba automatické regresní testy a plánované, zaznamenané testování ✅

*Slide 18*

**9.10** Co charakterizuje akceschopný tým údržby?
- A) Pokrývá všechny aktivity SW inženýrství, zná systém, udržuje a předává know-how a dodává v podstatě konstantní výkon ✅
- B) Skládá se z externích specialistů na všechny technologie, kteří se střídají; znalost drží v podstatě dokumentace

*Slide 20*

**9.11** Kolik lidí má mít tým údržby minimálně?
- A) Dva, aby se mohli zastupovat při dovolené a nemoci
- B) Čtyři; jinak je těžké dosáhnout akceschopnosti ✅

*Slide 21*

**9.12** Proč nestačí záruka a je potřeba technická podpora?
- A) Záruka pokrývá chyby nahlášené správcem zákazníka
- B) Záruka je časově omezená a neřeší rychlost opravy ✅

*Slide 24*

**9.13** Co dělá podpora L1 (first-line support)?
- A) Je styčným bodem mezi uživateli a techniky: radí uživatelům a přijímá hlášení o chybách ✅
- B) Jako první zasahuje u incidentů: restartuje komponenty a aktivně monitoruje systém

*Slide 25*

**9.14** Kdo tvoří podporu L3 (third-line support)?
- A) Nejzkušenější administrátoři, zpravidla z provozu zákazníka, kteří systém dlouhodobě monitorují
- B) Experti s detailní znalostí systému, zpravidla vývojáři, kteří se podíleli na jeho tvorbě ✅

*Slide 25*

**9.15** Co typicky dělá podpora L2 (second-line support)?
- A) Vývojáři opravují v kódu chyby (zpravidla novým buildem), které první linie nevyřeší radou
- B) Technici řeší základní incidenty (zpravidla restartem komponenty) a aktivně monitorují systém ✅

*Slide 25*

**9.16** Kolik lidí je minimálně potřeba, aby při 42hodinovém pracovním týdnu byl u on-site podpory 24/7 stále někdo přítomen?
- A) Čtyři lidé, protože týden má 168 hodin ✅
- B) Tři lidé, protože den má tři směny po 8 hodinách

*Slide 26*

**9.17** Čím se liší on-site a on-call podpora?
- A) On-site jsou pracovníci dedikovaní u zákazníka, typicky L1 (first-line support) hotline; on-call je pohotovost týchž pracovníků mimo pracovní dobu, a proto je dražší
- B) On-site jsou pracovníci dedikovaní u zákazníka, typicky L1 (first-line support) hotline; on-call je dostupný na telefonu a je výrazně levnější ✅

*Slide 26*

**9.19** Jaká je reakční doba pro prioritu 1 (provoz zastaven, ztráta dat, významná část nefunkční bez náhradního řešení) v ukázkové rámcové smlouvě?
- A) Jedna hodina po nahlášení problému ✅
- B) Čtyři hodiny po nahlášení problému

*Slide 31*

**9.20** Čím se v ukázkové rámcové smlouvě liší priorita 2 od priority 1?
- A) Významná část je nefunkční, ale existuje náhradní řešení; reakční doba je 2 hodiny ✅
- B) Jde o ostatní problémy, ale ne priority 1; reakce do 1 pracovního dne

*Slide 31*

**9.21** Co je reakční doba?
- A) Doba (v rámci pokrytí podporou) od nahlášení problému do předání první informace o stavu řešení ✅
- B) Doba (v kalendářním čase) od nahlášení problému do předání první informace o stavu řešení

*Slide 32*

**9.22** Co se podle ukázkové rámcové smlouvy NEPOVAŽUJE za chybu?
- A) Rozdíl funkčnosti oproti schválené specifikaci, nahlášený do jednoho roku od dodání
- B) Nespolupráce dodaného systému se SW třetích stran, který dodavatel netestoval ani nedoporučil ✅

*Slide 33*

**9.23** Co je údržba?
- A) Schopnost dlouhodobě udržet systém v chodu a opravovat jeho chyby beze změn jeho funkcí
- B) Schopnost dlouhodobě udržet systém v chodu, opravovat jeho chyby a dál ho rozvíjet ✅

*Slide 34*

**9.24** Co znamená zkratka SLA?
- A) System Load Analysis (analýza zatížení systému, např. ve špičce provozu)
- B) Service Level Agreement (dohoda o úrovni služeb, např. dostupnost a doby reakce) ✅

*Slide 27*

**9.26** Co je rámcová smlouva mezi dodavatelem a zákazníkem po dodání systému?
- A) Smlouva definující záruku dodavatele na systém (např. dobu záruky, opravy vad a nároky z nich)
- B) Smlouva definující závazky dodavatele k údržbě a rozvoji systému (např. pohotovost, opravy chyb, změny aplikací) ✅

*Slides 29–30*

**9.27** Podle čeho se v SLA (Service Level Agreement) zpravidla stanovuje fix-time hlášeného incidentu?
- A) Podle odhadované pracnosti jeho opravy
- B) Podle závažnosti jeho dopadu na provoz ✅

*Slide 27*

**9.28** Do které kategorie údržby podle ISO/IEC 14764 patří oprava latentní chyby odhalené dřív, než se projevila?
- A) Do korektivní údržby
- B) Do preventivní údržby ✅

*Slide 4*

**9.29** Do které kategorie údržby podle ISO/IEC 14764 patří úprava, která zrychlí systém nebo zlepší jeho udržovatelnost, aniž opravuje chybu?
- A) Do perfektivní údržby ✅
- B) Do preventivní údržby

*Slide 4*

**9.30** Pro kterou úroveň technické podpory je typická dedikovaná on-site podpora?
- A) Pro L3 (third-line support)
- B) Pro L1 (first-line support) ✅

*Slide 26*

**9.31** Na jaké typy dělí údržbu norma ISO/IEC 14764 a k čemu jednotlivé typy jsou?
- A) Korektivní (opravy chyb), perfektivní (výkon, udržovatelnost), adaptivní (změny prostředí) a preventivní (latentní chyby) ✅
- B) Korektivní (opravy chyb), evoluční (nové funkce), adaptivní (nová přání uživatelů) a podpůrná (pomoc uživatelům)

*Slide 4*

**9.32** Co se podle ukázkové rámcové smlouvy považuje za chybu?
- A) Havárie, odchylka od očekávání uživatelů nahlášená v záruční době a pokles výkonu oproti stavu při převzetí systému
- B) Havárie, odchylka od specifikované funkčnosti nahlášená do roka a odchylka od výkonu prokazatelně vinou dodavatele ✅

*Slide 33*

**9.33** Do které kategorie údržby podle ISO/IEC 14764 patří oprava chyb, které se projevily v provozu?
- A) Do perfektivní údržby, která zlepšuje výkon, aniž opravuje chybu
- B) Do korektivní údržby, která opravuje chyby zjištěné v provozu ✅

*Slide 4*

**9.34** Co je podle ukázkové rámcové smlouvy priorita 3?
- A) Ostatní problémy mimo priority 1 a 2, s reakční dobou během prvního pracovního dne po nahlášení ✅
- B) Významná část aplikace nefunguje, ale existuje náhradní řešení, s reakční dobou 2 hodiny

*Slide 32*

**9.35** Co je technická podpora?
- A) Záruční oprava vad dodaného systému po dobu stanovenou smlouvou
- B) Služba zajišťující pomoc uživatelům a řešení hlášených chyb ✅

*Slide 25*

**9.36** K čemu slouží měření v údržbě?
- A) K řízení ekonomiky údržby a jako podklad pro servisní smlouvu na další roky ✅
- B) K hodnocení výkonu jednotlivých vývojářů při ročním hodnocení

*Slide 9*

**9.37** Co je potřeba pro provádění údržby?
- A) Tým, licence vývojových nástrojů, zdrojový kód od autorů a smlouva s původním dodavatelem
- B) Tým, konfigurační řízení, sledování změn a chyb, prostředí, zálohování, automatické akce a přístupy ✅

*Slide 6*

**9.38** Co obnáší údržba akceschopného týmu?
- A) Dostatek práce, profesní růst členů, řešení technického dluhu a rozumné pracovní prostředí ✅
- B) Pravidelnou výměnu členů, aby se vyhnuli rutině, a postupné snižování počtu lidí

*Slide 22*

**9.39** Co dělat, když není budget ani množství požadavků na samostatný tým údržby?
- A) Snížit počet členů pod čtyři a zvýšit jejich vytížení
- B) Postavit tým na údržbu více systémů dohromady ✅

*Slide 21*

**9.40** Co je pohotovost v rámcové smlouvě o údržbě?
- A) Služba držená v pracovní dny kvalifikovaným zaměstnancem se znalostí prostředí s danou reakční dobou ✅
- B) Nepřetržitá dostupnost libovolného vývojáře dodavatele i mimo pracovní dny

*Slide 30*

**9.41** Jaké jsou zásadní otázky dokumentace v údržbě?
- A) Jazyk, formát souborů a licence dokumentace
- B) Forma, množství s uspořádáním a orientací a ekonomie tvorby, údržby a používání ✅

*Slide 10*

---

## 10 Release management, DevOps

Soubor: `přednášky/10_ReleaseMngm.pdf`

**10.1** Co se musí stát, než se změna dostane do produkce?
- A) Musí být implementována, někde otestována a akceptována a nasazena do produkce ✅
- B) Musí být implementována a commitnuta do větve, odkud ji do produkce převezme provoz

*Slide 5*

**10.2** Čím se liší virtualizovaná a kontejnerizovaná prostředí?
- A) Virtuální stroje mají každý vlastní kernel nad hypervisorem; kontejnery sdílejí kernel hostitele ✅
- B) Kontejnery mají každý vlastní kernel nad hypervisorem; virtuální stroje sdílejí kernel hostitele

*Slide 6 · doplněno: slide obsahuje jen obrázek*

**10.3** Jaký problém nastává při testování opravy produkce, když se na akceptačním prostředí mezitím testuje novější verze?
- A) Opravu produkční verze je nutné testovat na akceptačním prostředí, na kterém už běží novější verze ✅
- B) Oprava produkční verze vedle testování novější zdvojnásobí zátěž akceptačního prostředí a přetíží ho

*Slide 8*

**10.4** Co patří k release kromě samotného nasazení nové verze do cílového prostředí?
- A) Plánování dalších verzí a zadávání jejich vývoje, které řídí produktový vlastník
- B) Sestavení a otestování dodávky, popis instalace, migrace dat a rychlé opravy ✅

*Slide 9*

**10.5** Jaké dva druhy instalačního setu se rozlišují?
- A) En-block (celý systém najednou) a inkrementální (jen změny) ✅
- B) Release (celá nová verze) a patch (jen oprava buildu)

*Slide 13*

**10.6** Proč nedělat build, test a nasazení ručně?
- A) Člověk se může uklepnout a ruční práce je pomalejší, hůř opakovatelná a méně bezpečná než automatizace ✅
- B) Ruční nasazení neumožňuje návrat k předchozí verzi a vynucuje odstávku i u systémů s nepřetržitým provozem

*Slide 14*

**10.7** Co by se mělo ve vývoji a provozu automatizovat?
- A) Automatizovat jen opakované testy a sestavení, protože nasazení vyžaduje lidský dohled
- B) Vše, co lze automatizovat: generování kódu a dokumentace, testy, sestavení i nasazení ✅

*Slide 16*

**10.8** Co je DevOps?
- A) Forma vývojového cyklu v malých, maximálně automatizovaných krocích (deployment pipeline) s jedním procesem pro všechna prostředí ✅
- B) Samostatné oddělení provozu (operations), které přebírá od vývoje veškerý hotový software a zajišťuje jeho nasazení

*Slide 17*

**10.9** Co znamená princip „If you build it, you run it“?
- A) Tým, který systém vyvinul, ho i provozuje a zvládá téměř všechny oblasti ✅
- B) Tým, který systém sestaví, ho poprvé sám spustí v produkci a pak ho celý předá provozu

*Slide 18*

**10.10** Jak šla po sobě evoluce automatizace?
- A) Daily build (konec 90. let), continuous integration (přelom století), continuous delivery (po roce 2010)
- B) Daily build (počátek 90. let), continuous integration (konec 90. let), continuous delivery (přelom století) ✅

*Slide 19*

**10.11** Co je hlavním přínosem DevOps?
- A) Kratší time-to-market, méně chyb a rychlejší opravy, nižší náklady a bezpečné experimentování ✅
- B) Nižší náklady na licence, menší tým testerů a méně dokumentace, protože se nasazuje v malých krocích

*Slide 22*

**10.12** Co je Strangler Pattern?
- A) Omezení počtu souběžných požadavků: příliš zatížený monolit se škrtí, aby se nepřetížil
- B) Postupná náhrada monolitu: za abstrakcí se části přesouvají do nových služeb, až starý systém zanikne ✅

*Slide 26*

**10.13** Jak začít se změnou architektury a release cyklu směrem k DevOps?
- A) Vybrat oblasti, kde přinese změna nejvíc (podle metrik), a postupovat z obou stran ✅
- B) Nejdřív zkrátit release cyklus (na týdenní) a architekturu upravit až podle potíží

*Slide 28*

**10.15** Jak vypadá ideální cesta jednoho řádku kódu do produkce?
- A) Vývojář → VCS (version control system) → quality gate → continuous integration → stage prostředí → testy → testovací prostředí → produkce, s monitoringem a plánováním
- B) Vývojář → VCS (version control system) → continuous integration → quality gate → testovací prostředí → testy → stage prostředí → produkce, s monitoringem a plánováním ✅

*Slide 34*

**10.16** Jak verzovat model databáze?
- A) Nástrojem typu Liquibase nebo Flyway, který drží verze změn schématu (i ve větvích), a přístupem „od nuly“ (ne „od teď“)
- B) Nástrojem typu Liquibase nebo Flyway, který drží verze změn schématu (i ve větvích), a přístupem „od teď“ (ne „od nuly“) ✅

*Slide 38*

**10.17** Co je nezbytnou prerekvizitou bezodstávkového nasazování?
- A) Vyspělá automatizace nasazení (one click deployment), aby šla verze nasadit na všechny nody bez ručních kroků ✅
- B) Dostatečná rezerva serverů (dvojnásobná kapacita), aby všechny nody zvládly nasazení bez zpomalení

*Slide 40*

**10.18** Která strategie nasazování způsobí výpadek (není zero-downtime)?
- A) Recreate ✅
- B) Ramped

*Slide 42*

**10.19** Jak funguje blue/green nasazení?
- A) Verze B se nasadí vedle verze A a poté se provoz přepne na B ✅
- B) Verze B se zpřístupní části uživatelů a poté i zbytku

*Slide 42*

**10.20** Jak funguje canary nasazení?
- A) Verze B dostává kopii reálného provozu, a její odpovědi uživatelé nevidí
- B) Verze B se nejdřív zpřístupní podmnožině uživatelů a poté se plně rozšíří ✅

*Slide 42*

**10.21** Která strategie nasazování umožňuje cílit na konkrétní uživatele podle zadané podmínky?
- A) Canary release
- B) A/B testing ✅

*Slide 42*

**10.22** K čemu slouží přepínače (feature flags)?
- A) Ke zpřístupnění jedné funkcionality nebo skupině lidí bez nového nasazení ✅
- B) K souběžnému provozu dvou verzí aplikace, mezi kterými se přepíná provoz uživatelů

*Slide 43*

**10.23** Co je Chaos Monkey?
- A) Nástroj Netflixu, který náhodně vypíná produkční instance, aby ověřil odolnost systému ✅
- B) Nástroj, který generuje náhodná testovací data a zátěž pro ověření výkonu aplikací

*Slide 44 · doplněno: slide uvádí jen název a logo Netflixu*

**10.24** Co patří mezi doporučení z praxe při zavádění DevOps?
- A) Maximálně izolovaná prostředí, build před releasem a dodávky na míru každému týmu
- B) Maximálně věrná prostředí, denní build a jednoduchý, automatizovaný proces dodávek ✅

*Slide 47*

**10.25** Co je VCS (version control system) a k čemu slouží na cestě kódu do produkce?
- A) Systém uchovávající historii změn zdrojového kódu, ze které lze obnovit kteroukoli verzi, např. Git nebo SVN (Subversion) ✅
- B) Úložiště sestavených balíků (repozitář artefaktů), ze kterého lze kteroukoli verzi aplikace znovu nasadit, např. Nexus

*Slide 34 · doplněno: slide uvádí jen zkratku VCS (verzovací systémy viz přednáška 11, slide 34 a 39)*

**10.26** Co je quality gate v deployment pipeline?
- A) Schvalovací krok, v němž manažer kvality po prostudování reportů (testy, nálezy) pustí build dál jen svým podpisem
- B) Automatická kontrola, která build propustí dál jen při splnění předem daných kritérií (testy, statická analýza) ✅

*Slide 34 · doplněno: slide uvádí jen název „Quality Gate“ (SonarQube viz slide 46)*

**10.28** Co je stage (staging) prostředí a kde v pipeline leží?
- A) Předprodukční prostředí co nejvíc podobné produkci (konfigurace, data), kde se verze naposledy ověří před nasazením (např. akceptační test) ✅
- B) Prostředí co nejvíc podobné počítači vývojáře, kde se rozpracovaný kód zkouší před odevzdáním do VCS (version control system), např. unit testy

*Slide 34 · doplněno: slide uvádí jen název „xStage Env.“ a význam „x“ nevysvětluje (předprodukční prostředí viz slide 5)*

**10.29** Co znamená zkratka CI/CD?
- A) Continuous Integration / Continuous Delivery nebo Deployment (průběžná integrace a průběžné dodávání či nasazování) ✅
- B) Code Inspection / Code Development nebo Deployment (průběžná kontrola kódu a průběžný vývoj či nasazování)

*Slide 2*

**10.30** Co znamená zkratka TTM v přínosech DevOps?
- A) Total Time of Maintenance (celková doba údržby systému za rok)
- B) Time To Market (doba od požadavku po nasazení do provozu) ✅

*Slide 22 · doplněno: slide uvádí jen zkratku*

**10.31** Čím se liší Continuous Delivery a Continuous Deployment?
- A) Delivery: změna je připravena k nasazení, ale do produkce ji pouští člověk; Deployment: nasazení do produkce proběhne automaticky po průchodu pipeline ✅
- B) Delivery: změna se do produkce nasadí až po ručním testování; Deployment: změna se do produkce pouští ručně po schválení manažerem

*Slide 31 · doplněno: slide ukazuje jen rozsah kroků (po Release, po Deploy)*

**10.32** Co znamená zkratka SaaS?
- A) Server as a Service (pronájem serveru včetně správy operačního systému)
- B) Software as a Service (software poskytovaný jako služba přes internet) ✅

*Slide 7 · doplněno: slide uvádí jen zkratku*

**10.33** Co znamená zkratka PaaS?
- A) Platform as a Service (platforma pro vývoj a provoz aplikací bez správy infrastruktury) ✅
- B) Package as a Service (balíčkovací systém pro distribuci knihoven a jejich verzí)

*Slide 7 · doplněno: slide uvádí jen zkratku*

**10.34** Co je provoz on-premise?
- A) Provoz na vlastní infrastruktuře organizace umístěné v datovém centru poskytovatele (colocation)
- B) Provoz na vlastní infrastruktuře organizace, ne v cloudu (např. vlastní datové centrum) ✅

*Slide 7 · doplněno: slide uvádí jen název*

**10.35** Co je continuous integration?
- A) Časté slučování změn vývojářů do společné větve s automatickým sestavením a testy ✅
- B) Trvalé propojení aplikace s okolními systémy a sledování jejich rozhraní v provozu

*Slide 19 · doplněno: slide ukazuje jen schéma*

**10.36** Co je deployment pipeline?
- A) Řada serverů, na které se hotová verze nasazuje postupně jeden za druhým
- B) Vývojový cyklus rozložený na malé automatizované kroky od změny po provoz ✅

*Slide 17*

**10.37** Co je ramped nasazení?
- A) Verze B se zavádí postupně a po částech nahrazuje běžící verzi A ✅
- B) Verze B dostává postupně rostoucí umělou zátěž, než nahradí verzi A

*Slide 42*

**10.38** Co je shadow nasazení?
- A) Verze B běží v záloze vedle verze A a provoz převezme, když A selže
- B) Verze B dostává kopii reálného provozu a odpovědi uživatelům neovlivňuje ✅

*Slide 42*

**10.39** Které strategie nasazování nové verze se rozlišují?
- A) Recreate, ramped, blue/green, canary, A/B testing a shadow ✅
- B) Recreate, rollback, blue/green, canary, smoke testing a hotfix

*Slide 42*

**10.40** Jak funguje recreate nasazení?
- A) Verze B se vytvoří vedle verze A, přepne se provoz a A se zruší
- B) Verze A se ukončí a teprve potom se na její místo nasadí verze B ✅

*Slide 42*

**10.41** Jaké modely cloudových služeb se rozlišují a co v nich zákazník dostává jako službu?
- A) IaaS (infrastrukturu), PaaS (platformu pro aplikace) a SaaS (hotový software) ✅
- B) IaaS (integraci systémů), PaaS (balíčky knihoven) a SaaS (správu serverů)

*Slide 7 · doplněno: slide uvádí jen „Cloud (SaaS, PaaS, …)“*

**10.42** Co zákazník dostává jako službu v modelu IaaS (Infrastructure as a Service)?
- A) Hotovou aplikaci přes internet, kterou si zákazník jen nakonfiguruje a používá dál
- B) Infrastrukturu: virtuální servery, úložiště a sítě, na kterých si zákazník nasazuje systémy ✅

*Slide 7 · doplněno: slide uvádí jen „Cloud (SaaS, PaaS, …)“*

**10.43** Co je release (build)?
- A) Dokument s popisem instalace a změn, který se předává provozu spolu s dodávkou
- B) Sestavená a otestovaná verze software připravená k předání nebo nasazení ✅

*Slide 13 · doplněno: slide uvádí jen název*

**10.44** Co je oprava buildu (patch)?
- A) Malá dodávka, která opravuje chybu v existující verzi, bez nasazení celé nové verze ✅
- B) Celá nová verze software, která nahrazuje předchozí build

*Slide 13 · doplněno: slide uvádí jen název*

**10.45** Co musí plán release postihnout minimálně?
- A) Rozpočet projektu, složení týmu, výběr technologií a harmonogram sprintů
- B) Celkový proces, klíčové milníky, dopady na okolní systémy a prerekvizity i kvalitativní nároky ✅

*Slide 12*

**10.46** Co je daily build?
- A) Každodenní automatické sestavení aplikace z aktuálního kódu a jeho základní ověření ✅
- B) Denní nasazení nové verze do produkce pro všechny uživatele

*Slide 19 · doplněno: slide uvádí jen název*

**10.47** Co je provisioning v DevOps?
- A) Správa verzí zdrojového kódu a jeho změn mezi vývojáři
- B) Automatické zřízení a připravení prostředí (servery, sítě, závislosti) podle popisu ✅

*Slide 20 · doplněno: slide uvádí jen název*

**10.48** Co je configuration management v DevOps?
- A) Správa a automatizované nasazování konfigurace systémů, aby byla konzistentní a opakovatelná ✅
- B) Evidence změn požadavků a jejich schvalování v procesu řízení změn

*Slide 20 · doplněno: slide uvádí jen název*

**10.49** Co je build automation?
- A) Automatizace nasazení aplikace na všechna prostředí jedním kliknutím
- B) Automatizace sestavení aplikace ze zdrojového kódu včetně závislostí, např. nástrojem Maven ✅

*Slide 20 · doplněno: slide uvádí jen název*

**10.50** Co je statická analýza kódu?
- A) Automatická kontrola zdrojového kódu bez jeho spuštění, např. na chyby a porušení pravidel ✅
- B) Měření výkonu aplikace při pevně daném počtu uživatelů

*Slide 20 · doplněno: slide uvádí jen název*

**10.51** Co je monolit?
- A) Sada malých nezávislých služeb, které se nasazují samostatně
- B) Aplikace nasazovaná jako jeden celek, ve kterém jsou všechny části propojené ✅

*Slide 24 · doplněno: slide uvádí jen název*

**10.52** Co jsou mikroslužby (microservices)?
- A) Sada malých nezávislých služeb, které se nasazují samostatně ✅
- B) Aplikace nasazovaná jako jeden celek, ve kterém jsou všechny části propojené

*Slide 25 · doplněno: slide uvádí jen název*

**10.53** Co znamená self-service v souvislosti s DevOps?
- A) Uživatelé aplikace si sami opravují chyby bez podpory dodavatele
- B) Tým si prostředí a nasazení zajišťuje sám bez čekání na jiná oddělení ✅

*Slide 22 · doplněno: slide uvádí jen název*

**10.54** Proč rozšířit aplikaci o monitoring z pohledu business?
- A) Nahradí testování, protože chyby se zjistí z chování uživatelů
- B) Odhalí chyby aplikace i chybná byznysová rozhodnutí a data lze využít v Data Science ✅

*Slide 29*

**10.55** Co je GitHub Flow?
- A) Jednoduchý postup práce s větvemi: feature větev, pull request, review, merge do hlavní větve a nasazení ✅
- B) Postup, v němž se vývoj vede v jedné větvi a verze se označují štítky podle release

*Slide 37 · doplněno: slide ukazuje jen ilustraci*

---

## 11 Dokumentace, konfigurační řízení

Soubor: `přednášky/11_DocumentationConfigurationManagement.pdf`

**11.1** Proč psát dokumentaci?
- A) Aby dokumenty zákazníkovi doložily, že projekt probíhal podle schválené metodiky, a prošel audit
- B) Člověk zapomíná, dokumenty ne; je komunikačním prostředkem, záznamem dohod a zdrojem informací ✅

*Slide 4*

**11.2** Jaká je standardní klasifikace dokumentace?
- A) Metodická, procesní a produktová ✅
- B) Uživatelská, správní a technická

*Slide 5*

**11.3** Co popisuje procesní dokumentace?
- A) Proces vývoje a údržby konkrétního SW produktu: plány, odhady, zprávy a pracovní dokumenty ✅
- B) Dokumentovaný souhrn doporučených postupů a procesů tvorby SW pro organizaci

*Slides 5, 8*

**11.4** Jaký je typický problém metodické dokumentace?
- A) Jak propagovat změny v metodikách mezi týmy ✅
- B) Že zastarává stejně rychle jako pracovní dokumenty

*Slide 6*

**11.5** Co dělat s procesní dokumentací po skončení vývoje?
- A) Uchovat zpravidla celou procesní dokumentaci včetně pracovních dokumentů jako archiv pro případný audit
- B) Plány, odhady a zprávy uchovat jako know-how pro příští plánování; pracovní dokumenty často není nutné ✅

*Slide 9*

**11.6** Co patří do systémové (ne uživatelské) produktové dokumentace?
- A) Dokumenty introductory manual, functional description, system reference manual a administrator’s manual
- B) Specifikace, architektura, design, zdrojový kód s komentáři, validační dokumenty a dokumenty údržby ✅

*Slide 10*

**11.7** Jak rychle se má měnit produktová dokumentace?
- A) Stejně rychle jako aplikace, kterou popisuje ✅
- B) Méně rychle než aplikace, po větších releasech

*Slide 10*

**11.8** Co potřebují nezkušení uživatelé?
- A) Screenshoty, detailní postupy, typické scénáře a dokument pro nováčka ✅
- B) Popis funkcí a chybových hlášení, abecední rejstřík a instalační návod

*Slide 11*

**11.9** Proč je udržet dokumentaci konzistentní netriviální?
- A) Protože dokumentace vzniká v různých nástrojích a formátech, takže je nutné hlídat konzistentní převody mezi nimi
- B) Protože dokumentace nabízí mnoho pohledů na systém, které se v mnohém překrývají a musí zůstat konzistentní ✅

*Slide 13*

**11.10** Co platí pro formu dokumentace?
- A) Čím volnější text (např. e-maily), tím snáz se mění; z takového textu lze generovat i dokumentaci a kód
- B) Čím větší strukturovanost (až po model), tím víc je rozmyšleno dopředu; z modelu lze generovat i dokumentaci a kód ✅

*Slide 14*

**11.11** Jaké jsou možnosti, když se upravuje existující dokumentace?
- A) Nový dokument popisující úpravu, nebo aktualizace stávající dokumentace po úpravě ✅
- B) Zápis úprav do commit zpráv, nebo aktualizace dokumentů až při větším releasu

*Slide 17*

**11.12** Co pomáhá orientaci v rychle rostoucí dokumentaci?
- A) Jeden souhrnný dokument pro celý systém, společný jazyk, revize po releasu a fulltext
- B) Jednotné šablony a jazyk, logická struktura, jasné místo uložení, generátory a rozcestník ✅

*Slide 18*

**11.13** Co je přístup „dokumentace jako první“ (Apiary.io)?
- A) Nejdřív se sepíše dokumentace (specifikace i design) celého systému a po schválení začne implementace
- B) API (Application Programming Interface) se nejdřív popíše a podle popisu se pak implementuje ✅

*Slides 21–23*

**11.14** Vyžaduje agilní vývoj dokumentaci?
- A) Ano: manifest upřednostňuje fungující software před obsáhlou (comprehensive) dokumentací, ne před dokumentací jako takovou ✅
- B) Ne, manifest dává přednost fungujícímu software (working software) před dokumentací, takže ji nevyžaduje

*Slide 24*

**11.15** Co je softwarová položka?
- A) Jakákoli identifikovatelná část SW produktu, která už byla schválena k dodání uživateli
- B) Jakákoli identifikovatelná část SW produktu v průběžném nebo konečném stadiu vývoje ✅

*Slide 31*

**11.16** Co je změnové řízení?
- A) Požadavek na změnu funkcionality vzhledem k dohodnutému řešení ✅
- B) Evidence a verzování změn, které už byly v softwarových položkách provedeny

*Slide 31*

**11.17** Co je smyslem konfiguračního řízení?
- A) Nastavení a zálohování parametrů prostředí a konfiguračních souborů pro všechna nasazení a provozované verze
- B) Identifikovat, evidovat a řídit SW položky, zajistit jejich integritu a to, že se použijí jen schválené položky a změny ✅

*Slide 32*

**11.18** Jak má vypadat jednotný název souboru dokumentu v konfiguračním řízení?
- A) `YYYY-MM-DD_Unit-ProjectID-AreaID-version.extension`, s verzí shodnou s hlavičkou dokumentu ✅
- B) `ProjectID_AreaID_Unit_YYYYMMDD.extension`, s verzí v hlavičce dokumentu místo v názvu

*Slide 33*

**11.19** Co v sémantickém verzování (semver) znamená zvýšení MAJOR verze?
- A) Nekompatibilní změnu API (Application Programming Interface), kterou musí převzít i závislé systémy ✅
- B) Rozsáhlou novou funkcionalitu API (Application Programming Interface), která je zpětně kompatibilní

*Slide 34 · doplněno: slide jen odkazuje na semver.org*

**11.20** Na jakou otázku odpovídá verzovací systém?
- A) Co platilo v čase T, tedy jaký byl stav položek tehdy ✅
- B) Co běží na prostředí P, tedy jaká verze je tam nasazená

*Slide 34*

**11.21** Jakými prostředky se technicky realizuje kontrola verzí?
- A) Revision number, tag a branch ve verzovacím nástroji, např. Git nebo SVN (Subversion) ✅
- B) Commit message, fork a changelog ve verzovacím nástroji, např. Git nebo SVN (Subversion)

*Slide 39*

**11.22** Co musí minimálně zajistit plán konfiguračního řízení?
- A) Znám autory artefaktů, vím, kolik práce se na funkcionalitě vykázalo, a umím odhadnout pracnost dalších změn
- B) Znám stav artefaktů, vím, podle jakého zadání a vstupů funkcionalita vznikla, a umím zreprodukovat provedené změny ✅

*Slide 46*

**11.23** Kdy se typicky ověří, zda konfigurační řízení funguje?
- A) Při auditu před releasem, kdy se kontroluje shoda verzí v dokumentaci
- B) Při havárii či selhání: vychází se ze stavu zálohy a aplikují se změny ✅

*Slide 47*

**11.24** Co je potřeba umět kvůli souběžným verzím SW produktu?
- A) Pracovat souběžně na více verzích a prostředích, např. vývoj příští verze a oprava produkce ✅
- B) Pracovat souběžně na více verzích v jedné společné větvi, např. vývoj i oprava produkce naráz

*Slide 49*

**11.25** Co znamená zkratka SCM v softwarovém inženýrství?
- A) Software Change Monitoring (sledování změn v software)
- B) Software Configuration Management (konfigurační řízení software) ✅

*Slides 35, 49*

**11.26** Co znamená zkratka ITSM v souvislosti s konfiguračním řízením?
- A) IT Service Management (řízení IT služeb) ✅
- B) IT System Modeling (modelování pro řízení IT)

*Slide 36 · doplněno: slide uvádí jen „ITIL / ITSM“*

**11.27** Co znamená zkratka SWEBOK?
- A) Software Engineering Benchmark of Knowledge (srovnávací test znalostí softwarových inženýrů)
- B) Software Engineering Body of Knowledge (souhrn znalostí oboru softwarového inženýrství) ✅

*Slide 35 · doplněno: slide uvádí jen zkratku*

**11.28** Co znamená zkratka CMS u nástrojů pro dokumentaci?
- A) Content Management System (systém pro správu obsahu, např. Confluence) ✅
- B) Code Management System (systém pro správu zdrojového kódu, např. Git nebo Mercurial)

*Slide 14 · doplněno: slide uvádí jen zkratku*

**11.29** Co je sémantické verzování (semver)?
- A) Číslování verzí ve tvaru MAJOR.MINOR.PATCH, které se zvyšuje podle povahy změny (nekompatibilní, nová funkce, oprava) ✅
- B) Číslování verzí ve tvaru MAJOR.MINOR.PATCH, které se zvyšuje podle objemu odpracované práce (velká, střední, malá)

*Slide 34 · doplněno: slide jen odkazuje na semver.org*

**11.30** Co je revision number ve verzovacím systému?
- A) Identifikátor jedné uložené změny v repozitáři, který přidělí verzovací systém při commitu (např. r1042 v SVN (Subversion)) ✅
- B) Číslo vydané verze ve tvaru MAJOR.MINOR.PATCH, které tým při vydání zapíše do verzovacího systému (např. 2.4.1)

*Slide 39 · doplněno: slide uvádí jen název „revision number“ mezi prostředky kontroly verzí*

**11.31** Co popisuje metodická dokumentace?
- A) Obecný způsob tvorby software, tedy praktiky a postupy společné pro projekty ✅
- B) Metody tříd a postupy v kódu konkrétního produktu, které využívají vývojáři

*Slides 5–6*

**11.32** Co popisuje produktová dokumentace?
- A) Hotové produkty třetích stran, které projekt používá, a podmínky jejich licencí
- B) Vyvíjený softwarový produkt pro potřeby uživatelů, správců a jeho údržby ✅

*Slides 5, 10*

**11.33** Co je tag ve verzovacím systému?
- A) Pojmenované označení konkrétní revize, např. verze vydané zákazníkovi ✅
- B) Štítek commitu s číslem požadavku, např. pro dohledání souvisejících změn

*Slide 39 · doplněno: slide uvádí jen název*

**11.34** Co je branch ve verzovacím systému?
- A) Samostatná kopie repozitáře na jiném serveru, kterou spravuje jiný tým
- B) Samostatná linie změn v repozitáři, kterou lze vyvíjet nezávisle na ostatních ✅

*Slide 39 · doplněno: slide uvádí jen název*

**11.35** Co patří do uživatelské produktové dokumentace?
- A) Úvodní a referenční příručka, popis funkcí a dokumenty k instalaci, správě a integraci systému ✅
- B) Úvodní příručka, popis funkcí, byznysové zadání, validační dokumenty a dokumenty údržby systému

*Slide 10*

**11.36** Co jsou schedules v procesní dokumentaci?
- A) Plány a odhady používané k odhadům a řízení softwarového procesu ✅
- B) Přehledy o užívání prostředků během vývoje, např. dosažená pracnost a plnění termínů

*Slide 8*

**11.37** Co jsou reports (zprávy) v procesní dokumentaci?
- A) Plány a odhady používané k odhadům a řízení softwarového procesu
- B) Přehledy o užívání prostředků během vývoje, např. dosažená pracnost a plnění termínů ✅

*Slide 8*

**11.38** Co jsou working papers (pracovní dokumenty) v procesní dokumentaci?
- A) Dokumenty, které bývají hlavním komunikačním prostředkem mezi týmem a vedením a rychle zastarávají ✅
- B) Přehledy o užívání prostředků během vývoje, např. dosažená pracnost a plnění termínů

*Slide 8*

**11.39** Co potřebují zkušení uživatelé?
- A) Screenshoty, detailní postupy a typické případy užití
- B) Seznam funkcí a jejich popis ✅

*Slide 11*

**11.40** Co by měla obsahovat struktura dokumentu?
- A) Identifikaci projektu a dokumentu, autora a schvalovatele, verzi s historií, distribuční seznam a stupeň důvěrnosti ✅
- B) Datum vzniku, jméno vedoucího projektu, počet stran a seznam použitých nástrojů

*Slide 17*

**11.41** Co je softwarový produkt?
- A) Libovolný program, který tým vytvořil, bez související dokumentace a dat
- B) Úplný soubor programů, postupů, související dokumentace a dat určený k dodání uživateli ✅

*Slide 31*

**11.42** Je konfigurační řízení totéž co konfigurace systému?
- A) Ne, řídí softwarové položky a jejich verze, ne nutně nastavení systému ✅
- B) Ano, jde o správu parametrů a nastavení systému na všech prostředích

*Slide 32*

**11.43** Co znamená zvýšení MINOR verze v sémantickém verzování?
- A) Nekompatibilní změnu API (Application Programming Interface), kterou musí převzít i závislé systémy
- B) Novou zpětně kompatibilní funkci ✅

*Slide 34 · doplněno: slide jen odkazuje na semver.org*

**11.44** Co znamená zvýšení PATCH verze v sémantickém verzování?
- A) Zpětně kompatibilní opravu chyby ✅
- B) Novou zpětně kompatibilní funkci

*Slide 34 · doplněno: slide jen odkazuje na semver.org*

**11.45** Co je ITIL?
- A) Norma pro certifikaci kvality softwarových produktů
- B) Soubor osvědčených postupů pro řízení IT služeb ✅

*Slide 36 · doplněno: slide uvádí jen název „ITIL / ITSM“*

**11.46** Co musí obsahovat definovaný proces řízení změn?
- A) Odpovědnosti, přechodové stavy změny a vazbu na zadání a na kontrolu verzí ✅
- B) Schvalovatele změn, termín nasazení a archiv zápisů ze schůzek

*Slide 41*

**11.47** Proč je v konfiguračním řízení důležité rozlišovat typy SW položek?
- A) Všechny položky se verzují stejným způsobem, takže stačí jeden postup a jeden nástroj bez rozlišení typů
- B) Různé položky (programy, data, schémata, dokumentace) mají různý vývojový cyklus, proto je třeba promyslet, co a jak verzovat ✅

*Slide 49*

**11.48** Proč používat nástroje pro konfigurační řízení?
- A) Ušetří čas a peníze a zpřehlední a zjednoduší konfigurační řízení ✅
- B) Nahradí potřebu definovaného procesu, protože pravidla vynutí sám nástroj

*Slide 50*

---

## 12 Teamleading

Soubor: `přednášky/12_Teamleading.pdf`

**12.1** V čem je role TL (team leader) náročná?
- A) Vyžaduje především technické schopnosti, protože řízení projektu řeší jiná role
- B) Je na střetu managementu a SW engineeringu: musí jít do detailu a zároveň mít nadhled ✅

*Slide 5*

**12.2** Jak se role TL (team leader) promítá do Scrumu?
- A) TL za všechny „vývojáře“ zpravidla odpovídá product ownerovi, který určuje priority a rozsah
- B) Všichni jsou „vývojáři“ v samoorganizujícím se týmu a ideálně má každý člen schopnosti TL ✅

*Slide 7*

**12.3** Co má TL (team leader) oproti PM (project manager) typicky navíc?
- A) Detailní znalost projektu, přímou účast na projektových činnostech a menší tým (do 7 lidí) ✅
- B) Větší tým (20–30 lidí), odpovědnost za rozpočet projektu a menší přímá účast na vývoji

*Slide 12*

**12.4** Co je riziko „rozpolcenosti“ TL (team leader)?
- A) Nejasnost, zda je TL pro tým nadřízený, nebo kolega ✅
- B) Souběžná práce na dvou projektech, kdy nestíhá ani jeden z nich

*Slide 12*

**12.5** Proč TL (team leader) nestačí sledovat projekt jen Ganttovým diagramem?
- A) Neumí zobrazit milníky a termíny úloh, takže z něj nejde poznat, kdy bude projekt hotov
- B) Těžko z něj poznat, zda nic nechybí a jaký je stav větších celků, a těžko se aktualizuje ✅

*Slide 16*

**12.6** Co je WBS?
- A) Work Backlog Sheet (seznam rozpracovaných úkolů s jejich prioritami)
- B) Work Breakdown Structure (hierarchická, stromová dekompozice cíle projektu) ✅

*Slide 17*

**12.7** Co říká pravidlo 100 % u WBS (Work Breakdown Structure)?
- A) WBS pokrývá 100 % práce potřebné k cíli, nic nechybí ✅
- B) Každý člověk musí být na 100 % vytížen úlohami

*Slide 17*

**12.8** Co řeší WBS (Work Breakdown Structure)?
- A) „Jak“: plánuje se postup a pořadí prací
- B) „Co“: plánuje se, co má vzniknout, ne jak ✅

*Slide 17*

**12.9** Jak dlouhé mají být úlohy na nejnižší úrovni WBS (Work Breakdown Structure)?
- A) Dle definice nejvýše 80 h (10 MD, man-day); pro vývoj SW je to moc, limit je 40 h, interně Profinit 16 h ✅
- B) Dle definice nejvýše 160 h (20 MD, man-day); pro vývoj SW je to moc, limit je 80 h, interně Profinit 40 h

*Slide 18*

**12.10** Co má platit pro úlohy na nejnižší úrovni WBS (Work Breakdown Structure)?
- A) Mají mít přiřazeného jednoho zodpovědného člověka, pevný termín dokončení a rozpočet
- B) Lze je odhadnout s přijatelnou mírou rizika, nemá smysl je dál rozkládat a lze je při exekuci měřit ✅

*Slide 18*

**12.11** Úkol odhadnutý na 8,66 MD (man-day) byl hotový za 6,16 MD (o 30 % rychleji). Lze z toho usoudit, že i ostatní úkoly budou o 30 % rychlejší?
- A) Ne, plán se neustále mění a vedoucí týmu na to musí reagovat; jeden úkol nic nedokazuje ✅
- B) Ano, tým pracuje neustále stejně rychle, takže zbylé úkoly stačí odhadnout o tolik níž

*Slide 20*

**12.12** Čím stačí doplnit WBS (Work Breakdown Structure) pro vyhodnocování earned value?
- A) Prioritou úlohy, jménem zodpovědného člověka, rizikovým skóre a odkazem na požadavek v katalogu
- B) Stavem úlohy, odpracovaným časem, aktuálním odhadem do dokončení a termínem dokončení ✅

*Slide 21*

**12.13** Na co si dát pozor při plánování zdrojů?
- A) Na počet lidí a jejich senioritu, tedy poměr zkušených (senior) a nováčků
- B) Na počet lidí vs. úvazek, tedy FTE (Full-Time Equivalent), dovolené, nemoci a svátky ✅

*Slide 22*

**12.14** Co je „šedá zóna“ při práci s rozsahem?
- A) Nejasná hranice toho, co je a co není ve scope (změnový požadavek vs. favour); je potřeba to evidovat ✅
- B) Nejasná hranice toho, kdo v týmu za kterou část scope odpovídá (vývojář vs. analytik); je potřeba to evidovat

*Slide 24*

**12.16** Co se v registru rizik uvádí ve sloupci „Jak zamezit (mitigace)“?
- A) Možné protiopatření, např. dodání služby v termínu nebo mock na straně dodavatele ✅
- B) Smluvní závazek, že riziko nenastane, např. sankce za nedodání služby v termínu

*Slide 27*

**12.17** Které čtyři základní oblasti lze na projektu měřit?
- A) Cost (náklady), Revenue (výnosy), Risk (riziko) a Satisfaction (spokojenost)
- B) Time (čas), Effort (pracnost), Quality (kvalita) a Scope (rozsah) ✅

*Slide 29*

**12.18** Co je velocity?
- A) Počet relativních jednotek, které tým dokončí za iteraci; měří dokončenou práci, ne efektivitu ✅
- B) Míra efektivity týmu v iteraci, podle které lze porovnávat výkonnost týmů mezi sebou

*Slide 31*

**12.19** S čím se v burndown reportu porovnává zbývající práce v čase?
- A) S tím, jak práce ubývala v předchozí iteraci
- B) S ideálním průběhem, jak by měla ubývat ✅

*Slide 33*

**12.20** Proč je potřeba opatrnost, když se testování hodnotí jen podle počtu nalezených chyb?
- A) Bez znalosti týmu testerů nic neříká: 100 chyb od zkušených může být skvělé, od nováčků ne
- B) Bez znalosti protestovanosti nic neříká: 100 chyb při 95 % otestování může být skvělé, při 5 % ne ✅

*Slide 36*

**12.21** Jak se má TL (team leader) bránit přetížení a vyhoření?
- A) Nenechat si naložit (teorém plavajícího osla), vhodně volit odpovědnosti za úlohy, mít zástupce a delegovat ✅
- B) Mít přehled o dění v týmu (jít mu příkladem), být prvním místem pro jeho dotazy a mít zástupce na nepřítomnost

*Slide 39*

**12.23** Co znamená zkratka FTE v plánu zdrojů?
- A) Fixed Time Effort (pevně daná pracnost jako jednotka plánu)
- B) Full-Time Equivalent (plný pracovní úvazek jako jednotka kapacity) ✅

*Slide 22 · doplněno: slide uvádí jen zkratku*

**12.24** Co znamená zkratka CR při práci s rozsahem projektu?
- A) Change Request (změnový požadavek na rozsah projektu) ✅
- B) Cost Reduction (snížení nákladů na rozsah projektu)

*Slide 24 · doplněno: slide uvádí jen zkratku*

**12.25** Co je earned value?
- A) Hodnota odvedené práce, kterou zákazník dodavateli zaplatí po dokončení milníku
- B) Metoda sledování projektu: odvedená práce se porovnává s plánem a s vykázanými náklady ✅

*Slides 20–21 · doplněno: slide earned value nedefinuje*

**12.26** Co je utilizace při plánu zdrojů?
- A) Poměr odhadnuté a vykázané pracnosti hotových úkolů (např. 80 %)
- B) Podíl kapacity člověka využitý na plánovanou práci (např. 80 % z úvazku) ✅

*Slide 22 · doplněno: slide uvádí jen otázku „Co je utilizace?“*

**12.27** Co zobrazuje Ganttův diagram?
- A) Úlohy jako uzly síťového grafu spojené závislostmi, bez měřítka časové osy
- B) Úlohy jako pruhy na časové ose podle jejich začátku, trvání a konce ✅

*Slides 15–16 · doplněno: slidy diagram jen ukazují*

**12.28** Co je user story?
- A) Krátký popis jednoho požadavku z pohledu uživatele: kdo co chce a proč ✅
- B) Vyprávěný popis toho, jak uživatel krok za krokem pracuje se systémem

*Slide 31 · doplněno: slide user stories jen zmiňuje*

**12.29** Co je story point?
- A) Jeden bod zadání v rámci user story, který se musí splnit, aby prošla
- B) Relativní jednotka velikosti položky ve srovnání s ostatními položkami ✅

*Slide 30 · doplněno: slide story points jen zmiňuje*

**12.30** Jaké sloupce má vzorový registr rizik Profinitu?
- A) ID, popis rizika, odpovědnost, termín pro řešení, pravděpodobnost, závažnost, důsledek, mitigace, nahlášeno, aktualizováno a řešení rizika ✅
- B) ID, popis rizika, kategorie, nahlašovatel, pravděpodobnost, náklady na dopad, priorita, mitigace, stav, datum uzavření a poučení z rizika

*Slide 27*

**12.31** Co je TL (team leader)?
- A) Vedoucí malého týmu (do 7 lidí), který se přímo účastní projektových činností a zná projekt do detailu ✅
- B) Vedoucí celého projektu, který řídí rozpočet a komunikaci se zákazníkem, ale do vývoje nezasahuje

*Slides 3, 12 · doplněno: slidy TL nedefinují*

**12.32** Co je favour při práci s rozsahem projektu?
- A) Změnový požadavek formálně schválený zadavatelem s úpravou ceny a termínu
- B) Drobná úprava nad rámec rozsahu provedená jako laskavost zákazníkovi bez změnového řízení ✅

*Slide 24 · doplněno: slide uvádí jen „CR vs Favour“*

**12.33** Co je riziko v projektovém řízení?
- A) Ohrožení projektu, ceny, termínu, kvality nebo business case, které může nastat ✅
- B) Problém, který už nastal a ohrožuje plnění cílů projektu

*Slide 26*

**12.34** Čím se liší riziko a issue?
- A) Riziko už nastalo a řeší se; issue je možný problém, který teprve může nastat
- B) Riziko je možný problém, který teprve může nastat; issue už nastal a řeší se ✅

*Slide 26 · doplněno: slide uvádí jen „Riziko x Issue“*

**12.35** Co je burndown report?
- A) Graf zbývající práce v čase porovnávaný s ideálním průběhem jejího ubývání ✅
- B) Graf počtu nalezených chyb v čase porovnávaný s plánovaným počtem

*Slide 33 · doplněno: slide uvádí jen název*

**12.36** Co je resolution time?
- A) Doba od nahlášení problému do předání první informace o stavu řešení
- B) Doba od nahlášení problému do jeho vyřešení ✅

*Slide 34 · doplněno: slide uvádí jen název*

**12.37** Co je status report?
- A) Pravidelný přehled stavu projektu pro vedení nebo zákazníka: postup, rizika, problémy a další kroky ✅
- B) Záznam odpracovaných hodin jednotlivých členů týmu za sledované období

*Slide 37 · doplněno: slide ukazuje jen ukázku*

**12.38** Co je protestovanost?
- A) Podíl testů, které skončily chybou, z provedených testů
- B) Podíl plánovaného testování, který už byl proveden ✅

*Slide 36 · doplněno: slide pojem nedefinuje*

**12.39** Co říká teorém plavajícího osla?
- A) Člověk si nemá nechat naložit víc práce, než unese, jinak se přetíží a „utopí“ ✅
- B) Nejlepší technik se má stát vedoucím, protože unese nejvíc práce celého týmu

*Slide 39 · doplněno: slide uvádí jen název teorému*

**12.40** Která základní pravidla platí pro tvorbu WBS (Work Breakdown Structure)?
- A) Pravidlo 100 %, nepřekrývání obsahu úloh, plánování činností (ne vstupů) a úroveň detailu
- B) Pravidlo 100 %, nepřekrývání obsahu úloh, plánování vstupů (ne činností) a úroveň detailu ✅

*Slide 17*

**12.41** Co říká u WBS (Work Breakdown Structure) pravidlo o nepřekrývání obsahu úloh?
- A) Tatáž práce není ve dvou úlohách ✅
- B) Úlohy se časově nepřekrývají, takže neběží souběžně

*Slide 17 · doplněno: slide uvádí jen větu „Obsah úloh se nepřekrývá“*

**12.42** Co je plán zdrojů?
- A) Seznam úloh WBS (Work Breakdown Structure) s odhadem pracnosti a pořadím jejich provedení
- B) Rozvrh kapacit lidí vůči WBS (Work Breakdown Structure), odhadu, harmonogramu a milníkům, ze kterého je vidět, zda se projekt stihne ✅

*Slides 22–23 · doplněno: slidy uvádějí jen otázky*

**12.43** Co je milník (milestone) v projektu?
- A) Klíčový bod projektu, např. dodání nebo schválení významného výstupu ✅
- B) Úloha na nejnižší úrovni WBS (Work Breakdown Structure) s odhadem do 16 hodin

*Slide 23 · doplněno: slide uvádí jen slovo „milníky“*

