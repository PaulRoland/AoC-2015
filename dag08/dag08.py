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
for i,line in enumerate(f):
    line=line.replace('\n','')
    start_line=line
    start_l=len(line)
    line=line[1:-1]
    line=line.replace(r'\\','a')
    line=line.replace(r'\"','a')
    x=re.findall(r'\\x[0-9a-f][0-9a-f]',line)
    end_l=len(line)-3*len(x)
    p1+=start_l-end_l

    #p2
    #\ en " geven een extra teken, geheel omringen met " " geeft +2
    line=start_line
    p2+=line.count('\\')+line.count('"')+2

f.close()

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))