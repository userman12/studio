# Genera src/data/storia.json (Storia: Mesopotamia ed Egitto). Lancia: python3 scripts/gen_storia.py
import json, pathlib

TEMI = [
    ('s-meso', 'La Mesopotamia, terra tra due fiumi'),
    ('s-mezzaluna', 'Perché proprio la Mezzaluna fertile?'),
    ('s-scrittura', 'La scrittura cuneiforme'),
    ('s-sumeri', 'I Sumeri: città, re e templi'),
    ('s-sumeri-vita', 'I Sumeri: società, cibo e scoperte'),
    ('s-accadi', 'Gli Accadi e Sargon il Grande'),
    ('s-babilonia', 'Babilonia e Hammurabi'),
    ('s-assiri', 'Gli Assiri'),
    ('s-neobab', 'La «rinascita» babilonese'),
    ('s-nilo', "L'Egitto, «dono del Nilo»"),
    ('s-origini', "Le origini dell'Egitto e l'unificazione"),
    ('s-antico-medio', 'Antico regno, Medio regno e Hyksos'),
    ('s-nuovo', 'Il Nuovo regno: tombe, Akhenaton e Nefertiti'),
    ('s-fine', 'Ramesse II e la decadenza'),
]

F1 = 'Cap. 2, §1 · Fra Tigri ed Eufrate'
F46 = 'p. 46 · Società e cultura mesopotamiche'
F46S = 'p. 46 · Il mondo di allora: la scrittura cuneiforme'
F47 = 'p. 47 · I Sumeri'
F47T = 'p. 47 · T3 Hrouda, La storia mesopotamica'
F50 = 'p. 50 · Perché la Mezzaluna fertile ha ospitato le prime civiltà?'
F51 = 'p. 51 · Re e sacerdoti; Palazzo e tempio'
F51Z = 'p. 51 · Luoghi: la ziqqurat e la Torre di Babele'
F52 = 'p. 52 · La società sumerica; Cultura materiale'
F52T = 'p. 52 · T4 Bottéro, Che cosa si mangiava in Mesopotamia?'
F53 = 'p. 53 · Cultura dei Sumeri'
F53A = 'p. 53 · Gli Accadi'
F54 = 'p. 54 · Gli Accadi'
F54B = 'p. 54 · La supremazia di Babilonia'
F55 = 'p. 55 · Il Codice di Hammurabi'
F55S = 'p. 55 · La società babilonese'
F56 = 'p. 56 · Il primato di Marduk; La Mesopotamia dopo Hammurabi'
F57 = 'p. 57 · Gli Assiri'
F58 = 'p. 58 · Assurbanipal; Le ragioni della fine'
F59 = 'p. 59 · La «rinascita» babilonese'
F65 = "Cap. 3, §1 · L'Egitto, «dono del Nilo»"
F66G = "p. 66 · Geostoria: l'Egitto e il Nilo"
F66 = 'p. 66 · Le vicende storiche; La fase predinastica'
F67 = 'p. 67 · La fase protodinastica; Antico regno'
F67D = 'p. 67 · Documenti: Paletta di Narmer e Pietra di Palermo'
F68 = 'p. 68 · Primo periodo intermedio; Medio regno'
F68T = 'p. 68 · Il mondo di allora: Al-Giza e Luxor'
F69 = 'p. 69 · Hyksos; Nuovo regno; Amenofi IV'
F69N = 'p. 69 · Personaggi: Nefertiti'
F70 = 'p. 70 · Hittiti e Popoli del mare'
F71 = 'p. 71 · Le epoche successive: la decadenza'

punti, domande, aperte = [], [], []

def P(t, testo, f): punti.append(dict(id=f'{t}-p{sum(p["temaId"] == t for p in punti) + 1}', temaId=t, texto=testo, fuente=f))

def Q(t, enunciato, giusta, sbagliate, spiegazione, f, nivel='recordar'):
    i = len(domande)
    k = i % 4  # ruota la posizione della risposta giusta
    opz = list(sbagliate); opz.insert(k, giusta)
    domande.append(dict(id=f's-q{i + 1}', temaId=t, enunciado=enunciato, opciones=opz, correcta=k,
                        explicacion=spiegazione, nivel=nivel, fuente=f))

def A(t, domanda, risposta, f): aperte.append(dict(id=f's-a{len(aperte) + 1}', temaId=t, domanda=domanda, risposta=risposta, fuente=f))

# ---------- 1. Mesopotamia ----------
t = 's-meso'
P(t, "**Mesopotamia** è un nome greco che vuol dire «**terra in mezzo ai fiumi**» (mésos = in mezzo, potamós = fiume). È la regione dell'Asia tra i fiumi **Tigri** ed **Eufrate**, più o meno l'attuale **Iraq**, e fa parte della **Mezzaluna fertile**.", F1)
P(t, "Era una terra **fertile**, per questo è sempre stata meta di **migrazioni e invasioni** dei popoli vicini.", F1)
P(t, "Le civiltà nate lungo i fiumi (come quella mesopotamica e quella egizia) si chiamano **civiltà potamiche** o **idrauliche**: sono cresciute grazie alla capacità di sfruttare l'acqua dei fiumi.", F1)
P(t, "Tra **maggio e giugno** Tigri ed Eufrate straripano e lasciano sul terreno il **limo**, un fango che rende la terra adatta alle **graminacee**: frumento, miglio e soprattutto **orzo**.", F1)
P(t, "Dalla fine del **IV millennio a.C.** i **Sumeri**, abitanti della bassa Mesopotamia, capirono che potevano trattenere l'acqua per irrigare anche nei periodi di siccità: costruirono **dighe, canali e depositi d'acqua**.", F1)
P(t, "Conseguenze del controllo delle acque. **Tecnologia**: aratro tirato da buoi, falce al posto della zappa, imbuti per la semina. **Economia**: si producevano **eccedenze** (più cibo del necessario), quindi non tutti dovevano fare i contadini: nasce la **specializzazione del lavoro** (artigiani, servizi). Il villaggio diventa **città**: la Mesopotamia è la **culla dell'urbanesimo**.", F46)
P(t, "Le città avevano bisogno di **sovrani** (guida politica e militare) e di **sacerdoti** (a capo dei riti); a volte erano la stessa persona. Registrare dati e scambi portò all'invenzione della **scrittura**.", F46)
P(t, "La Mesopotamia fu un **crocevia di popoli**: Sumeri, Accadi, Babilonesi, Assiri e altri si alternarono al potere mescolando religione, scienza e tecniche. Per questo è difficile capire cosa abbia inventato ciascun popolo.", F46)
P(t, "Lo storico **Hrouda** spiega: la Mesopotamia produceva molte eccedenze da scambiare, ma era **povera di metalli, pietre preziose e oro** (aveva solo bitume, pietre calcaree e argilla). Per i vicini era il «**Paradiso nell'Eden**» (Eden in sumerico vuol dire «steppa, deserto»): attirava popoli e quindi **guerre**.", F47T)
P(t, "Sempre Hrouda: la storia mesopotamica è un **susseguirsi di popoli** (Sumeri, Accadi, Amorrei, Cassiti, Assiri, Hurriti, Aramei, Persiani, Greci, Parti, Sasanidi) fino all'arrivo dell'islam. La Mesopotamia aveva **confini aperti** e tante idee diverse; l'**Egitto** era più **chiuso** e la sua arte più uniforme.", F47T)
Q(t, "Che cosa significa la parola «Mesopotamia»?", "Terra in mezzo ai fiumi", ["Terra del sole", "Terra dei re", "Terra del deserto"], "Viene dal greco mésos (in mezzo) e potamós (fiume).", F1)
Q(t, "Che cos'è il limo?", "Un fango fertile lasciato dai fiumi quando straripano", ["Un tipo di mattone", "Un cereale coltivato dai Sumeri", "Un canale per l'irrigazione"], "Il limo rende il terreno adatto alle graminacee come l'orzo.", F1)
Q(t, "Perché si parla di «civiltà idrauliche»?", "Perché sono nate sfruttando l'acqua dei fiumi", ["Perché costruivano navi", "Perché vivevano sul mare", "Perché adoravano un dio dell'acqua"], "Sono dette anche potamiche: sono cresciute grazie ai fiumi (Tigri, Eufrate, Nilo).", F1, 'comprender')
A(t, "Perché la Mesopotamia è stata chiamata «culla dell'urbanesimo»?", "Perché grazie all'irrigazione si producevano eccedenze di cibo: non tutti dovevano coltivare, alcuni diventarono artigiani o si occuparono di servizi. Questa società più complessa non stava più in un villaggio: nacquero le prime città.", F46)
A(t, "Secondo Hrouda, perché la Mesopotamia veniva invasa così spesso?", "Perché era molto fertile e produceva cibo in abbondanza: per i popoli vicini e per i nomadi era un «paradiso». Inoltre aveva confini aperti su ogni lato, quindi era facile entrarci.", F47T)

