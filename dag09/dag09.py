# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
p1=0
p2=0

def min_distance(start,had,length):
    global min_length
    if len(had)==8 and length<min_length:
        min_length=length
        print(min_length)
    for city,distance in distances[start]:
        if city in had:
            continue
        
        if length+distance<min_length:
            new_had=list(had)
            new_had.append(city)
            min_distance(city,new_had,length+distance)

def max_distance(start,had,length):
    global max_length
    if len(had)==8 and length>max_length:
        max_length=length
        print(max_length)
    for city,distance in distances[start]:
        if city in had:
            continue
        new_had=list(had)
        new_had.append(city)
        max_distance(city,new_had,length+distance)            


distances=dict()
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','').split(' ')
    cfrom,cto,dist=line[::2]
    dist=int(dist)
    if cfrom in distances:
        distances[cfrom].append([cto,dist])
    else:
        distances[cfrom]=[[cto,dist]]
    if cto in distances:
        distances[cto].append([cfrom,dist])
    else:
        distances[cto]=[[cfrom,dist]]    
f.close()

min_length=10**99
max_length=0
for key in distances:
    min_distance(key,[key],0)
    max_distance(key,[key],0)
    

print("Part 1",min_length)
print("Part 2",max_length)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))