# Rezultāti

## 1. Kas ir šie dati un no kurienes tie nāk?

Datu kopa "Student Depression Detection Dataset" ir lejupielādēta no Kaggle (saite un datums ir failā `dati/AVOTS.txt`). Tā ir aptauja par universitāšu studentiem Bangladešā: katrā rindā ir viens students un 13 kolonnas, piemēram, dzimums, vecums, ģimenes ienākumi, attiecību statuss, semestris, CGPA (vidējā atzīme), veselības stāvoklis, ikmēneša izdevumi, reģions un vai studentam ir depresija (Yes/No). Oriģinālajā failā ir 4464 rindas.

## 2. Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

Tukšu vērtību un pilnu dublikātu datos nebija, bet bija citas problēmas:

| Problēma | Ko izdarīju | Izmestas rindas |
|---|---|---|
| Faila sākumā ir BOM simbols, tāpēc pirmā kolonna nosaucās `﻿Gender` | nolasīju ar `encoding="utf-8-sig"` | 0 |
| Pilni dublikāti | pārbaudīju ar `drop_duplicates()` | 0 |
| `Current_semester` = 0 (42 rindas) un 13 (1 rinda), bet 0. semestra nav un 13 ir viens izlecējs | izmetu rindas, kur semestris nav 1–12 | 43 |
| `Cost_without_study` (izdevumi mēnesī) ir 0, 6, 43 utt., lai gan mediāna ir ap 9500 | izmetu rindas, kur izdevumi < 1000 | 42 |
| Pretruna: `Relationship_status` = Single, bet `Marital_status` = Married | izmetu, jo nevar zināt, kura atbilde ir pareiza | 197 |
| Kolonnas `friend_circle` un `Depression` ir teksts Yes/No | pārvērtu par 1/0 | 0 |

Sākumā bija **4464** rindas, beigās palika **4182**, kopā izmestas **282** rindas (6,3 %). Robeža 1000 ir izvēlēta "uz aci": tā ir apmēram 10 reizes mazāka par mediānu.

## 3. Ko modelis prognozē un cik labi?

Modelis (lēmumu koks, `DecisionTreeClassifier`, dziļums 4) prognozē, vai studentam ir depresija (1) vai nav (0). Dati sadalīti 80 % treniņam un 20 % testam (837 rindas).

| | Precizitāte uz testa datiem |
|---|---|
| Mans modelis | **0,971** |
| Bāzes līnija (vienmēr saka "nav depresijas") | **0,729** |

Modelis ir par 24,3 procentpunktiem labāks par bāzes līniju. Tas ir vērā ņemami: bāzes līnija testā kļūdās 227 reizes (visos studentos ar depresiju), bet mans modelis kļūdās tikai 24 reizes no 837. Tomēr 97 % ir aizdomīgi augsts rezultāts, par to nākamajā punktā.

## 4. Kuras divas kolonnas bija svarīgākās un vai tas ir loģiski?

1. `Health_condition` (veselības stāvoklis): svarīgums 0,80
2. `Relationship_status` (attiecību statuss): svarīgums 0,15

Daļēji tas ir loģiski: slikta veselība un vientulība var būt saistīta ar depresiju. Bet, kad apskatīju datus, `Health_condition` gandrīz pati pasaka atbildi:

| Health_condition | Nav depresijas | Ir depresija |
|---|---|---|
| Critical | 0 | 582 |
| Good | 1095 | 0 |
| Normal | 1603 | 82 |
| Abnormal | 349 | 471 |

Īstajā dzīvē nebūtu tā, ka visiem ar "Critical" ir depresija un nevienam ar "Good" tās nav. Domāju, ka šie dati ir daļēji ģenerēti pēc vienkāršiem noteikumiem vai arī veselības stāvoklis ir novērtēts kopā ar depresiju (garīgā veselība ir daļa no veselības). Tātad modelis faktiski nevis "atklāj" depresiju, bet nolasa to no kolonnas, kas jau satur gandrīz to pašu informāciju.

## 5. Rinda, kurā modelis kļūdās

Rinda 2890 failā `tirs.csv` (skaitot no 0, failā tā ir 2892. rinda kopā ar virsrakstu):

```
Male,26,Rich class,Single,Unmarried,Family,2,2.8,1,Abnormal,6500,Rajshahi,1
```

Īstā atbilde ir 1 (ir depresija), bet modelis prognozēja 0.

Kāpēc, manuprāt: `Health_condition` ir "Abnormal", un tā ir vienīgā grupa, kur atbildes ir jauktas (349 pret 471). Tālāk koks skatās uz citām kolonnām. Starp studentiem ar "Abnormal" + "Single" tie, kam `Family_background` = "Rich class", gandrīz visi ir bez depresijas (38 bez, tikai 7 ar). Šis students ir tieši no šiem 7 izņēmumiem: bagāts, bet ar depresiju. Modelis spriež pēc vairākuma, tāpēc retais gadījums tam paliek nepareizs.

## 6. Ko ar šo modeli NEDRĪKST darīt?

Šo modeli nedrīkst izmantot, lai **noteiktu konkrētam studentam depresijas diagnozi**, piemēram, universitātes lietotnē, kas automātiski pasaka "tev nav depresijas, palīdzība nav vajadzīga". Iemesli:
- modelis kļūdās 24 reizes no 837, un kļūda "nav depresijas" cilvēkam ar depresiju var nozīmēt, ka viņš nesaņem palīdzību;
- gandrīz visa precizitāte nāk no `Health_condition`, ko kāds jau ir novērtējis, tāpēc modelis neko jaunu neatklāj;
- dati ir par studentiem Bangladešā un, visticamāk, daļēji ģenerēti, tāpēc tie neattiecas, piemēram, uz Latvijas studentiem;
- depresiju drīkst diagnosticēt tikai ārsts vai psihologs, nevis aptaujas tabula.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim un saprast, kāpēc modelis rāda tik augstu precizitāti. Neizdevās atrast datu kopu ar īstām tukšām vērtībām, un šī datu kopa, visticamāk, ir daļēji ģenerēta, tāpēc 97 % nav īsts sasniegums. Nākamreiz es pārbaudītu, cik precīzs ir modelis bez kolonnas `Health_condition`, un meklētu datus no oficiāla avota, piemēram, data.gov.lv.
