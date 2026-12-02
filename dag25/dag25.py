# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()




def triangle_number(r,c):
    #   | 1   2   3   4   5   6  
    #---+---+---+---+---+---+---+
    # 1 |  1   3   6  10  15  21
    # 2 |  2   5   9  14  20
    # 3 |  4   8  13  19
    # 4 |  7  12  18
    # 5 | 11  17
    # 6 | 16
    return c+(r+c-2)*(r+c-1)//2

inp_row=3010
inp_column=3019
n=triangle_number(inp_row,inp_column)
p1=20151125
for a in range(1,n):
    p1=(p1*252533)%33554393
print("Part 1",n,p1)
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))