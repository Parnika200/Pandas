import pandas as pd

data={
    "category":["a","b","c","a","b","b","c"],
    "score":["s1","s2","s1","s2","s1","s2","s1"],
    "sales":[100,2000,4000,400,200,200,200],
    "qty":[1,2,4,6,7,33,6],
    "date": ["2026-12-15", "2026-12-16", "2026-12-17","2026-12-15", "2026-12-16", "2026-12-17","2026-12-17"]
}

data["date"]=pd.to_datetime(data["date"])

df=pd.DataFrame(data)

#GROUP BY
s=df.groupby("category")

#print by category
for i,v in s:
    print(i)
    print(v)
   
#show category wise sum of sales
print(df.groupby("category")['sales'].sum())

#group by stores and show sum
a=df.groupby("score")
for i,v in a:
    print(i)
    print(v)

print(df.groupby("score")['qty'].sum())

#AGGREGATION
print(df["sales"].mean())
print(df["sales"].count())
print(df['sales'].median())
print(df['sales'].max())