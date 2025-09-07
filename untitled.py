import sys, platform
print(sys.version)
print(platform.platform())
sum(x*x for x in range(10))

# 필요한 경우: pip install pandas matplotlib
import matplotlib.pyplot as plt

plt.plot([1,2,3,4],[1,4,9,16])
plt.title("Quick check")
plt.show()

