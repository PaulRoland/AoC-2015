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
inp='1113122113'

ind=0
count=1
for i in range(0,50):
    last_s=inp[0]
    new_string=''
    for s in inp[1:]:
        if s==last_s:
            count+=1
        else:
            new_string+=str(count)+last_s
            count=1
            last_s=s
    new_string+=str(count)+last_s
    print(i,len(new_string))
    inp=new_string
        
    
    
    


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))