# ---------- 2. Mezzaluna fertile ----------
t = 's-mezzaluna'
P(t, "La Mezzaluna fertile è la **culla della civiltà**: qui ci sono le prime tracce di **agricoltura e allevamento**.", F50)
P(t, "Qui Sumeri, Assiri, Babilonesi e Hittiti realizzarono **invenzioni fondamentali**: la **ruota**, il **tornio** e la **scrittura**, oltre ai primi **codici di leggi** e allo **Stato centralizzato**.", F50)
P(t, "Merito delle **piante annuali** con semi commestibili, come **cereali e legumi**: invece di fare fusti legnosi, usano l'energia per fare **semi grossi** e nutrienti. Crescevano spontanei farro, frumento, orzo, lino, ceci, piselli e lenticchie.", F50)
P(t, "C'erano anche animali selvatici adatti all'**allevamento**: **mucche, maiali, capre e pecore**.", F50)
P(t, "La regione ha una grande **biodiversità** (varietà di esseri viventi) perché ha ambienti molto diversi: dal **mar Morto** (il punto più basso del mondo) al **Caucaso** (oltre 5000 m). Se una calamità distruggeva i raccolti, si trovavano **cibi alternativi**.", F50)
P(t, "Verso il **5000 a.C.** il clima divenne più secco: chi viveva sui rilievi si spostò **lungo i fiumi**, le cui piene rendevano fertile il suolo.", F50)
Q(t, "Quali di queste invenzioni sono nate nella Mezzaluna fertile?", "Ruota, tornio e scrittura", ["Bussola, stampa e polvere da sparo", "Ferro, vetro e carta", "Moneta, alfabeto e vela"], "Il libro cita la ruota, il tornio e la scrittura.", F50)
Q(t, "Che cos'è la biodiversità?", "La varietà di esseri viventi e dei loro ambienti", ["La coltivazione di un solo cereale", "Lo studio dei fiumi", "Un sistema di irrigazione"], "Più specie diverse = più fonti di cibo alternative.", F50)
Q(t, "Perché le piante annuali erano così utili all'uomo?", "Perché producono semi grossi e commestibili", ["Perché hanno fusti legnosi per costruire", "Perché crescono solo d'inverno", "Perché non hanno bisogno d'acqua"], "Non sprecano energia in fusti o steli: la concentrano nei semi.", F50, 'comprender')
A(t, "Perché la biodiversità aiutò le prime civiltà della Mezzaluna fertile?", "Perché c'erano tanti ambienti diversi (dal mar Morto al Caucaso) e quindi tante specie di piante e animali. Se una calamità distruggeva un raccolto o il bestiame, si potevano trovare altre fonti di cibo.", F50)
A(t, "Quali piante e animali utili all'uomo si trovavano spontaneamente nella Mezzaluna fertile?", "Piante: farro, frumento, orzo, lino, ceci, piselli e lenticchie (cereali e legumi). Animali: mucche, maiali, capre e pecore.", F50)

# ---------- 3. Scrittura ----------
t = 's-scrittura'
P(t, "La **scrittura** nacque intorno al **3000 a.C.** presso i **Sumeri** per **registrare i prodotti** scambiati e distribuiti nei commerci.", F46S)
P(t, "Si chiama **cuneiforme** perché si scriveva con uno **stilo di canna** tagliato a becco che lasciava sulle **tavolette d'argilla** segni a forma di **piccoli cunei**.", F46S)
P(t, "Si contende con i **geroglifici egizi** il titolo di scrittura più antica. Passò dai Sumeri agli **Accadi**, ad altri popoli mesopotamici e dell'Asia Minore, e si usò anche sulla pietra.", F46S)
P(t, "Evoluzione: prima **pittografica** (disegni di oggetti), poi **ideografica** (segni per oggetti e idee: lo stesso segno = «piede» e «camminare») e in parte **fonetica** (segni per i suoni). I segni passarono da migliaia a **poche centinaia**.", F46S)
P(t, "Si usavano anche combinazioni come i **rebus**: il segno «pane» vicino a «bocca» voleva dire «**mangiare**».", F46S)
P(t, "Scrivevano gli **scribi**, professionisti importanti della burocrazia del palazzo: la scrittura era una scienza difficile, considerata **nobile**. I testi sumerici sono soprattutto **elenchi di oggetti**; quelli accadici parlano di economia, politica e leggi.", F46S)
Q(t, "Perché la scrittura si chiama «cuneiforme»?", "Perché i segni avevano la forma di piccoli cunei", ["Perché si scriveva su papiro", "Perché la inventò il re Cunei", "Perché si leggeva da destra a sinistra"], "Lo stilo di canna lasciava sull'argilla segni a forma di cuneo.", F46S)
Q(t, "Su che cosa scrivevano i Sumeri?", "Su tavolette d'argilla", ["Su fogli di carta", "Su pelli di pecora", "Su tavolette di cera"], "Usavano uno stilo di canna sull'argilla fresca.", F46S)
Q(t, "Per quale motivo nacque la scrittura?", "Per registrare i prodotti scambiati nei commerci", ["Per scrivere poesie d'amore", "Per comunicare con gli Egizi", "Per scrivere la Bibbia"], "I fiorenti commerci richiedevano di tenere nota di tutti i prodotti.", F46S, 'comprender')
A(t, "Spiega la differenza tra scrittura pittografica, ideografica e fonetica.", "Pittografica: ogni segno è il disegno di un oggetto. Ideografica: il segno rappresenta in modo stilizzato oggetti e anche idee astratte (lo stesso segno vuol dire «piede» e «camminare»). Fonetica: il segno rappresenta un suono, come le lettere del nostro alfabeto.", F46S)
A(t, "Chi erano gli scribi e perché erano importanti?", "Erano i professionisti della scrittura, che lavoravano nella burocrazia del palazzo. La scrittura era complicata, quindi chi la sapeva usare era molto stimato: era considerata una scienza nobile e raffinata.", F46S)

