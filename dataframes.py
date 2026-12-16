"""
collection of series

"""
import pandas as pd

#creating dataframe from dict
d={
    "name":["anna","jack","maya"],
    "age":[20,30,40],
    "city":["tokyo","la","nyc"]
}


df=pd.DataFrame(d)

#creating dataframe from list
list=[
    ["anna",20],
    ["rose",21]
]

cols=["name","age"]
df2=pd.DataFrame(list,columns=cols)

# selecting cols
print(df["name"])
print(df[["name","age"]])

# create new col
df["salary"]=[100000,200000,300000]
print(df)

#remove col
print(df.drop("salary",axis=1)) # does not remove col from actual data,only gives view

df.drop("salary",axis=1,inplace=True) # removes col from actual db
print(df)

#select row
print(df.loc[0]) 
print(df.loc[[0,1]]) 

#select subset
print(df.loc[[1,2]][["age","city"]])

#conditional selection

#select ppl who are above 20
print(df[df["age"]>20])
#select ppl who are above 20 and live in la
print(df[(df["age"]>20) & (df["city"]=="la")])