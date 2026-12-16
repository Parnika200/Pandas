import pandas as pd

d={
    "id":[1,2,3,4,5],
    "name":["anna","maya","jack","lara","mira"],
    "dep":["HR","IT","finance","IT","HR"]
}

d2={
    "id":[1,2,3,6,7],
    "salary":[1000,2000,40000,5000,40000],
    "bonus":[1000,30000,300,300,300]
}

df1=pd.DataFrame(d)
df2=pd.DataFrame(d2)

# MERGE - merge should have common col for merging. it will merge on common columns

print(pd.merge(df1,df2,on="id",how="inner")) # show only matching values
print(pd.merge(df1,df2,on="id",how="outer")) #shows all values
print(pd.merge(df1,df2,how="left")) 

#print(pd.merge(df1,df2,on="name")) will give error as name does not exist in both frames

"""
CONCAT - does not require common cols

"""
print("\n")
print(pd.concat([df1,df2]))


#df.sort_values(by="gdp", ascending=False).head(3)
