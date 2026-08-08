from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
X,y=load_diabetes(return_X_y=True); m=LinearRegression().fit(X,y); print("R2:",m.score(X,y))
