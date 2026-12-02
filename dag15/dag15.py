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
import re
f = open("input.txt", "r")
ingrs=dict()
for i,line in enumerate(f):

    ingrs[line.split(':')[0]]=[int(d) for d in re.findall('-*\d+',line)]
    
f.close()
spoons=100
cal_goal=500
p1=0
p2=0
for a in range(0,spoons+1):
    for b in range(0,spoons+1-a):
        for c in range(0,spoons+1-a-b):
            d=100-(a+b+c)
            cap,dur,fla,tex,cal=[0,0,0,0,0]
            for ingr,n in zip(ingrs,[a,b,c,d]):
                cap+=ingrs[ingr][0]*n
                dur+=ingrs[ingr][1]*n
                fla+=ingrs[ingr][2]*n
                tex+=ingrs[ingr][3]*n
                cal+=ingrs[ingr][4]*n
            score=max(0,cap)*max(0,dur)*max(0,fla)*max(tex,0)
            if score>p1:
                p1=score
            if score*(cal==cal_goal)>p2:
                p2=score
        

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))