# ---------- 4. Sumeri: città, re e templi ----------
t = 's-sumeri'
P(t, "Il nome **Sumeri** viene da **Shumer**, che indicava la **Mesopotamia meridionale**. Arrivarono con una **migrazione**, ma non si sa da dove: forse dal nord della Mesopotamia, dall'Asia centrale o dall'Estremo Oriente.", F47)
P(t, "Intorno al **3000 a.C.** avevano già fondato molte città: **Uruk** (la più grande e antica), **Ur**, **Eridu**, **Kish** e **Lagash**, costruite in **mattoni crudi** vicino ai fiumi o ai canali. È la prima **civiltà urbana e sedentaria** della storia.", F47)
P(t, "I Sumeri non ebbero un unico Stato: erano divisi in **città-stato**, cioè Stati indipendenti formati da una città e dal piccolo territorio intorno. Tra loro ci furono alleanze e guerre; **Uruk** dominò al tempo del mitico **Gilgamesh**, **Umma** con il re **Lugalzaggisi** (circa 2350 a.C.).", F47)
P(t, "A capo di ogni città c'era un **sovrano** con poteri politici, militari e **religiosi**: si parla di **teocrazia** (dal greco theós «dio» e krátos «potere»), cioè potere esercitato in nome di un dio. Il re era detto **lugal** («grande uomo») e a volte **en** («gran sacerdote»).", F51)
P(t, "Due edifici centrali: il **palazzo** (re, famiglia, funzionari, schiavi, ma anche **magazzini** di prodotti e **botteghe artigiane**) e il **tempio**, dove i sacerdoti assicuravano il favore degli dèi in cambio di beni. Se serviva, re e sacerdoti **ridistribuivano** i beni al popolo.", F51)
P(t, "La **ziqqurat** è una specie di **piramide** a gradoni in **mattoni crudi**, con un tempietto in cima e una scalinata esterna. Aveva **funzione religiosa**: la sua altezza simboleggiava il contatto tra «**cielo e terra**».", F51Z)
P(t, "La ziqqurat è collegata alla **Torre di Babele** della Bibbia, forse ispirata all'**Etemenanki** di Babilonia. La meglio conservata è quella di **Ur**, costruita dal re **Ur-Nammu** e scoperta dall'archeologo **Woolley**: è alta ancora **20 m**.", F51Z)
Q(t, "Che cos'è una città-stato?", "Uno Stato indipendente formato da una città e dal territorio vicino", ["Una città che fa parte di un grande impero", "Un villaggio di contadini", "La capitale di un regno"], "Ogni città sumera aveva autonomia politica e amministrativa.", F47)
Q(t, "Quale era la città sumera più grande e più antica?", "Uruk", ["Babilonia", "Ninive", "Menfi"], "Uruk dominò anche al tempo del mitico Gilgamesh.", F47)
Q(t, "Che cos'era la ziqqurat?", "Un edificio religioso a gradoni con un tempietto in cima", ["Il palazzo del re", "Una tomba sotterranea", "Un magazzino per il grano"], "La sua altezza simboleggiava il contatto tra cielo e terra.", F51Z)
Q(t, "Che cosa significa «teocrazia»?", "Un potere politico esercitato in nome di un dio", ["Un governo del popolo", "Un governo dei mercanti", "Un potere senza re"], "Dal greco theós (dio) e krátos (potere).", F51, 'comprender')
A(t, "Che cosa si trovava nel palazzo e che funzione aveva il tempio nelle città sumere?", "Nel palazzo vivevano il re, la sua famiglia, i funzionari e gli schiavi; c'erano anche magazzini (prodotti agricoli, doni, bottini di guerra) e botteghe artigiane. Nel tempio i sacerdoti assicuravano la benevolenza degli dèi e ricevevano in cambio beni dal popolo; in caso di bisogno re e sacerdoti ridistribuivano i beni.", F51)
A(t, "Che cos'è una ziqqurat e che cosa simboleggiava?", "È una specie di piramide a gradoni di origine sumera, fatta di mattoni crudi, con un tempietto in cima e una scala esterna. Era un edificio religioso: la sua altezza simboleggiava il collegamento tra cielo e terra.", F51Z)

# ---------- 5. Sumeri: società e cultura ----------
t = 's-sumeri-vita'
P(t, "**Società sumera**: in cima **re e sacerdoti**; poi i potenti **funzionari di palazzo**; più in basso **mercanti, artigiani, pastori e contadini**; infine gli **schiavi**, spesso contadini che non avevano pagato un **debito**.", F52)
P(t, "Grazie all'**irrigazione** agricoltura e allevamento andavano bene e la **dieta era varia**: lo storico **Bottéro** parla della «**più antica cucina del mondo**».", F52)
P(t, "Si mangiavano cereali, verdure, frutta (soprattutto **datteri**), carne, pesce, perfino **cavallette**; si addolciva con il **miele**. Il cibo si conservava **seccandolo**, **affumicandolo** o **sotto sale**. La bevanda nazionale era la **birra**, fatta con il malto.", F52T)
P(t, "I Sumeri lavoravano i **metalli**: fondendo **rame e stagno** ottennero il **bronzo**. Forse furono i primi a costruire **carri con ruote** di legno e cuoio.", F53)
P(t, "Mancavano **legno e pietra**, così usarono i **mattoni di argilla cruda** (seccata al sole) per costruire le ziqqurat.", F53)
P(t, "Osservando il cielo svilupparono l'**astronomia**, un **calendario lunare** e il **sistema sessagesimale** (basato sul 60), che usiamo ancora per misurare il **tempo** e gli **angoli**.", F53)
P(t, "Religione: crearono **miti** per spiegare l'origine dell'universo e adoravano dèi **antropomorfi**, cioè con aspetto umano, che rappresentavano le forze della natura.", F53)
Q(t, "Perché alcuni contadini sumeri diventavano schiavi?", "Perché non riuscivano a pagare un debito", ["Perché erano stranieri", "Perché erano nati in città", "Perché sapevano scrivere"], "Si dovevano consegnare ai loro creditori.", F52)
Q(t, "Il sistema sessagesimale, inventato dai Sumeri, si basa sul numero…", "60", ["10", "12", "100"], "Lo usiamo ancora per il tempo (60 minuti) e gli angoli.", F53)
Q(t, "Qual era la bevanda preferita in Mesopotamia secondo Bottéro?", "La birra", ["Il vino", "Il latte", "Il succo di dattero"], "Si ricavava dal malto; il vino arrivava da nord.", F52T)
Q(t, "Perché i Sumeri costruivano con mattoni di argilla cruda?", "Perché nella regione mancavano legno e pietra", ["Perché l'argilla era sacra", "Perché copiavano gli Egizi", "Perché erano più belli del marmo"], "La scarsità di legname e pietra li spinse a perfezionare i mattoni seccati al sole.", F53, 'comprender')
A(t, "Descrivi la piramide sociale dei Sumeri, dall'alto verso il basso.", "In cima il re e i sacerdoti; poi i potenti funzionari del palazzo; più in basso la maggior parte della popolazione: mercanti, artigiani, pastori e contadini; in fondo gli schiavi, spesso contadini che non avevano pagato un debito.", F52)
A(t, "Come conservavano il cibo i Mesopotamici e che cosa bevevano?", "Lo conservavano facendolo seccare (cereali, legumi, frutta come datteri, uva e fichi), affumicando o mettendo sotto sale la carne e il pesce. La bevanda nazionale era la birra, ricavata dal malto; conoscevano anche il vino, che arrivava dal nord.", F52T)

