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
    [l,w,h]=[int(d) for d in line.split('x')]
    p1+=2*l*w+2*w*h+2*h*l+min(l*w,w*h,h*l)
    p2+=l*w*h+2*min(l+w,w+h,h+l)
f.close()

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))