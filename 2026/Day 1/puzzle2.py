import sys
from collections import Counter

sys.path.insert(1, "\\".join(sys.path[0].split("\\")[:4]))

from dataLoader import *

data = getData(2026, 1, DataType.SPLITLINES)


data = list(Counter(data).items())
data = sorted(data, key=lambda x: x[1])[:3]


mult = 1
for (number, count) in data:
    mult *= int(number)

print(mult)