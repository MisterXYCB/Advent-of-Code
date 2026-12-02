import sys
from collections import Counter

sys.path.insert(1, "\\".join(sys.path[0].split("\\")[:4]))

from dataLoader import *

data = getData(2026, 1, DataType.SPLITLINES)


data = Counter(data)

mult = 1
for (number, count) in data.most_common(3):
    mult *= int(number)

print(mult)