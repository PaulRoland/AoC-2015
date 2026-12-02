# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import numpy as np
from collections import deque
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
circuit=dict()

start_list=list()
values=dict()
for i,line in enumerate(f):
    data=line.replace('\n','').split(' ')
    #Set value or set wire connection
    if len(data)==3:
        if data[0].isnumeric():
            values[data[2]]=np.uint16(int(data[0]))
            continue
        circuit[data[2]]=['ASSIGN',data[0]]
        continue
    
    if len(data)==5:
        from_a,from_b,to,instr=data[0],data[2],data[4],data[1]
        circuit[to]=[instr,from_a,from_b]

    from_a,to,instr=data[1],data[3],data[0]
    if len(data)==4:
        circuit[to]=[instr,from_a]
f.close()  
start_values=dict(values)

def run_circuit(values):
    stack=deque(start_list)
    stack=deque(['a'])
    while stack:
        wire = stack.popleft()
        if wire in values:
            continue
        cir = circuit[wire]
        instr=cir[0]
        from_wire=cir[1:]
        wire_values=list()
        for new_wire in from_wire:
            if new_wire in values:
                wire_values.append(values[new_wire])
            elif new_wire.isnumeric():
                wire_values.append(np.uint16(int(new_wire)))
            else:
                #Vertakkingen omhoog met hoge prioriteit
                stack.appendleft(new_wire)
                
        if len(wire_values)!=len(from_wire):
            #hertest met lagere prioriteit natuurlijk!
            stack.append(wire)
            continue
        if instr=='ASSIGN':
            values[wire]=wire_values[0]
        if instr=='NOT':
            values[wire]=~wire_values[0]
        if instr=='AND':
            values[wire] = wire_values[0] & wire_values[1]
        if instr=='OR':
            values[wire] = wire_values[0] | wire_values[1]
        if instr=='RSHIFT':
            values[wire] = wire_values[0] >> wire_values[1]
        if instr=='LSHIFT':
            values[wire] = wire_values[0] << wire_values[1]
    return values['a']

p1=run_circuit(values)
print("Part 1",p1)
new_values=start_values
new_values['b']=p1
print("Part 2",run_circuit(new_values))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))