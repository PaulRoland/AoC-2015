# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import hashlib
start_time = time.time_ns()
p1=0
p2=0


while True:   
    code='bgvyzdsv'+str(p1)
    md5_code=hashlib.md5(code.encode('utf-8')).hexdigest()
    if md5_code[:5]=='00000':
        break
    p1+=1
    
while True:   
    code='bgvyzdsv'+str(p2)
    md5_code=hashlib.md5(code.encode('utf-8')).hexdigest()
    if md5_code[:6]=='000000':
        break
    p2+=1


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))