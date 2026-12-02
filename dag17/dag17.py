# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""
def fill_cont(vol,had,containers,i_start):
    global min_sol,p2
    sol=0
    if vol<0:
        return 0
    if vol==0:
        if len(had)<min_sol:
            min_sol=len(had)
            p2=0
        if len(had)==min_sol:
            p2+=1
        return 1
    
    for i,lit in enumerate(containers):
        #Geen permutaties van dezelfde oplossing, door maar in 1 richting door de lijst te mogen gaan
        if i<i_start:
            continue
        if i in had:
            continue
        new_had=list(had)
        new_had.append(i)
        sol+=fill_cont(vol-lit,new_had,containers,i)
    return sol

import time
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
containers=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    containers.append(int(line))
f.close()
#containers=[20,15,10,5,5]
containers.sort(reverse=True)
vol=150
#vol=25
min_sol=100
p1=fill_cont(vol,[],containers,0)
print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))