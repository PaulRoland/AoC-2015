# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

def product(weights):
    n=1
    for a in weights:
        n=n*a
    return n

def find_weights(weight,used,min_ind,factor):
    global count
    global min_length
    global total_weight
    global qe
    
    count+=1
    if len(used)>min_length:
        return
    
    if weight==total_weight//factor:
        if len(used)<min_length:
            qe=product(used)
            min_length=min(min_length,len(used))
            print(qe,used)
            return
        elif len(used)==min_length:
            qe=min(qe,product(used))
            #print(min_length,qe,product(used))
            return
        return
    
    if len(used)==min_length:
        return
    
    for ind_offset,w in enumerate(weights[min_ind:]): #Only search forward in list
        new_used=list(used)
        new_used.append(w)
        find_weights(weight+w,new_used,min_ind+1+ind_offset,factor)
    


import time
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
weights=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    weights.append(int(line))
    
f.close()

total_weight=sum(weights)
#Find smallest group of weights to go in the front
min_length=10
count=0
qe=10**99
find_weights(0,[],0,3)
print("Part 1",qe)

min_length=10
qe=10**99
count=0
find_weights(0,[],0,4)
print("Part 2",qe,count)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))