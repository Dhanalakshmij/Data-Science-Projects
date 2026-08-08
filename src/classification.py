from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
X,y=load_iris(return_X_y=True); m=RandomForestClassifier(random_state=42).fit(X,y); print(m.score(X,y))
