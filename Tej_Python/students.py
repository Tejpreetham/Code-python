import sys
import matplotlib
matplotlib.use('TkAgg')
import pandas as pd
import matplotlib.pyplot as plt
x = pd.read_csv('students.csv')
x.plot()
plt.show()
plt.savefig(sys.stdout.buffer)
sys.stdout.flush()