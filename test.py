
"""
price_per_gallon = 294

# rewards = ("- 0.10", "- 0.05", "* 0.95", "* 0.97", "* 0.975", "* 0.98", "* 0.985", "* 0.99")

rewards = {"0.95", "0.97", "0.975", "0.98", "0.985", "0.99"}



for x in rewards:
  print(x + 2)
#  print(x)
#  print(price_per_gallon)
#  print(total)
"""



import numpy as np
import pandas as pd

cols = np.array([(1)-0.1, (1)-0.05, .95, .97, 0.975, 0.98, 0.985, 0.99])  # 8 columns
#rows = np.arange(1, 91)                    # 90 rows
#rows1 = np.array([2, 3, 4, 5])
#rows = [f"R{i}" for i in range(0, len(rows1)+1)]
for i in range(1, 15, +1):
    print(f"R{i}")

matrix = rows[:, None] * cols[None, :]     # Build matrix

df = pd.DataFrame(matrix, columns=[f"C{i}" for i in range(1, len(cols)+1)])


df.insert(0, "Row", rows)



# Force pandas to show all rows and columns
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)

print(df)








