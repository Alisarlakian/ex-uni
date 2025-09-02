import numpy as np
import matplotlib.pyplot as plt

limit = np.linspace(-5,5,500)
class plot:
    def __init__(self,limit):
        self.limit = limit
    def x3(self):
        plt.plot(self.limit,[i**3 for i in self.limit],"--")
        plt.title("plot of x^3")
        plt.xlabel("X")
        plt.ylabel("f(x)")
        plt.show()
    def cos(self):
        plt.plot(self.limit,[np.cos(1.2*i) for i in self.limit],"g--")
        plt.plot(self.limit,[np.exp(-i**2) for i in self.limit],"r")
        plt.grid()
        plt.title("plot of exp and cos")
        plt.xlabel("X")
        plt.ylabel("f(x)")
        plt.legend(["cos(1.2x)","exp(-x^2)"])
        plt.show()
    def rangi(self):
        plt.plot(self.limit,[i**3 for i in self.limit],"r")
        plt.fill_between(self.limit,[i**3 for i in self.limit])
        plt.show()
pl = plot(limit)
pl.rangi()
pl.cos()
pl.x3()