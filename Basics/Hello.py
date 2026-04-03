import numpy as np
import matplotlib.pyplot as plt

a=np.linspace(-10,11,100)
z=np.zeros(len(a))
b=np.sin(a)


plt.plot(a,b,":^")
plt.show() 
