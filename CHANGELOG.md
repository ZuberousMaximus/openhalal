# Changelog

## halal-finder branch (2026-12-20)

Rulings this branch uses for Halal Finder (a family app that follows the Hanafi view where scholars differ); both
engines implement them, and `tests/cases.json` marks the older cases whose result changed with "[halal-finder: Hanafi view]".

- A vegetarian or vegan label (`en:vegetarian`, `en:vegan`, `en:v-label-vegetarian`; never `en:non-vegetarian`)
  clears additives that may be of animal origin (E471, E481, ...).
- A kosher or pareve label (`kosher`, `casher`, `koosjer`, `pareve`, `parve`) or "kosher gelatine" in the list
  clears meat, fat, gelatine, collagen, rennet and those additives; alcohol, pork and other haram words still count.
- Accepted: rennet (plain, animal or calf; never from pigs; pepsin and lipase stay doubtful), cheese enzymes,
  shellac (E904) and ethanol of unstated origin in small amounts (flavour carriers, vanilla extract). A spirit's
  flavouring (*rommiaromi*) and alcohol named after wine (*Weingeist*) stay doubtful.
- New: shellfish and other sea creatures that are not fish (crab, lobster, mussels, oysters, squid, shrimp) are
  doubtful in English, French and Dutch, unless named only in allergy advice ("may contain crustaceans");
  insects (crickets, mealworms; not locusts), snails and frogs are haram; horse meat is doubtful.
- Carmine (E120) is haram.
- More codes that may be of animal origin: E478, E479b, E632-E634, E640 (and the word glycine, not *Glycine max*),
  E1101, E1104, E1517; E1510 counts as ethanol. "Mono- and diglycerides of vegetable fatty acids" (English, Dutch,
  German, French) is plant-based unless animal fat is named next to it.

## 0.4.3