# ---------- 6. Accadi ----------
t = 's-accadi'
P(t, "Le città sumere erano sempre in **guerra** tra loro: la guerra serviva ai re per mostrare la propria forza, conquistare terre e fare razzie. Ma così i Sumeri si **indebolirono**.", F53A)
P(t, "Intanto arrivavano popoli che parlavano **lingue semitiche** (secondo la Bibbia discendenti di **Sem**, figlio di Noè). Tra questi gli **Accadi**, della Mesopotamia centrale, che verso il **2350 a.C.** attaccarono i Sumeri guidati da **Sargon il Grande**.", F53A)
P(t, "Sargon conquistò **Uruk**, fondò la città di **Akkad** (forse vicino a Baghdad) e creò il **primo impero** della storia: un vasto territorio con popoli diversi sotto **un'unica autorità**. Sottomise anche **Mari** ed **Ebla**; i suoi successori arrivarono dal **golfo Persico al Mediterraneo**.", F54)
P(t, "Gli Accadi si **fusero con i Sumeri** e ne presero la cultura, ma governarono in modo più **autoritario e militare**, limitando i sacerdoti. La **lingua accadica** prese il sopravvento sul sumerico.", F54)
P(t, "Dopo meno di due secoli arrivarono i **Gutei**, tribù feroci dei **monti Zagros** (tra Iraq e Iran): l'impero accadico **cadde dopo il 2200 a.C.**", F54)
Q(t, "Chi fondò il primo impero della storia?", "Sargon il Grande", ["Hammurabi", "Gilgamesh", "Nabucodonosor II"], "Verso il 2350 a.C., re degli Accadi.", F54)
Q(t, "Che cos'è un impero?", "Un grande territorio con popoli diversi sotto un'unica autorità", ["Una città indipendente con il suo territorio", "Un'alleanza tra mercanti", "Un tempio molto grande"], "Diverso dalla città-stato, che è piccola e indipendente.", F54, 'comprender')
Q(t, "Chi fece crollare l'impero accadico?", "I Gutei, venuti dai monti Zagros", ["Gli Egizi", "I Persiani di Ciro", "I Popoli del mare"], "Tribù in cerca di razzie: l'impero cadde dopo il 2200 a.C.", F54)
A(t, "Come cambiò la Mesopotamia con gli Accadi di Sargon?", "Sargon unificò per la prima volta la Mesopotamia in un impero e lo allargò fino a Mari ed Ebla (poi i successori dal golfo Persico al Mediterraneo). Gli Accadi si fusero con i Sumeri e ne presero la cultura, ma governarono in modo autoritario limitando i sacerdoti, e la lingua accadica superò il sumerico.", F54)
A(t, "Perché le guerre tra le città sumere favorirono gli Accadi?", "Perché le continue guerre tra città-stato indebolirono i Sumeri. Così i popoli di lingua semitica, come gli Accadi, poterono infiltrarsi e poi conquistare la regione.", F53A)

# ---------- 7. Babilonia e Hammurabi ----------
t = 's-babilonia'
P(t, "Caduti gli Accadi e cacciati i Gutei, le città sumere tornarono indipendenti e a farsi la guerra, finché prevalse **Ur** con il re **Ur-Nammu** (circa 2112-2095 a.C.). Intanto gli **Amorrei**, di lingua semitica, occupavano la regione **in modo pacifico**.", F54B)
P(t, "Il re amorreo **Hammurabi** (1792-1750 a.C.) fece di **Babilonia**, sul medio Eufrate, la capitale di un **impero**. Conquistò Larsa e Uruk, distrusse **Mari** e controllò l'Assiria.", F54B)
P(t, "Hammurabi non fu solo un guerriero ma anche un **buon amministratore** e un **sovrano giusto**: fece costruire opere pubbliche e sotto di lui agricoltura, artigianato e commerci **prosperarono**.", F54B)
P(t, "È famoso per il **Codice di Hammurabi**, una delle raccolte di leggi più antiche e complete. Le pene erano dure e spesso seguivano la **legge del taglione** (chi ferisce viene punito con la stessa ferita). Però avere leggi **scritte e note a tutti** limitava gli **abusi** di potere.", F55)
P(t, "Il Codice è inciso su una **stele** di diorite trovata nel **1901 a Susa** (Iran), oggi al **Louvre**: ha **282 articoli** in caratteri cuneiformi e lingua accadica. Hammurabi dice di averlo scritto per volere del dio **Marduk**, «perché il potente non opprimesse il debole».", F55)
P(t, "La **società babilonese** era divisa in tre gruppi: **uomini liberi** (awilum: nobili, mercanti, proprietari), **dipendenti** (mushkenum: artigiani e contadini di palazzo o tempio) e **schiavi** (wardum: prigionieri di guerra o debitori). Un medico era pagato di più se guariva un uomo libero che uno schiavo.", F55S)
P(t, "Hammurabi diffuse il culto di **Marduk**, prima dio «secondario», come protettore dell'impero; il suo tempio era l'**Esagila**. Dopo Hammurabi l'impero si sgretolò: arrivarono gli **Hittiti** dall'Anatolia e i **Cassiti**, che governarono Babilonia per circa **cinque secoli** dal 1550 a.C., ma la città restò un centro di cultura.", F56)
Q(t, "Che cos'è la legge del taglione?", "Chi provoca una ferita viene punito con la stessa ferita", ["Chi ruba viene esiliato", "Chi sbaglia paga sempre con l'oro", "Il re non può essere punito"], "Taglione viene dal latino talis, «stesso».", F55)
Q(t, "Dove fu ritrovata la stele del Codice di Hammurabi?", "A Susa, nell'attuale Iran", ["A Babilonia, in Iraq", "A Menfi, in Egitto", "A Ninive, in Assiria"], "Fu trovata nel 1901; oggi è al Louvre di Parigi.", F55)
Q(t, "Perché il Codice di Hammurabi era un progresso, nonostante le pene dure?", "Perché leggi scritte e note a tutti limitavano gli abusi di potere", ["Perché aboliva la schiavitù", "Perché dava a tutti gli stessi diritti", "Perché vietava la guerra"], "Esposte nei templi, frenavano la giustizia arbitraria del re e dei funzionari.", F55, 'comprender')
Q(t, "Quale dio Hammurabi rese il più importante di Babilonia?", "Marduk", ["Aton", "Amon-Ra", "Assur"], "Il suo grande tempio a Babilonia era l'Esagila.", F56)
A(t, "Quali erano i tre gruppi della società babilonese secondo il Codice di Hammurabi?", "Gli uomini liberi (awilum: nobili, mercanti, proprietari terrieri), i dipendenti (mushkenum: soprattutto artigiani e contadini al servizio del palazzo o del tempio) e gli schiavi (wardum: prigionieri di guerra o debitori). Non tutti valevano uguale: un medico guadagnava di più se curava un libero che uno schiavo.", F55S)
A(t, "Perché Hammurabi è ricordato come un grande re?", "Perché fece di Babilonia la capitale di un grande impero, fu un buon amministratore (opere pubbliche, agricoltura, artigianato e commercio prosperarono) e soprattutto emanò il Codice di Hammurabi, una delle più antiche raccolte di leggi scritte.", F54B)
A(t, "Che cosa successe in Mesopotamia dopo la morte di Hammurabi?", "L'impero si disgregò. Arrivarono nuovi popoli: gli Hittiti dall'Anatolia e i Cassiti dall'altopiano iranico, che tennero Babilonia per circa cinque secoli dal 1550 a.C. Babilonia restò comunque la città più importante per cultura, arte e scienze.", F56)

