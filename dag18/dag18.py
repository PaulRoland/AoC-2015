# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
def run_conways(lights_on,bounds=False):
    new_lights=set()
    ##Store [is_on_now,nbrs]
    lights_nbrs=dict()    
    
    for (r,c) in lights_on:
        if (r,c) in lights_nbrs:
            lights_nbrs[(r,c)][0]=1
        else:
            lights_nbrs[(r,c)]=[1,0]
        #Check alle 8 buren    
        for [dr,dc] in [[-1,-1],[-1,0],[-1,1],[0,1],[1,1],[1,0],[1,-1],[0,-1]]:
            key=(r+dr,c+dc)
            if key in lights_nbrs:
                lights_nbrs[key][1]+=1
            else:
                lights_nbrs[key]=[0,1]
    for (r,c) in lights_nbrs:
        #Blijf binnen de perken!
        if bounds!=False:
            if r<0 or r>bounds[2] or c<0 or c>bounds[3]:
                continue
        #Zelf aan en aantal buren
        is_on,nbrs=lights_nbrs[(r,c)]
        if is_on==1 and (nbrs==2 or nbrs==3): #Was al aan condities
            new_lights.add((r,c))    
        elif is_on==0 and nbrs==3: #Was nog niet aan condities
            new_lights.add((r,c))            

    return set(new_lights)

lights_on=set()
bounds=[0,0,0,0]
f = open("input.txt", "r")
for r,line in enumerate(f):
    line=line.replace('\n','')
    for c,s in enumerate(line):
        if s=='#':
            lights_on.add((r,c))
f.close()
start_lights=set(lights_on)
bounds=[0,0,r,c] #including: [0,0,99,99] r = 0 t/m 99 c=0 t/m 99
n_days=100

#p1
for days in range(1,n_days+1):
    lights_on=run_conways(lights_on,bounds)
total_p1=len(lights_on)                 
     

lights_on=start_lights
lights_on.add((0,0))
lights_on.add((bounds[2],bounds[3]))
lights_on.add((0,bounds[3]))
lights_on.add((bounds[2],0))
for days in range(1,n_days+1):
    lights_on=run_conways(lights_on,bounds)
    lights_on.add((0,0))
    lights_on.add((bounds[2],bounds[3]))
    lights_on.add((0,bounds[3]))
    lights_on.add((bounds[2],0))
total_p2=len(lights_on)              



print("Part 1",total_p1)
print("Part 2",total_p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))