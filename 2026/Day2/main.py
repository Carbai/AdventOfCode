import os
from collections import Counter
filepath='/Users/carbai/Projects/Personal/AdventOfCode/AdventOfCode/2026/Day2'
filename='input.txt'

with open(os.path.join(filepath,filename)) as f:
    program=[i for i in f.read()]

waypoints_map={'r':0,
               'o':1,
               'y':2,
               'g':3,
               'b':4,
               'v':5}

n_program=[waypoints_map[i] for i in program]

def calc_dist(i,j):
    if i-j<=0:
        return 6+(i-j)
    return i-j

def p2_program(lst:list,n_program=[0,5,4,3,2,1]) -> tuple:
    cnt=Counter(lst)
    n_program=[i for i in n_program if i in cnt.keys()]
    distance=sum([(i-1)*6 for i in cnt.values()])
    return n_program,distance

def calc_solution(n_program:list, dist=0):
    for n, i in enumerate(n_program[1:]):
        dist+=calc_dist(i,n_program[n])
    return dist

print('Part one: ', calc_solution(n_program))
print('Part two: ', calc_solution(p2_program(n_program)[0],p2_program(n_program)[1]))




