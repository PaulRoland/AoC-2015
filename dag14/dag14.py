# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import re
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
deers=dict()
for i,line in enumerate(f):
    deers[line.replace('\n','').split(' ')[0]]=[int(d) for d in re.findall('\d+',line)]
    
    
f.close()
tim=2503
max_dist=0
for deer in deers:
    deers[deer].append(0)
    sp,dur,rest,wins = deers[deer]
    dist=tim//(dur+rest)*sp*dur+min(dur,tim%(dur+rest))*sp
    print(deer,dist)
    if dist>max_dist:
        max_dist=dist
 
deer_1=list()
for tim in range(1,tim+1):
    max_dist=0
    win_deer=''
    for deer in deers:
        sp,dur,rest,wins = deers[deer]
        dist=tim//(dur+rest)*sp*dur+min(dur,tim%(dur+rest))*sp

        if dist>max_dist:
            win_deer=[deer]
            max_dist=dist
        elif dist==max_dist:
            win_deer.append(deer)
            
    for deer in win_deer:
        deers[deer][3]+=1

max_points=0
for deer in deers:    
    max_points=max(max_points,deers[deer][3])

print("Part 1",max_dist)
print("Part 2",max_points)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))