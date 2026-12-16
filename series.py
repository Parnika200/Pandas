""" 1D array able to hold any data type """
import numpy as np
import pandas as pd

list=[10,20,30]
a=np.array([10,20,30])
std={
    "name":"anna",
    "age":20
}

print(pd.Series(list)) #without labels
print(pd.Series(list,["a","b","c"])) #with labels

print(pd.Series(a))
print(pd.Series(std))