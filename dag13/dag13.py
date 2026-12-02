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
f = open("input.txt", "r")
happ1=dict()
happ2=dict()
for i,line in enumerate(f):
    line=line.replace('(','').replace('gain ','').replace('lose ','-').replace('\n','')[:-1].split(' ')
    if line[0] in happ1:
        happ1[line[0]][line[-1]]=int(line[2])
        happ2[line[0]][line[-1]]=int(line[2])
    else:
        happ1[line[0]]={line[-1]:int(line[2])}
        happ2[line[0]]={'Paul':0,line[-1]:int(line[2])}
f.close()

happ2['Paul']={}
for key in happ2:
    happ2['Paul'][key]=0
    

def find_seating(start,had,score,happ):
    global max_p1
    if len(had)==len(happ):
        print(score)
        score+=happ[start][had[0]]+happ[had[0]][start]
        print(score)
        if score>max_p1:
            max_p1=score
            print(had,max_p1)
    for key in happ[start]:
        if key in had:
            continue
        new_had=list(had)
        new_had.append(key)
        find_seating(key,new_had,score+happ[start][key]+happ[key][start],happ)


max_p1=-10000
find_seating('Alice',['Alice'],0,happ1)
print("Part 1",max_p1)
max_p1=-10000
find_seating('Alice',['Alice'],0,happ2)
print("Part 2",max_p1)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))