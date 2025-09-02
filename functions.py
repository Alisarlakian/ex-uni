import numpy as np
import matplotlib.pyplot as plt

def plot_normal_dist(n,mean = 0,std= 1):
    data = np.random.normal(mean,std,n)
    plt.hist(data,bins=100)
    plt.title(f"normal distribution (n={n},mean=0,std=1)")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.grid()
    plt.show()
plot_normal_dist(10)
plot_normal_dist(1000)
plot_normal_dist(100000)