# ---------- 8. Assiri ----------
t = 's-assiri'
P(t, "Gli **Assiri** vivevano nell'**alta Mesopotamia**, lungo l'alto corso del **Tigri**, dove fondarono **Assur** (dal nome del loro dio principale) e **Ninive**. Erano un popolo **guerriero**, parlavano accadico e scrivevano in cuneiforme.", F57)
P(t, "Tre fasi: **Antico impero** (circa 1950-1365 a.C., capitale Assur), **Medio impero** (1365-932 a.C., controlla Babilonia) e **Nuovo impero** (932-612 a.C., dal golfo Persico al Mediterraneo fino all'Egitto).", F57)
P(t, "**Assurnasirpal II** (883-859 a.C.) iniziò l'espansione con campagne brutali e tributi, e spostò la capitale a **Kalkhu** (oggi Nimrud). **Tiglatpileser III** (745-727 a.C.) organizzò l'impero con **governatori** nominati dal re e un **esercito permanente**; conquistò la Siria (Damasco, 732 a.C.).", F57)
P(t, "**Sargon II** e suo figlio **Sennacherib** allargarono l'impero; Sennacherib **distrusse Babilonia** ribelle nel **689 a.C.** e la capitale passò a **Ninive**.", F58)
P(t, "Con **Assurbanipal** (668-626 a.C.) l'impero raggiunse la **massima espansione** (conquista dell'**Egitto**, distruzione di Susa) e un alto livello **culturale**: a Ninive creò una ricchissima **biblioteca** con migliaia di tavolette d'argilla.", F58)
P(t, "Dopo lotte per il trono, **Caldei e Medi** distrussero Assur e poi **Ninive nel 612 a.C.** Perché crollò così in fretta? Era difficile «**tenere insieme**» popoli così diversi, e gli Assiri, **crudeli** (deportazioni, torture, stragi), non crearono alcun senso di appartenenza.", F58)
P(t, "Gli Assiri furono i primi a fare **ruote di metallo**; i **carri da guerra** erano il cuore del loro esercito.", F58)
Q(t, "Quale re assiro creò una grande biblioteca a Ninive?", "Assurbanipal", ["Hammurabi", "Sargon il Grande", "Ramesse II"], "Vi furono raccolte migliaia di tavolette in cuneiforme.", F58)
Q(t, "In che anno fu distrutta Ninive?", "612 a.C.", ["2350 a.C.", "1286 a.C.", "30 a.C."], "Ad opera di Caldei e Medi.", F58)
Q(t, "Che cosa fece Tiglatpileser III per organizzare l'impero?", "Affidò i territori a governatori e creò un esercito permanente", ["Scrisse il primo codice di leggi", "Costruì le piramidi", "Diede l'indipendenza ai popoli conquistati"], "Un esercito formato in gran parte da soldati mercenari.", F57)
Q(t, "Perché l'impero assiro crollò rapidamente?", "Era difficile tenere insieme popoli diversi trattati con crudeltà", ["Perché fu colpito da un terremoto", "Perché gli Assiri non sapevano combattere", "Perché scelsero di unirsi all'Egitto"], "Deportazioni e torture non crearono concordia né senso di appartenenza.", F58, 'comprender')
A(t, "Quali sono le tre fasi dell'impero assiro? Indica date e capitali.", "Antico impero (circa 1950-1365 a.C., capitale Assur), controllato da Sumeri, Accadi e Babilonesi; Medio impero (circa 1365-932 a.C., capitale Assur), controlla Babilonia; Nuovo impero (932-612 a.C., capitali Assur, poi Kalkhu e Ninive), dal golfo Persico al Mediterraneo, Anatolia meridionale ed Egitto.", F57)
A(t, "Elenca i principali re assiri e una cosa importante fatta da ciascuno.", "Assurnasirpal II: avviò l'espansione e spostò la capitale a Kalkhu. Tiglatpileser III: governatori ed esercito permanente, conquista della Siria. Sargon II: completò la conquista della Palestina. Sennacherib: distrusse Babilonia nel 689 a.C., capitale a Ninive. Assurbanipal: massima espansione (Egitto) e la grande biblioteca di Ninive.", F58)

# ---------- 9. Neobabilonesi ----------
t = 's-neobab'
P(t, "Alla fine del regno di Assurbanipal, **Nabopolassar**, di etnia **caldea**, si proclamò re di Babilonia, si alleò con i **Medi** e contribuì a far cadere gli Assiri: nacque l'**impero neobabilonese** (**625 a.C.**).", F59)
P(t, "Il suo momento migliore fu con **Nabucodonosor II** (604-562 a.C.): nel **605 a.C.** sconfisse gli Egizi a **Karkemish** (Siria), conquistò il regno di **Giuda**, **distrusse Gerusalemme** e il tempio di Salomone nel **586 a.C.** e deportò gli **Ebrei** a Babilonia.", F59)
P(t, "Babilonia divenne una città **immensa** e ricca. Lo si vede nella **Porta di Ishtar** (dea femminile più importante), una delle otto porte delle mura, oggi ricostruita al **Pergamonmuseum di Berlino**.", F59)
P(t, "Fu però un'esperienza **breve**: nel **539 a.C.** il re persiano **Ciro II il Grande** sconfisse il re Nabonedo e conquistò Babilonia, governandola con **moderazione e tolleranza**.", F59)
Q(t, "Quale re neobabilonese distrusse Gerusalemme nel 586 a.C.?", "Nabucodonosor II", ["Nabopolassar", "Assurbanipal", "Ciro II il Grande"], "Rase al suolo il tempio di Salomone e deportò gli Ebrei.", F59)
Q(t, "Chi conquistò Babilonia nel 539 a.C.?", "Il re persiano Ciro II il Grande", ["Alessandro Magno", "Il faraone Ramesse II", "Gli Hittiti"], "Sconfisse il re Nabonedo e governò con tolleranza.", F59)
Q(t, "Qual è il monumento simbolo della Babilonia di Nabucodonosor?", "La Porta di Ishtar", ["La Sfinge", "La piramide di Cheope", "La ziqqurat di Ur"], "Oggi è ricostruita al Pergamonmuseum di Berlino.", F59)
A(t, "Come nacque e come finì l'impero neobabilonese?", "Nacque nel 625 a.C. quando il caldeo Nabopolassar si proclamò re di Babilonia e, alleato con i Medi, contribuì alla caduta degli Assiri. Finì nel 539 a.C. quando il re persiano Ciro II il Grande sconfisse il re Nabonedo e conquistò Babilonia.", F59)
A(t, "Che cosa fece Nabucodonosor II?", "Allargò il potere babilonese su gran parte della Mesopotamia, sconfisse gli Egizi a Karkemish nel 605 a.C. e mise l'Egitto sotto controllo babilonese; conquistò il regno di Giuda, distrusse Gerusalemme e il tempio di Salomone (586 a.C.) e deportò gli Ebrei a Babilonia. Rese Babilonia una città immensa e ricca.", F59)

