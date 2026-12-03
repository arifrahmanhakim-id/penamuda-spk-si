"""Bab 11: mahasiswa berisiko berhenti studi."""
import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import (DecisionTreeClassifier,
                          export_text)

df = pd.read_csv("data/mahasiswa.csv",
                 index_col="nim")
X, y = df.drop(columns="berisiko"), df["berisiko"]
Xl, Xu, yl, yu = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=1)

model = {
    "pohon": DecisionTreeClassifier(
        max_depth=3, min_samples_leaf=15,
        random_state=1),
    "bayes": GaussianNB(),
}
baris = []
for nama, m in model.items():
    peluang = m.fit(Xl, yl).predict_proba(Xu)[:, 1]
    for ambang in [0.5, 0.3]:
        p = (peluang > ambang).astype(int)
        cm = confusion_matrix(yu, p)
        tn, fp, fn, tp = cm.ravel()
        baris.append(dict(
            model=nama, ambang=ambang, TP=tp, FN=fn,
            FP=fp, TN=tn,
            presisi=round(tp / (tp + fp), 2),
            recall=round(tp / (tp + fn), 2)))
print(pd.DataFrame(baris).to_string(index=False))
print(export_text(model["pohon"],
                  feature_names=list(X.columns),
                  show_weights=True,
                  decimals=2))
