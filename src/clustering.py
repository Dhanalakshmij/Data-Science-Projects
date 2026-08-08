from sklearn.cluster import KMeans
X=[[1,1],[1,2],[8,8],[9,8]]; print(KMeans(2,random_state=42,n_init=10).fit_predict(X))
