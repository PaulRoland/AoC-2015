# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

def match_2(items,match):
    #print(items)
    #print(match)
    # print()
    for item in items:

        if item=='cats'and items[item]<=match[item]: return 0
        elif item=='trees' and items[item]<=match[item]: return 0
        elif item=='pomeranians' and items[item]>=match[item]: return 0
        elif item=='goldfish' and items[item]>=match[item]: return 0
        
        elif item not in ['cats','trees','pomeranians','goldfish'] and match[item]!=items[item]:
            return 0
    return 1

def match_1(items,match):
    for item in items:
        if match[item]!=items[item]:
            return 0
    return 1

import time
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
sues=list()
for i,line in enumerate(f):
    data=line.replace('\n','').replace(':','').replace(',','').split(' ')
    sues.append({})
    for a,b in zip(data[2::2],data[3::2]):
        sues[i][a]=int(b)
    
f.close()

match={'children': 3,
'cats': 7,
'samoyeds': 2,
'pomeranians': 3,
'akitas': 0,
'vizslas': 0,
'goldfish': 5,
'trees': 3,
'cars': 2,
'perfumes': 1}

for i,items in enumerate(sues):
    if match_1(items,match):
        p1=i+1
        break
for i,items in enumerate(sues):
    if match_2(items,match):
        p2=i+1
        print(p2)         
        
        

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))