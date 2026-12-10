import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score

# chitaem uzhe pochishennye dannye kotorye sdelal 01_tirisana.py
df = pd.read_csv("tirs.csv")

# X eto vse kolonki krome otveta, y eto to chto predskazyvaem (Depression 1 ili 0)
X = df.drop(columns="Depression")
y = df["Depression"]

# tekstovye kolonki perevodim v nomera kategorij (naprimer Dhaka=2), derevu reshenij etogo hvataet potomu chto ono prosto delit po porogu
teksta_kolonnas = ["Gender", "Family_background", "Relationship_status", "Marital_status",
                   "Living_style", "Health_condition", "Home_division"]
for kolonna in teksta_kolonnas:
    X[kolonna] = X[kolonna].astype("category").cat.codes

# delim 80% na trenirovku i 20% na test, stratify chtoby dolja depressii byla odinakovaja v obeih chastjah, random_state chtoby rezultat ne menjalsja pri kazhdom zapuske
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# derevo reshenij, glubina 4 chtoby ono ne zauchilo trenirovochnye dannye naizust i ego mozhno bylo objasnit
modelis = DecisionTreeClassifier(max_depth=4, random_state=42)
modelis.fit(X_train, y_train)
prognozes = modelis.predict(X_test)
modela_precizitate = accuracy_score(y_test, prognozes)

# bazovaja linija: "model" kotoraja vsegda govorit samyj chastyj otvet (u nas eto 0 = net depressii)
bazes_linija = DummyClassifier(strategy="most_frequent")
bazes_linija.fit(X_train, y_train)
bazes_precizitate = accuracy_score(y_test, bazes_linija.predict(X_test))

print(f"Modela precizitate:  {modela_precizitate:.3f}")
print(f"Bazes linija:        {bazes_precizitate:.3f}")
if modela_precizitate <= bazes_precizitate:
    print("Modelis NEPARSPEJ bazes liniju!")
else:
    print(f"Modelis ir labaks par bazes liniju par {modela_precizitate - bazes_precizitate:.3f}")

# feature_importances_ pokazyvaet naskolko kazhdaja kolonka pomogla derevu delit dannye, berem dve samye bolshie
svarigums = pd.Series(modelis.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nDivas svarigakas kolonnas:")
print(svarigums.head(2))

# ishhem odnu stroku v teste gde model oshiblas, chtoby razobrat ee v rezultati.md
kludas = X_test[prognozes != y_test]
print(f"\nKludainas rindas testa: {len(kludas)} no {len(X_test)}")
pirma = kludas.index[0]
print(f"Piemers (rinda {pirma} faila tirs.csv, skaitot no 0):")
print(df.loc[pirma])
print("Modelis prognozeja:", modelis.predict(X_test.loc[[pirma]])[0])
