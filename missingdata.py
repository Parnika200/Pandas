import pandas as pd
import numpy as np

d={
    "A":[1,2,np.nan,3],
    "B":[3,9,2,np.nan],
    "C":[3,9,2,4]
}

df=pd.DataFrame(d)

print(df.isna())
print(df.isna().sum())

#remove rows with nan values

print(df.dropna())

#fill na values with 0

print(df.fillna(0))

#col wise diff values
print(df.fillna(value={"A":10,"B":20,"C":30}))