# ---------- 10. Nilo ----------
t = 's-nilo'
P(t, "Lo storico greco **Erodoto** chiamò l'Egitto «**dono del Nilo**»: senza il fiume la sua storia sarebbe stata diversissima. Per gli Egizi il Paese era fatto di tre elementi inseparabili: il **Nilo**, il **faraone** e il **popolo**.", F65)
P(t, "Ogni anno il Nilo straripava e lasciava il **limo**, un fertilizzante naturale: come quella mesopotamica, la civiltà egizia è **potamica** o **idraulica**. (Attenzione: gli antichi abitanti sono gli **Egizi**, quelli di oggi gli **Egiziani**.)", F65)
P(t, "La «**terra nera**», concimata dal fiume, era quella dove nacquero villaggi e città; la «**terra rossa**», cioè il **deserto**, non fu mai abitata stabilmente.", F65)
P(t, "Confini: a **sud** la **Nubia** (oggi Sudan), a **ovest** il **deserto libico**, a **nord** il **Mediterraneo**, a **est** il **mar Rosso**. Questi confini diedero all'Egitto un certo **isolamento** e **stabilità**, al contrario della Mesopotamia, piena di invasioni.", F65)
P(t, "Il **Nilo** è lungo quasi **7000 km**: nasce dall'unione del **Nilo Bianco** (dal lago Vittoria) e del **Nilo Azzurro** (dal lago Tana) vicino a **Khartoum**. Ha diverse **cateratte** (tratti poco profondi); dopo il Cairo si apre in un grande **delta**.", F66G)
P(t, "L'Egitto non volle mai controllare direttamente i Paesi vicini: restò «legato» al suo fiume, pur avendo molti rapporti **commerciali** con il Medio Oriente.", F66G)
Q(t, "Chi definì l'Egitto «dono del Nilo»?", "Lo storico greco Erodoto", ["Il faraone Menes", "Il re Hammurabi", "Alessandro Magno"], "Senza il Nilo la storia dell'Egitto sarebbe stata molto diversa.", F65)
Q(t, "Che cos'era la «terra rossa» per gli Egizi?", "Il deserto, mai abitato stabilmente", ["La terra fertile lungo il fiume", "Il delta del Nilo", "La Nubia"], "La «terra nera» invece era quella concimata dal fiume.", F65)
Q(t, "Perché l'Egitto fu più stabile della Mesopotamia?", "Perché era protetto da deserti e mari che lo isolavano", ["Perché non aveva fiumi", "Perché aveva un solo dio", "Perché non commerciava con nessuno"], "La Mesopotamia invece aveva confini aperti e subiva continue invasioni.", F65, 'comprender')
A(t, "Quali erano i confini dell'antico Egitto e che conseguenza ebbero?", "A sud la Nubia (attuale Sudan), a ovest il deserto libico, a nord il mar Mediterraneo e a est il mar Rosso. Questi confini naturali isolarono un po' l'Egitto e gli diedero una certa stabilità politica, al contrario della Mesopotamia, sempre attraversata da migrazioni e invasioni.", F65)
A(t, "Perché si dice che la civiltà egizia è «idraulica» come quella mesopotamica?", "Perché è nata e cresciuta grazie al fiume: ogni anno il Nilo straripava e lasciava il limo, che rendeva fertile la terra. Gli Egizi impararono a sfruttare le piene, proprio come i Mesopotamici con il Tigri e l'Eufrate.", F65)

# ---------- 11. Origini ----------
t = 's-origini'
P(t, "La storia egizia è lunghissima e si divide in periodi: **fase predinastica** (circa 3800-3100 a.C.), **protodinastica** (3100-2750), **Antico regno** (2750-2400), **Medio regno** (2160-1660), **Nuovo regno** (1580-1085). Tra un regno e l'altro ci sono i **periodi intermedi**, e alla fine la **decadenza**.", F66)
P(t, "Le date sono incerte perché gli Egizi non contavano gli anni da un punto fisso (come noi dalla nascita di Cristo), ma dal **primo anno di regno di ogni faraone**.", F66)
P(t, "**Fase predinastica**: nel IV millennio a.C. nascono villaggi che coltivano **grano e orzo** e allevano bovini e ovini. Grazie alle **opere idrauliche** la popolazione cresce, nascono città e la **scrittura**. Il **Basso Egitto** (il Delta, a nord) è fertile e ricco di commerci; l'**Alto Egitto** (a sud) è meno fertile. Erano **due regni** diversi.", F66)
P(t, "Verso il **3100 a.C.** **Menes**, re dell'Alto Egitto, avrebbe **unificato** il Paese e si sarebbe proclamato **faraone** (parola che all'inizio voleva dire «**casa grande**», cioè il palazzo). Inizia la prima delle **trenta dinastie**.", F67)
P(t, "Il potere del faraone era **assoluto** e **teocratico**: era considerato figlio del dio Sole **Ra** e adorato come un dio. Lo Stato era diviso in distretti, i **nòmi**, guidati da governatori, i **nomarchi**.", F67)
P(t, "Due documenti preziosi: la **Paletta di Narmer** (circa 3100 a.C.), dove il faraone porta da un lato la **corona bianca a bulbo** dell'Alto Egitto e dall'altro la **corona rossa piatta** del Basso Egitto: racconta l'**unificazione**. E la **Pietra di Palermo** (V dinastia), che elenca i nomi dei primi **faraoni** e le altezze delle **piene del Nilo**.", F67D)
Q(t, "Chi unificò l'Alto e il Basso Egitto intorno al 3100 a.C.?", "Menes", ["Cheope", "Ramesse II", "Amosi"], "Re dell'Alto Egitto, anche se gli storici dubitano che sia esistito davvero.", F67)
Q(t, "Che cosa significava all'inizio la parola «faraone»?", "Casa grande", ["Figlio del Sole", "Grande guerriero", "Signore del Nilo"], "Indicava il palazzo del sovrano.", F67)
Q(t, "Che cosa mostra la Paletta di Narmer?", "Il faraone con le corone dell'Alto e del Basso Egitto", ["La costruzione delle piramidi", "Le leggi di Hammurabi", "La battaglia di Qadesh"], "È il più antico documento dell'unificazione dell'Egitto.", F67D)
Q(t, "Perché le date della storia egizia sono incerte?", "Gli Egizi contavano gli anni dall'inizio del regno di ogni faraone", ["Gli Egizi non sapevano scrivere i numeri", "Tutti i documenti sono andati distrutti", "Gli Egizi usavano il calendario lunare sumero"], "È una «cronologia relativa», difficile da trasformare nelle nostre date.", F66, 'comprender')
A(t, "Che differenza c'era tra Alto e Basso Egitto prima dell'unificazione?", "Il Basso Egitto era a nord, nel Delta del Nilo: terra molto fertile, con eccedenze di cibo e commerci anche via mare. L'Alto Egitto era a sud, fino alla Nubia: terra meno fertile, i cui abitanti facevano spesso razzie nelle zone vicine. Erano due regni separati.", F66)
A(t, "Perché la Paletta di Narmer e la Pietra di Palermo sono importanti?", "Sono tra le poche fonti sull'Egitto più antico. La Paletta di Narmer (circa 3100 a.C.) mostra il faraone con la corona dell'Alto e quella del Basso Egitto: testimonia l'unificazione. La Pietra di Palermo riporta l'elenco dei primi faraoni, alcune feste religiose e le altezze delle piene del Nilo.", F67D)

