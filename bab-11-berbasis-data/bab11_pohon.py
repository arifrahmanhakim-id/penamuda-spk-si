"""Bab 11: pohon keputusan dan evaluasi."""
import pandas as pd
from sklearn.metrics import (classification_report,
                             confusion_matrix)
from sklearn.tree import (DecisionTreeClassifier,
                          export_text)

latih = pd.read_csv("data/latih.csv")
uji = pd.read_csv("data/uji.csv")
fitur = ["ipk", "hadir", "kerja"]
Xl = pd.get_dummies(latih[fitur]).astype(int)
Xu = pd.get_dummies(uji[fitur]).astype(int)

pohon = DecisionTreeClassifier(criterion="entropy",
                               random_state=0)
pohon.fit(Xl, latih["berisiko"])
print(export_text(pohon,
                  feature_names=list(Xl.columns)))
pred = pohon.predict(Xu)
print(confusion_matrix(uji["berisiko"], pred,
                       labels=["ya", "tidak"]))
print(classification_report(uji["berisiko"], pred,
                            digits=2))
