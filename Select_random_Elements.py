import numpy as np

a= np.array([10,20,30,40,50,60,70])

result=np.random.choice(a,size=3,replace=False)
print("Selected Elements:",result)