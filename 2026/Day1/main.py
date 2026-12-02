import os
from collections import Counter
import math

filepath='/Users/carbai/Projects/Personal/AdventOfCode/AdventOfCode/2026/Day1'
filename='input.txt'

with open(os.path.join(filepath,filename)) as f:
    lst=f.read().splitlines()

cnt=Counter(lst)
sorted_cnt=dict(sorted(cnt.items(), key=lambda item: item[1]))
p1 = list(sorted_cnt.keys())[-3:]
p2 = list(sorted_cnt.keys())[:3]
print('Part one:', math.prod([int(i) for i in p1]))
print('Part two:', math.prod([int(i) for i in p2]))