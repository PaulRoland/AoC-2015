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
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
f.close()

floor=0
for n in range(0,len(line)):
    if line[n]=='(': 
        floor+=1
    else:
        floor-=1
    #print(n+1,floor)
    if floor<0:
        break


print("Part 1",p1)
print("Part 2",n+1)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))