# ---------- 12. Antico e Medio regno ----------
t = 's-antico-medio'
P(t, "Nell'**Antico regno** il faraone **Zoser** spostò la capitale da Thinis a **Menfi**, tra Alto e Basso Egitto. Iniziarono le guerre contro la **Nubia**.", F67)
P(t, "Con la **IV dinastia** i faraoni **Cheope, Chefren e Micerino** costruirono le grandi **piramidi** di **al-Giza**, le loro tombe. La parola «piramide» viene forse dal greco «a forma di fuoco».", F67)
P(t, "La **piramide di Cheope** è alta **138 metri**. Accanto a quella di Chefren c'è la **Sfinge**, metà **leone** e metà **uomo**, con il volto di Chefren: simbolo di **forza e intelligenza**. Le tombe servivano per l'aldilà ma anche per mostrare il **potere** del faraone.", F68T)
P(t, "Dopo il **2400 a.C.** alcuni governatori (nomarchi) si ribellarono e si comportarono da re: senza un controllo comune delle acque arrivarono **carestie**. È il **primo periodo intermedio** (2400-2160 a.C.).", F68)
P(t, "Con il **Medio regno** (dal 2160 a.C.) l'Egitto tornò unito e la capitale divenne **Tebe** (oggi Luxor). **Sesostri III** conquistò parte della Nubia, della Palestina e della Siria; **Amenemhat III** fece opere di **bonifica** e di ingegneria idraulica: più cibo, più popolazione.", F68)
P(t, "Nel **secondo periodo intermedio** (1660-1580 a.C.) arrivarono gli **Hyksos** («signori di Paesi stranieri»), nomadi asiatici che conquistarono il Delta (capitale **Avaris**). I due popoli si **mescolarono**: gli Hyksos introdussero il **cavallo** e forse il **carro da guerra**. Furono cacciati verso il 1580 a.C. da **Amosi**.", F69)
Q(t, "Quali faraoni costruirono le tre grandi piramidi di al-Giza?", "Cheope, Chefren e Micerino", ["Menes, Zoser e Amosi", "Ramesse I, Seti e Ramesse II", "Akhenaton, Tutankhamon e Thutmosi III"], "Sono della IV dinastia, nell'Antico regno.", F67)
Q(t, "Com'è fatta la Sfinge di al-Giza?", "Metà leone e metà uomo, con il volto di Chefren", ["Metà aquila e metà toro", "Un drago con corpo di leone", "Una donna con ali di falco"], "Simboleggia la forza e l'intelligenza del faraone.", F68T)
Q(t, "Chi erano gli Hyksos?", "Nomadi asiatici che dominarono l'Egitto e introdussero il cavallo", ["I sacerdoti del dio Amon", "Gli abitanti della Nubia", "I governatori dei nòmi"], "Il nome significa «signori di Paesi stranieri».", F69)
Q(t, "Perché nel primo periodo intermedio ci furono gravi carestie?", "Perché senza un potere centrale mancava una regolazione comune delle acque del Nilo", ["Perché il Nilo smise di scorrere", "Perché gli Hyksos bruciarono i campi", "Perché i faraoni vietarono l'agricoltura"], "Le ribellioni dei nomarchi spezzarono l'unità del Paese.", F68, 'comprender')
A(t, "Che cosa successe nel primo periodo intermedio e come finì?", "Dopo il 2400 a.C. il potere del faraone si indebolì: alcuni nomarchi si ribellarono, si comportarono come re e avevano eserciti privati. Senza un controllo comune delle acque del Nilo arrivarono terribili carestie. Finì verso il 2160 a.C. con il Medio regno, quando l'Egitto tornò unito con capitale Tebe.", F68)
A(t, "Chi erano gli Hyksos e che cosa lasciarono agli Egizi?", "Erano nomadi asiatici di lingua semitica (il nome vuol dire «signori di Paesi stranieri»). Occuparono il Delta con capitale Avaris e poi gran parte dell'Egitto. Presero dagli Egizi organizzazione, religione e scrittura, e in cambio introdussero il cavallo e forse il carro da guerra. Furono cacciati verso il 1580 a.C. da Amosi.", F69)

