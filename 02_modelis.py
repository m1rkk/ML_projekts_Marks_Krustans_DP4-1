import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

# nolasām jau iztīrītos datus, ko izveidoja 01_tirisana.py
df = pd.read_csv("tirs.csv")

# X ir visas kolonnas, izņemot atbildi, y ir tas, ko prognozējam (Depression 1 vai 0)
X = df.drop(columns="Depression")
y = df["Depression"]

# teksta kolonnas pārvēršam kategoriju numuros (piemēram, Dhaka=2), lēmumu kokam ar to pietiek, jo tas vienkārši dala pēc sliekšņa
teksta_kolonnas = ["Gender", "Family_background", "Relationship_status", "Marital_status",
                   "Living_style", "Health_condition", "Home_division"]
for kolonna in teksta_kolonnas:
    X[kolonna] = X[kolonna].astype("category").cat.codes

# sadalām 80% treniņam un 20% testam, stratify, lai depresijas daļa abās daļās būtu vienāda, random_state, lai rezultāts nemainītos katrā palaišanā
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# lēmumu koks ar dziļumu 4, lai tas neiemācītos treniņa datus no galvas un to varētu izskaidrot
modelis = DecisionTreeClassifier(max_depth=4, random_state=42)
modelis.fit(X_train, y_train)
prognozes = modelis.predict(X_test)
modela_precizitate = accuracy_score(y_test, prognozes)

# bāzes līnija: "modelis", kas vienmēr saka biežāko atbildi (mums tā ir 0 = nav depresijas)
bazes_linija = DummyClassifier(strategy="most_frequent")
bazes_linija.fit(X_train, y_train)
bazes_precizitate = accuracy_score(y_test, bazes_linija.predict(X_test))

print(f"Modela precizitate:  {modela_precizitate:.3f}")
print(f"Bazes linija:        {bazes_precizitate:.3f}")
if modela_precizitate <= bazes_precizitate:
    print("Modelis NEPARSPEJ bazes liniju!")
else:
    print(f"Modelis ir labaks par bazes liniju par {modela_precizitate - bazes_precizitate:.3f}")

# feature_importances_ parāda, cik daudz katra kolonna palīdzēja kokam sadalīt datus, ņemam divas lielākās
svarigums = pd.Series(modelis.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nDivas svarigakas kolonnas:")
print(svarigums.head(2))

# meklējam vienu rindu testā, kur modelis kļūdījās, lai to izanalizētu rezultati.md
kludas = X_test[prognozes != y_test]
print(f"\nKludainas rindas testa: {len(kludas)} no {len(X_test)}")
pirma = kludas.index[0]
print(f"Piemers (rinda {pirma} faila tirs.csv, skaitot no 0):")
print(df.loc[pirma])
print("Modelis prognozeja:", modelis.predict(X_test.loc[[pirma]])[0])
