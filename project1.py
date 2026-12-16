import pandas as pd
import numpy as np

data = {
    "country": ["India", "USA", "Japan", "China", "UK", "Germany"],
    "population": [1400, 331, 125, 1440, np.nan, 83],
    "area": [3287, 9834, 378, 9597, 243, np.nan],
    "gdp": [3.5, 25, 4.2, 17, 3.1, 4.5]
}

df = pd.DataFrame(data)

cols=["a","b","c"]
s=pd.Series([10,20,30],cols)
print(s)

data = {
    "name": ["Amit", "Riya", "John", "Neha"],
    "age": [20, 21, 19, 22],
    "marks": [85, 90, 78, 95]
}

df1 = pd.DataFrame(data)

print(df1.head(3))
print(df1.tail(2))

print(df.shape)
print(df.columns)

print(df[(df["population"]>=100) & (df["population"]<=500)])

m=df["gdp"].min()
print(df[df["gdp"]==m])

print(df.sort_values(by="gdp"))

df["new"]=np.where(df["population"]>100,"high","low")
print(df)

print(df["population"].sum())

print(df[df["gdp"]>df["gdp"].mean()])

print(df.sort_values("population"))

df=df.rename(columns={"gdp","GDP"})