# ---------- 13. Nuovo regno ----------
t = 's-nuovo'
P(t, "**Amosi** riunificò l'Egitto e fondò la **XVIII dinastia**: inizia il **Nuovo regno** (1580-1085 a.C.), il periodo **più splendido** della storia egizia. Con **Thutmosi III** l'Egitto arrivò fino all'**Eufrate**.", F69)
P(t, "**Tebe** tornò capitale. I faraoni rinunciarono alle piramidi e fecero scavare le loro tombe nella roccia della **Valle dei re**, vicino a Luxor, per **nasconderle** dai ladri. Lì fu trovata nel **1922** la tomba di **Tutankhamon** con la sua **maschera d'oro**.", F68T)
P(t, "I faraoni della XVIII dinastia imposero il culto di **Amon-Ra**, e i **sacerdoti di Tebe** diventarono così ricchi e potenti da minacciare il faraone.", F69)
P(t, "Per fermarli, verso il **1350 a.C.** **Amenofi IV** fece una **riforma religiosa**: al centro mise il dio **Aton**, il disco solare. Fondò una nuova capitale, **Akhetaton** (oggi al-Amarna), e cambiò nome in **Akhenaton** («colui che è caro ad Aton»). Alcuni vi vedono una svolta **monoteistica** (un solo dio), contro il **politeismo** (molti dèi).", F69)
P(t, "**Nefertiti** («la bella è arrivata») era la moglie di Akhenaton, ebbe **sei figlie** ed era quasi alla pari del marito. Il suo famoso **busto** fu trovato nel **1912** ad al-Amarna ed è a **Berlino**.", F69N)
P(t, "La riforma non sopravvisse ad Akhenaton: i sacerdoti di Amon spinsero **Tutankhamon** a rimettere al centro il culto di **Amon** e a riportare la capitale a **Tebe**.", F70)
Q(t, "Che cos'è la Valle dei re?", "Il luogo dove i faraoni del Nuovo regno scavarono le tombe nella roccia", ["La pianura dove si trovano le piramidi di Giza", "Il Delta del Nilo", "La capitale degli Hyksos"], "Le tombe erano meno visibili per evitare i saccheggi.", F68T)
Q(t, "Quale dio mise al centro della religione Amenofi IV (Akhenaton)?", "Aton, il disco solare", ["Marduk", "Amon-Ra", "Ishtar"], "Una svolta che alcuni studiosi considerano monoteistica.", F69)
Q(t, "Che cosa significa il nome Nefertiti?", "La bella è arrivata", ["La figlia del Sole", "La regina del Nilo", "Colei che è cara ad Aton"], "Fu la moglie di Amenofi IV (Akhenaton).", F69N)
Q(t, "Perché Amenofi IV fece la sua riforma religiosa?", "Per ridurre lo strapotere dei sacerdoti di Amon a Tebe", ["Per piacere agli Hittiti", "Per costruire più piramidi", "Per obbedire agli Hyksos"], "I sacerdoti di Tebe minacciavano l'autorità del faraone.", F69, 'comprender')
A(t, "Spiega la riforma religiosa di Amenofi IV e come finì.", "Verso il 1350 a.C., per limitare il potere dei sacerdoti di Amon a Tebe, Amenofi IV mise al centro il dio Aton (il disco solare), fondò la nuova capitale Akhetaton (al-Amarna) e cambiò nome in Akhenaton. Dopo di lui i sacerdoti di Amon spinsero Tutankhamon a ripristinare il culto di Amon e la capitale a Tebe.", F70)
A(t, "Perché i faraoni del Nuovo regno smisero di costruire piramidi?", "Scelsero di scavare le tombe nella roccia della Valle dei re, vicino a Luxor, sia per la forma del territorio sia per renderle meno visibili e quindi meno facili da saccheggiare.", F68T)
A(t, "Chi era Nefertiti e perché è famosa?", "Era la moglie del faraone Amenofi IV (Akhenaton), nel XIV secolo a.C.; il nome vuol dire «la bella è arrivata». Era devota al dio Aton, ebbe sei figlie e il marito la considerava quasi sua pari. È famosa soprattutto per il suo bellissimo busto, trovato nel 1912 ad al-Amarna e conservato a Berlino.", F69N)

# ---------- 14. Ramesse II e decadenza ----------
t = 's-fine'
P(t, "La **XIX dinastia** fu fondata da Ramesse. Suo nipote **Ramesse II** (1298-1235 a.C.) regnò a lungo e fece costruire monumenti a **Luxor**, **Karnak** e i templi di **Abu Simbel**.", F70)
P(t, "Ramesse II combatté gli **Hittiti** nella **battaglia di Qadesh** (**1286 a.C.**), sul fiume Oronte in Siria: nessuno vinse e le due potenze firmarono un **trattato di pace** (1264 a.C.). Secondo la Bibbia, sotto di lui avvenne l'**esodo degli Ebrei**.", F70)
P(t, "Poi l'Egitto fu attaccato dai **Popoli del mare**, popolazioni che tra XIII e XII secolo a.C. migrarono e invasero il Vicino Oriente; **Ramesse III** li fermò solo in parte.", F70)
P(t, "Dal **1100 a.C.** inizia la **decadenza**: l'Egitto perde la sua autonomia. **667 a.C.**: protettorato **assiro** (Assurbanipal); il principe **Psammetico** fonda la XXVI dinastia e si intensificano i commerci con i **Greci**. **605 a.C.**: controllo **babilonese** (Nabucodonosor II).", F71)
P(t, "**525 a.C.**: conquista **persiana** (Cambise II). **331 a.C.**: **Alessandro Magno**, poi governano i **Tolomei**. **30 a.C.**: **Ottaviano** (poi detto Augusto) conquista l'Egitto dopo aver sconfitto **Cleopatra** e **Marco Antonio**: l'Egitto diventa **romano**.", F71)
Q(t, "Contro chi combatté Ramesse II nella battaglia di Qadesh?", "Gli Hittiti", ["Gli Assiri", "I Persiani", "Gli Hyksos"], "Finì senza vincitori e portò a un trattato di pace nel 1264 a.C.", F70)
Q(t, "Chi erano i Popoli del mare?", "Popolazioni che migrarono e invasero il Vicino Oriente tra XIII e XII secolo a.C.", ["I pirati fenici", "I marinai di Ramesse II", "Gli abitanti del Delta"], "Ramesse III riuscì a fermarli solo in parte.", F70)
Q(t, "In che anno l'Egitto fu conquistato da Roma?", "30 a.C.", ["331 a.C.", "525 a.C.", "667 a.C."], "Ottaviano sconfisse Cleopatra e Marco Antonio.", F71)
Q(t, "Metti in ordine: chi dominò l'Egitto dopo il 667 a.C.?", "Assiri, Babilonesi, Persiani, Macedoni, Romani", ["Persiani, Assiri, Romani, Babilonesi, Macedoni", "Romani, Persiani, Assiri, Macedoni, Babilonesi", "Babilonesi, Romani, Assiri, Persiani, Macedoni"], "667 Assiri, 605 Babilonesi, 525 Persiani, 331 Alessandro Magno, 30 a.C. Romani.", F71, 'aplicar')
A(t, "Che cosa successe nella battaglia di Qadesh?", "Nel 1286 a.C. il faraone Ramesse II affrontò gli Hittiti sul fiume Oronte, in Siria. Lo scontro finì senza vincitori né vinti, e questo obbligò le due potenze a firmare un trattato di pace nel 1264 a.C.", F70)
A(t, "Elenca con le date le tappe della decadenza dell'Egitto.", "Dal 1100 a.C. il potere del faraone si sgretola. 667 a.C.: protettorato assiro (Assurbanipal), poi Psammetico fonda la XXVI dinastia e aumentano i commerci con i Greci. 605 a.C.: l'Egitto passa sotto Babilonia (Nabucodonosor II). 525 a.C.: conquista persiana (Cambise II). 331 a.C.: Alessandro Magno, poi i Tolomei. 30 a.C.: conquista romana di Ottaviano.", F71)

assert len(domande) == 50, len(domande)
assert len(aperte) == 30, len(aperte)
data = dict(id='storia', nombre='Storia', temas=[dict(id=i, titulo=ti, orden=n + 1) for n, (i, ti) in enumerate(TEMI)],
            puntosClave=punti, pildoras=[], preguntas=domande, aperte=aperte)
out = pathlib.Path(__file__).resolve().parent.parent / 'src/data/storia.json'
out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
print(f'{len(TEMI)} temi, {len(punti)} punti, {len(domande)} quiz, {len(aperte)} aperte → {out}')
