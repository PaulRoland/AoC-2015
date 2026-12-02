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

def analyse(string,obj_arr,depth):
    total=0
    count=0
    start_i=0
    end_i=0
    print(depth,len(string))
    counting=''
    count=0
    new_string=''
    for i,s in enumerate(string):
        #print(s,counting)
        #break in parts of {      }  or [   ] analyse what is not inbetween { [] } etc.
        if s=='{' and (counting=='{' or counting==''):
            if count==0:
                start_i=i
            counting='{'
            count+=1
            #print(count,i,s)
        elif s=='}' and counting=='{':
            count-=1
            #print(count,i,s)
            if count==0:
                end_i=i
                counting=''
                #print(start_i,end_i)
                total+=analyse(string[start_i+1:end_i],'object',depth+1)
        elif s=='[' and (counting=='[' or counting==''):
            #print("joe")
            if count==0:
                start_i=i
            counting='['
            count+=1            
        elif s==']' and counting=='[':
            count-=1
            if count==0:
                end_i=i
                counting=''
                total+=analyse(string[start_i+1:end_i],'array',depth+1)
        elif count==0:
            new_string+=s
    #print(len(string),':',new_string,obj_arr,total)
    print(depth,len(string),obj_arr,('red' not in string),total)
    print(new_string)
    if obj_arr=='object':
        return (total+sum([int(d) for d in re.findall('-*\d+',new_string)]))*('red' not in new_string)
    else:
        return total+sum([int(d) for d in re.findall('-*\d+',new_string)])


f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    nums=[int(d) for d in re.findall('-*\d+',line)]
f.close()
p2=analyse(line,'',0)

print("Part 1",sum(nums))
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))