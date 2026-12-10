# Pirmais modelis no nulles: studentu depresijas prognoze

Projekts paņem neapstrādātu datu kopu par studentiem (Kaggle, "Student Depression Detection Dataset"), iztīra to un apmāca lēmumu koku, kas prognozē, vai studentam ir depresija. Rezultāti un secinājumi ir failā `rezultati.md`.

## Faili

- `dati/Student_Depression_Dataset.csv`: oriģinālā datu kopa, nemainīta
- `dati/AVOTS.txt`: saite, lejupielādes datums, licence
- `01_tirisana.py`: iztīra datus un saglabā `tirs.csv`
- `02_modelis.py`: apmāca modeli, izvada precizitāti, bāzes līniju, svarīgākās kolonnas un vienu kļūdainu rindu
- `tirs.csv`: iztīrītie dati
- `rezultati.md`: rezultātu skaidrojums un pašvērtējums

## Vajadzīgās bibliotēkas

Python 3 un:

```
pip install pandas scikit-learn
```

## Kā palaist

No projekta mapes:

```
python 01_tirisana.py
python 02_modelis.py
```

Pirmais skripts izveido `tirs.csv`, otrais to nolasa, tāpēc tie jāpalaiž šādā secībā.