- The README shows how to check a product by its Open Food Facts barcode in Python and JavaScript, thanks to @suprio-dev (#139).
- German *ganzen* (whole: *aus dem ganzen Korn*, *ganzen Mandeln*, *im Ganzen*, *beim Ganzen*) is no longer read as Dutch *ganzen* (geese); Dutch geese stay meat (doubtful), thanks to @Harini-S-19 (#141).
- More German and Austrian fruit spirits are alcoholic drinks: fruit brandies and *Geist* (*Zwetschkenbrand*, *Birnbrand*, *Vogelbeerbrand*, *Edelbrand*, *Marillen-Brand*, *Williams-Christ-Brand*, *Marillenbrandfüllung*, *Aprikosengeist*, *Sanddorngeist*), *Spirituose*, *Inländerrum*, fruit *Wasser* (*Mirabellenwasser*, *Chriesiwasser*) and *Sliwowitz*; *Marillenbrandaroma* and *Kirschbrandaromen* are alcohol flavourings (doubtful). *Brandteig*, *Branntweinessig*, *Mineralwasser* and *begeistert* stay clean (follow-up to #134).
- German fruit brandies and grain spirits (*Marillenbrand*, *Pflaumenbrand*, *Kornbrand*, *Weizenfeindestillat*, *Getreidedestillat*, *Doppelkorn*…) are alcoholic drinks; *Brandteig*, *Branntweinessig* and aromatic distillates stay clean, and *aus dem vollen Weizenkorn* (whole wheat grain) is not read as a spirit (issue #80), thanks to @garima72 (#134).
- Dutch wine compounds (*wijnextract*, *wijnpoeder*, *wijnreductie*, *wijnmarinade*, *wijnalcohol*) are found as wine; *wijnazijn*, *wijnsteenzuur*, vine leaves, grapes and other wine look-alikes stay clean (issue #79), thanks to @lakshyajain-dev (#132).
- Spanish *ginebra* (gin) and *Oporto* (port wine) are alcoholic drinks and Mexican *grenetina* is gelatin; *fabricado en Oporto* or *en Ginebra* (place of manufacture) stays clean (issue #84), thanks to @CoderSoham345 (#123).
- French biscuits *fourrés à la crème de cacao* have a cocoa cream filling, not the liqueur; *crème de cacao* alone and biscuits soaked or flavoured with it (*imbibés*, *arrosés*, *parfumés*) stay haram (issue #91), thanks to @lakshyajain-dev (#121).
- Bengali: pork, pork gelatin, alcoholic drinks and alcohol are found, thanks to @saptarsijana8 (#124).
- Hindi (Devanagari): pork, pork gelatin, alcoholic drinks, alcohol and animal fat are found (issue #44), thanks to @AdityaxDeore (#133).
- French *alcool viticole* and *alcool vinique* (wine alcohol) are haram, thanks to @sakcham-goyal (#131).
- Spanish, Portuguese and Italian ham and bacon flavourings (*aroma de jamón*, *aroma de presunto*, *aroma di prosciutto*…) are pork flavourings (doubtful), thanks to @lakshyajain-dev (#125).
- Dutch *runderspek* and *lamsspek* (beef and lamb bacon) are meat, not pork (issue #101), thanks to @mahammedyusuf-ai (#109).
- Arabic: لا يوجد (there is no) is a negation, and only a subject or an unconditional adverb may stand between يحتوي and على, so إلا، سوى (only, except) keep the item (issue #89), thanks to @assemsabry (#108).
- E471/E472 labelled as palm, sunflower, soy, rapeseed or vegetable-oil origin is recognised as plant origin (also in Arabic, من أصل نباتي); a mixed or animal origin stays doubtful, thanks to @sakcham-goyal (#118).
- Turkish pork and alcohol disclaimers (Alkol, domuz yağı ve türevleri katılmamıştır; hiçbir domuz ürünü içermez) are read as negations, while pork listed before an alcohol disclaimer stays haram, thanks to @hunkyukang (#119).
- Arabic glycerin (جليسرين، غليسرين) is doubtful and plant glycerin (جلسرين نباتي) stays clean, thanks to @hunkyukang (#116).
- Italian *ciccioli* and *cicciolata* (pork cracklings) are pork; *ciccioli d'oca* (goose) is meat, so doubtful, and *oca*/*oche* now count as meat (issue #85), thanks to @lakshyajain-dev (#120).
- Spanish, Portuguese and Italian ham and bacon flavourings (*aroma de jamón*, *tempero sabor bacon*, *aroma di prosciutto*) are doubtful like the English and French ones, no longer haram; *jamón serrano* and *bacon* alone stay haram (issue #86).
- Arabic glycerin (جليسرين، غليسرين، جلسرين) is now doubtful unless labelled as plant-derived (issue #115).
- Persian brewed and steeped tea (دم کرده، دمنوش) is no longer read as blood (#111); goose, rabbit, quail, guinea fowl, pheasant, venison and their Dutch names count as meat (#112); US cheese "cultures, enzymes" lists are doubtful like rennet (#113), thanks to @akshj17.
- Persian and Pashto blood (خون، وینه) followed by an Arabic comma was missed; fixed.
- Arabic: E471 written noun first (جليسريدات أحادية وثنائية) or transliterated (مونو وداي جليسريد) is now found, and the plant-origin exception no longer clears an item when an animal source follows, thanks to @elsayedelmandoh (#107).
- Shared cases can check the exact words and rule IDs found by both engines. The validator rejects `\b` next to non-ASCII letters (issue #55), thanks to @hunkyukang (#114).
- English *beer yeast* is brewer's yeast and no longer reads as beer; beer itself, *beer batter* and *beer, yeast* as two ingredients stay haram (issue #102), thanks to @Dani-Google (#106).
- Finnish *gini* (gin) and *punssi* (punsch, an arrack liqueur) are alcoholic drinks; *punssiaromi* is an alcohol flavouring (doubtful), and *inkivääri* (ginger) and *ginseng* stay clean (issue #105), thanks to @wxkesh07 (#110).

## 0.4.2

- Finnish: *liivate* (gelatin), *juoksute* (rennet), *karmiini* (E120) and *mono- ja diglyseridit* are found; *mikrobiologinen juoksute* and plant (*kasviperäinen*) mono- and diglycerides stay clean (issue #97), thanks to @5UM-4N (#98).
- Arabic: لحم (meat) only matches at the start of a word, so acidity regulators (منظم الحموضة) and chickpea flour (دقيق الحمص) are no longer doubtful (issue #90), thanks to @MentalOfCrow (#99). The prefixes ال، و، ب، ف، ك، ل (اللحم، بلحم، للحم، فاللحم…) still count as meat.
- Arabic: glucose syrup spelled شراب الجليكوز، شراب غليكوز or with the Persian kaf, and hazelnut, maltitol and sorbitol syrups are no longer read as an alcoholic drink; a fermented one (المخمر) still is (issue #88), thanks to @MentalOfCrow (#100).
- Dutch *spekjes* (bacon bits) is pork; Italian *salsiccia* and French *boudin blanc* are meat (doubtful). Reported by @allbelab in #61.
- **Important fix.** A vegan or vegetarian imitation no longer erases an alcohol or a doubtful additive written between the claim and the meat word: *vegan red wine sausage*, *vegetarian beer-battered chicken*, *plant-based whisky BBQ chicken* and *végétarien vin saucisses* are haram again, *vegan e120 sausages* and *vegan rennet chicken* doubtful. Vegan does not mean alcohol-free. The imitation now drops only the claim and the meat word and keeps every word between them, so blood, pork cuts, animal fats and additives there count too: *vegan blood sausage*, *vegan gammon ham*, *vegan pancetta sausage* and *vegan schmalz wurst* are haram, *vegan suet sausage* and *vegan e471 chicken* doubtful. *Vegane Blutwurst* and *Likörwurst* are not imitations, and *not vegan ham* or *nicht vegane Salami* is not a vegan claim. *Vegane Hähnchen-Nuggets* and *vegan bacon-style rashers* stay clean.
- Both engines read the modifier letter capital S (U+A7F1) and the outlined Latin letters and digits (U+1CCD6 to U+1CCF9) as plain letters. Node.js already did through its newer Unicode tables, Python did not, so *꟱chweinefleisch* was haram in JavaScript only. The same holds for the letters of Unicode 14 and 15 that Python 3.10 does not know: the modifier letters capital C, F and Q (U+A7F2 to U+A7F4, *ꟲochon*), Latin Extended-F (U+10780 to U+107BA) and the Cyrillic modifier and subscript letters (U+1E030 to U+1E06D).
- Python CLI: CSV written to stdout (`openhalal --csv products.csv > results.csv`) no longer has a blank row after every row on Windows, and CSV, plain and `--json` output to a file or a pipe is UTF-8, so Arabic, Japanese or Russian ingredients no longer stop it with an encoding error.
- scripts/validate_rules.py also compiles every pattern in Node.js (with the strict `u` flag too) and runs both engines on the texts of tests/cases.json: Python-only syntax (`(?i)`, `\Z`, `\A`, `{,n}`, possessive or atomic groups, `(?P<name>…)`), patterns that match an empty string, Python/JavaScript differences, a rewrite `replace` with any placeholder other than one `{0}`, and `keep` or `group` numbers above the number of groups are rejected. scripts/audit_patterns.py times JavaScript with the flags of js/engine.js and adds 100 kB runs of one- and two-letter words.

- **Review of every merged contribution.** All rules added since 0.3 were re-tested with about 3,300 new adversarial inputs in both engines; the findings below are fixed and each has tests in tests/cases.json.
- **Important fix (Arabic).** The Arabic negation (بدون، خالي من، لا يحتوي على) no longer reaches across a line break: *خالي من الغلوتين* on one line no longer erases *نبيذ* (wine) or *خنزير* (pork) on the next. It also no longer freezes on a long run of أو (or): the scan is now linear.
- **Important fix (Japanese, Korean, Chinese).** A stated alcohol strength (*酒精度*, *アルコール分*, *알코올 도수*) followed by many spaces no longer slows the scan down.
- Arabic: rum, wine and beer with a prefix (*والروم*, *للخمر*, *بالبيرة*), blood (*الدم*, *بلازما الدم*, but not *سكر الدم*), *عرق* (arak), pork gelatin with the plural *الخنازير*, rennet (*إنفحة*), carmine (*كارمين*, *قرمز* as a dye), E471 written in words, animal fat (*دهن حيواني*, *شحوم*) and cured meats (*سلامي*, *مرتديلا*) are found. More plain syrups are cleared (honey, agave, tapioca, grape, cane...), never when the item says fermented, intoxicating or alcohol; in Persian and Pashto, where شراب means wine, a fruit or honey word only clears it with the Arabic article.
- Pashto, Dari and Somali: *پرته* (except) no longer reads as a negation, the Persian *خوگ* (pork) and *خون* (blood) are found, *biir* (beer) and *hilib* (meat) are found, and *سرکه شراب قرمز* (red wine vinegar) stays clean.
- Japanese, Korean and Chinese: sake written alone between separators (*酒／*), rice and barley soju (*쌀소주*), cured pork (*サラミ*, *ペパロニ*, *살라미*, *萨拉米*), more wines and spirits (*ぶどう酒*, *ダークラム*, *果実酒*, *桂花酒*), gelatin (*吉利丁*), animal fats (*牛脂*, *鸡油*, *우지*), meat products, E471 and carmine names, and blood dishes (*毛血旺*) are found. Hemp seed (*햄프씨드*), mushrooms named after pigs (*猪肚菇*), vegetarian ham (*素火腿*), clear negations and fish gelatin no longer give false alarms.
- German, Dutch and Finnish: pork with case endings (*sianlihaa*, *porsaanliha*, *kinkkua*, *pekonia*; issue #93), alcohol (*alkoholi*, *konjakki*, *olutta*, *rommirusinat*; issue #94), blood compounds (*Blutplasma*, *bloedplasma*, *verimakkara*), *Kassler*, Dutch minced meat and sausages (*half-om-half gehakt*, *rookworst*), *Vollmalzbier*, *Pils*, French and Italian charcuterie (*andouillette*, *rosette*, *ciauscolo*) and poultry or beef fats are found. Wine vinegar (*Rotwein-Essig*), rowan berries (*sorbier*), meringue marshmallows (*schuimspekjes*) and pastry *Schweineohren* no longer give false alarms.
- Clearing exceptions: *animal or vegetable mono- and diglycerides* (any language, any order), *E471 (vegetable) or animal* and *non-vegetarian rennet* stay doubtful; only a plant or microbial origin that covers the whole item clears it.

## 0.4.1

- **Important fix.** Open Food Facts marks allergens with underscores (*_vin_ rouge*, *_Schweinefleisch_*, *_bière_*), and those words were not found at all: a sauce with red wine or a chocolate with egg liqueur came out without any warning. An underscore is now read as a space in both engines. Found by running 0.4.0 on about 12,000 real Open Food Facts products. Typing an internal marker such as *arome_alcool_0* in the input no longer reaches the engine either.

## 0.4.0

- E-numbers written with the Arabic letter E (*إي 471*, *اي ١٢٠*) are recognised, thanks to @danlerr (#75).
- Python CLI: `openhalal --csv products.csv` screens a whole catalogue offline and appends verdict, found and rules columns, thanks to @suirindo (#66).
- Pashto gelatin (*جیلاتین*, *د خوګ جیلاتین*) and Pashto explanations, thanks to @flaviomartil (#40).
- E471/E472 (or *mono- and diglycerides*) written with its plant origin right next to it is no longer doubtful when the origin is not in brackets: *E471 of vegetable origin*, *E 471 d'origine végétale*, *mono- et diglycérides d'acides gras d'origine végétale*, *mono and diglycerides of fatty acids of vegetable origin*, *pflanzliche Mono- und Diglyceride*, *plantaardige mono- en diglyceriden* (new exception `plant-emulsifier`, issue #53), thanks to @hemanthexe (#76). It erases only the additive and its origin words: a neighbouring E120, lard, gelatin or alcohol is still found, and a missing, negated, mixed (*vegetable or animal*) or next-ingredient origin (*E471, vegetable oil*) stays doubtful.
- Negation statements erase only a short object followed by a real boundary. "Contains no / does not contain / free from", their French, Spanish, Italian, German and Dutch forms and the Arabic negation cover a few words (any, added, artificial… one word, gelatin, fat, products… "of pork origin", joined by or / nor / أو) and must end at the end of the text, punctuation, a digit, a symbol or emoji, or and / but / with / contains…; anything else is not erased. So "contains no meat other than pork", "ne contient pas d'autre viande que du porc", "no contiene otra carne que cerdo", "لا يحتوي على لحوم سوى لحم الخنزير", "free from preservatives pork" and the "Free From" range name in "Free From Ham & Cheese Sandwich" keep the pork. "Not guaranteed free from" and "cannot guarantee the product does not contain" are not negations, *pork free-roaming / free-farmed* is not pork-free, 黒豚・無添加 and 国産 돼지 무첨가 are pork, and 无添加 / 無添加 negates only alcohol and gelatin. The Japanese negation cannot backtrack exponentially any more ('豚肉'×22 took 4 s) and the vegan-imitation exception is linear ('vegan-'×16,666 took 11 s in JavaScript).
- More alcohol: strength statements (alcoholic strength 5%, A.B.V., alc/vol, % alk., graduación alcohólica, teneur en alcool, アルコール分, 酒精度, 알코올 도수…), *alkoholisch*, *alcoólica*, ethyl alcohol in flavourings, fruit spirits and liqueurs (*alcool de poire*, *Kirschwasser*, *Obstbrand*, *Schnaps*, *Likör*, *jenever*, *triple sec*), grape varieties, Champagner, *vini*, *birre*, Polish, Nordic, Turkish, Indonesian, Chinese (加饭酒, 绍酒, 高粱酒…), Japanese (stand-alone 酒, コニャック…), Korean (탁주, 요리용청주…), Russian, Greek, Arabic (ليكور, مسكرات), Persian (آبجو, الکل) and Pashto words; cider and kvass are doubtful; ginger beer next to a real beer, or "ginger beer, hard", is haram.
- More pork and new rule `blood`: *puerco*, *jabalí*, *cinghiale*, *morcilla*, *'nduja*, *Eisbein*, *Mett*, plurals (*cerdos*, *jamones*, *maiali*), pigskin, Nordic, Polish, Czech, Hungarian, Vietnamese, Russian and Greek words, pork glued to its percentage (Pork87%); blood, black pudding, *boudin noir*, 猪血; suet, dripping, pancreatin, 動物性油脂; E471 written with a Cyrillic Е or as INS No. 471, "emulsifier: 471", confectioner's glaze; US cheese "enzymes" and calf enzymes are doubtful rennet, and microbial rennet next to ovine is no longer cleared.
- Normalisation: HTML entities are decoded and Unicode compatibility forms folded (NFKC: half-width kana, Arabic presentation forms, fullwidth punctuation), Greek tonos, Vietnamese letters, more Arabic marks and Unicode hyphens are folded, a word mixing Latin and Cyrillic look-alikes is read in one script, direction marks are invisible, and a word split by a soft hyphen or across blank lines is joined. Both engines decide that a list is empty with the same character class (a lone BOM, U+001C–U+001F, U+0085 or zero-width space is unknown in both), and JavaScript no longer matches case-insensitively, which let U+1C80 hide сало.

- Three exceptions can no longer hide pork or alcohol. The Arabic negation stops at any word starting with و (and), at مع, لكن, يحتوي, slashes, dashes, brackets, ٫ and Latin text, and ولا (nor) continues it. Ginger, root and birch beer are now doubtful (some are alcoholic) unless the label says non-alcoholic, alcohol-free or 0.0%; they are haram with "alcoholic", "hard", "spiked" or "boozy", or with an alcohol strength next to them (4% vol, ABV, alc., 4°, v/v), and a strength or the word "alcoholic" anywhere in the list is haram on its own (new rule `alcohol-strength`). Microbial and plant rennet is cleared only when nothing in the same item names an animal source, whatever joins them (animal / microbial, calf & microbial, animal, microbial, présure microbienne et animale, tierisches bzw. mikrobielles Lab…). No-break spaces and fullwidth digits are normalised.
- Negation statements cover only their own item. "Contains no / does not contain / free from" (and the new French, Spanish, Italian, German and Dutch forms: *ne contient pas*, *no contiene*, *non contiene*, *frei von*, *bevat geen*) stop at commas, line breaks, brackets, slashes, dashes, + and CJK or Arabic punctuation, and before and, but, with, made, using, contains…; "contains no less than 80% pork" and "does not contain traces of" are not negations. "Sans" needs a word boundary (*artisans porc*), 无添加 means additive-free, not pork-free, and free-range is not free. "No pork or alcohol", "sin cerdo ni alcohol", "ne contient pas de porc", "sans gélatine porcine", 돼지고기 무첨가 and 豚肉・牛肉不使用 are recognised; "lardons sans porc" is meat of unstated origin.
- Many more words: pork (*Speck* and *Schinken* compounds, *Schmalz*, *Spanferkel*, *saucisson*, *rillettes*, *poitrine fumée*, *sanglier*, *panceta*, *tocino*, *salame*, *porchetta*, *porco*, *smalec*, *babi*, wild boar, hog, piglet, 猪, 培根, ベーコン, トンコツ, 돈육, بيكون…), alcoholic drinks (lager, ale, stout, gin, port, bourbon, tequila, vermouth, prosecco, liqueurs, *eau de vie*, *crème de cassis*, *Eierlikör*, *Rumrosinen*, *ron*, *jerez*, *vinho*, *wino*, 红酒, 米酒, 清酒, ワイン, ビール, 맥주, 청주, بيرة, ويسكي…), alcohol (乙醇, エタノール, إيثانول), gelatin and collagen (*Speisegelatine*, *jelatini*), rennet (*Labferment*, rennets, *şirden mayası*), additives written as E-471, INS 471, (471), by name (stearic acid, shellac, bone phosphate, natural red 4) and meat (*Putenfleisch*, sausage, 鶏肉, لحم). New false-alarm fixes: sherry, champagne and Jerez vinegar, date and fruit syrups in Arabic (شراب التمر), fermented milk (حليب مخمر), wine gums, brandy snaps, *Kirsch-Joghurt*, collard greens (コラード), E471 of vegetable origin, marine collagen, fish gelatin in Spanish and Italian, rum and beer flavours.
- Normalisation: accents typed as combining marks, Arabic short vowels and tatweel, footnote marks (¹²³), fullwidth letters, Arabic-Indic digits and Polish, Czech and Romanian letters are folded before matching, and a word split by a soft hyphen, a zero-width character or a hyphen at a line break is read both joined and as printed. Python now matches with ASCII classes like JavaScript, so both give the same answer next to CJK or Arabic text.
- Pashto pork terms (khug, khinzir with Farsi yeh) and Pashto "contains no pork" exceptions, thanks to @Aziz0346 (#41).

- Somali words: *doofaar*, *doonfaar* and *khaansiir* (pig), *hilib* / *baruur* *doofaarka* (pork and lard), *jelatiin* / *jalatiin* (gelatin), *khamri* / *khamro* (wine, alcohol) and *aalkolo* (alcohol), with Somali explanations and tests, thanks to @flaviomartil (#37).
- data/rules.schema.json and scripts/validate_rules.py: the rules file is validated against a JSON schema in CI, with clear error paths, thanks to @bugs0000 (#12).
- Root beer, birch beer and ginger beer are no longer flagged as beer, unless the label says alcoholic, hard, brewed or fermented first, thanks to @allbelab (#62).
- Separator matching is bounded so long or repeated separators can no longer make a rule slow, and scripts/audit_patterns.py times every rule in Python and JavaScript in CI, thanks to @bugs0000 (#43).
- Pashto alcohol terms (*sharab*, *alkol*) and Pashto "alcohol-free" exceptions, with an exception so Arabic syrups (*sharab al-glucose*, corn, fructose, sugar, maple and rice syrup) are not read as wine, thanks to @Aziz0346 (#42).
- Japanese words: pork (*豚*, *ポーク*, *ラード*), alcohol (*アルコール*), gelatin (*ゼラチン*), alcoholic drinks (*洋酒*, *みりん*, *料理酒*) and "not used / free" statements (*不使用*, *フリー*), with Japanese explanations and tests, thanks to @flaviomartil (#38).
- Korean words: pork (*돼지고기*, *돼지*, *돈지*), pork gelatin (*돼지 젤라틴*, *돈피 젤라틴*), gelatin (*젤라틴*), wine and cooking wine (*와인*, *맛술*), alcohol (*알코올*, *알콜*, *주정*), with exceptions for wine vinegar, sugar alcohols, alcohol-free and *돼지감자* (Jerusalem artichoke), thanks to @flaviomartil (#39).
- Microbial, vegetable and non-animal rennet (*mikrobielles Lab*, *présure microbienne*, *cuajo microbiano*…) is no longer doubtful, unless animal or calf rennet is named in the same phrase, thanks to @Furox-Art (#59).
- German compounds ending in wein, bier or schinken (Rotwein, Weizenbier, Kochschinken...) are now found, and kein/keine/keinen count as a negation like ohne (issue #61); poultry, veal, lamb and beef hams (Geflügelschinken, Kalbsschinken, Putenbrustschinken...) stay doubtful, not pork, thanks to @allbelab (#63).
- Arabic "contains no pork", "alcohol-free" and "without" statements (*لا يحتوي على*, *خالي من*, *بدون*) are no longer read as ingredients; the negation only covers its own clause, so the next ingredient is still checked; halal beef gelatin (*جيلاتين بقري حلال*) is recognised, thanks to @elsayedelmandoh (#64).
- Chinese words, simplified and traditional: pork and lard (*猪肉*, *猪油*), alcohol (*酒精*), gelatin (*明胶*), wine, beer and cooking wine (*葡萄酒*, *啤酒*, *料酒*), with exceptions for wine vinegar, hops, brewer's yeast and "contains no" statements (*不含*, *无*), thanks to @flaviomartil (#65).

## 0.3.2

- The npm package now includes the README, so the npm page shows the documentation.

## 0.3.1

- 14 more halal certifier labels from the Open Food Facts taxonomy (AVS, Grande Mosquée de Lyon, SFCVH, HFA, HFCE, IFANCA…), thanks to @trihatmojo (#13).

## 0.3.0

- **Alcohol of unstated origin is now doubtful, not haram.** Wine, beer and spirits stay haram (khamr, no disagreement). Plain "alcohol" or "ethanol" on a label, often a solvent in flavourings, is a point where scholars differ (Hanafi school, MUI and MUIS allow small non-intoxicating amounts of non-khamr ethanol), so OpenHalal now says doubtful and explains why.
- New [SOURCES.md](SOURCES.md): the basis of every rule, with references, and the points where scholars disagree.
- Pork gelatin explanation now mentions the minority view.

## 0.2.0

Checked against about 220,000 real products from Open Food Facts (France, Belgium, Germany, the Netherlands, the UK, southern Europe, the Nordics, North America, Oceania, the Middle East and Asia).

Fixed false alarms:

- **Spirit vinegar** (*vinaigre d'alcool*, *vinagre de alcohol*, alcohol vinegar) was reported as alcohol. It is in about 2.5% of French products (mustard, mayonnaise, pickles).
- **Turkey, chicken and beef charcuterie** (*jambon de dinde*, *bacon de dinde*, *chorizo de pavo*, turkey ham, beef pepperoni) was reported as pork. It is now "doubtful" (meat without certification) or "halal certified" when labelled.
- Chemical alcohols (polyvinyl, benzyl, cetearyl alcohol) are no longer reported as alcoholic drinks.
- Statements such as "contains no pork or alcohol", *ohne Fleisch*, *domuz yağı içermez* are no longer read as ingredients.
- Coconut fat, palm fat and milk fat are no longer "fat of unknown origin".
- Chicken eggs, seaweed "gelatin", gelatin-free and vegan imitations ("bacon-style") are no longer reported as meat or gelatin.
- Brewer's yeast (*lievito di birra* is plain baker's yeast in Italian) is no longer reported as beer.
- Meat flavourings ("bacon seasoning") are now doubtful instead of haram.

Effect on the sample: products labelled vegetarian by Open Food Facts but flagged for meat or gelatin went from 370 to 135 (most of the rest are Open Food Facts labelling errors), halal-labelled products flagged haram from 46 to 15. On 40 randomly drawn products classified haram, all 40 were correct.

22 new test cases come from real products. Shared test suite: 64 cases.

## 0.1.0

First release: rules in 8 languages, Python and JavaScript engines, web demo.
