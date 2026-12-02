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

def nice_string1(string):
    #does not contain ab,cd,pq,xy
    for reject in ['ab','cd','pq','xy']:
        if reject in string:
            return 0
        
    #3x aeiou
    vowels = re.findall('[aeiou]',string)
    if len(vowels)<3:
        return 0
    #1x double letter
    double_l = re.findall(r'(.)\1+',string)
    if len(double_l)>0:
        return 1
    return 0


def nice_string2(string):
    #Check x_x
    valid=False
    for s1,s2 in zip(string,string[2:]):
        if s1==s2:
            valid=True
            break
    if valid==False:
        return 0
    print(string)
    
    ## check if characters xy is repeated
    for ind in range(0,len(string)-3):
        #pair of letters
        ss=string[ind:ind+2]
        #check if it is in the remainder
        if ss in string[ind+2:]:
            return 1
    return 0    
    

f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    p1+=nice_string1(line)
    p2+=nice_string2(line)
f.close()



print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))