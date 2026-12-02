# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import numpy as np
import re
start_time = time.time_ns()
p1=0
p2=0
lights=np.zeros((1000,1000))
lights2=np.zeros((1000,1000))
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
    if line=='\n':
        break
    [a,b,c,d] = [int(d) for d in re.findall('\d+',line)]
    c1,c2,c3,c4=min(a,c),max(a,c)+1,min(b,d),max(b,d)+1
    if 'off' in line:
        lights[c1:c2,c3:c4]=0
        lights2[c1:c2,c3:c4][lights2[c1:c2,c3:c4]>0]-=1
    elif 'toggle' in line:
        lights[c1:c2,c3:c4]=lights[c1:c2,c3:c4]*-1+1
        lights2[c1:c2,c3:c4]+=2
    else:
        lights[c1:c2,c3:c4]=1      
        lights2[c1:c2,c3:c4]+=1 
    
f.close()



print("Part 1",np.sum(lights))
print("Part 2",np.sum(lights2))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))