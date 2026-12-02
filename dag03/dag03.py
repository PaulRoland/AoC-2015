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
trans={'v':(1,0),'^':(-1,0),'>':(0,1),'<':(0,-1)}
def update_locs(instr,locs):

    r=0
    c=0
    for s in instr:
        r+=trans[s][0]
        c+=trans[s][1]
        if (r,c) not in locs:
            locs.add((r,c))
    return locs
                    
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('\n','')
f.close()

locs_p1 = update_locs(line,{(0,0)}) 
locs_p2= update_locs(line[1::2],update_locs(line[::2],{(0,0)}))

print("Part 1",len(locs_p1))
print("Part 2",len(locs_p2))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))