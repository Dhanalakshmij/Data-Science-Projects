import pandas as pd
df=pd.DataFrame({"a":[1,None,3],"b":[4,5,None]}); print(df.fillna(df.mean(numeric_only=True)))
