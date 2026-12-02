# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

def turns(hp1,dmg1,arm1,hp2,dmg2,arm2):
    turns1_needs=10**99
    turns2_needs=10**99
    if dmg1>arm2:
        turns1_needs=-(-hp2//(dmg1-arm2))
    if dmg2>arm1:
        turns2_needs=-(-hp1//(dmg2-arm1))
    return turns1_needs,turns2_needs

import time
import re
from itertools import combinations
start_time = time.time_ns()

f = open("input.txt", "r")
store=dict()
store_type=''
for i,line in enumerate(f):
    line=line.replace(' +1','+').replace(' +2','++').replace(' +3','+++').replace('\n','')
    if 'Weapons:' in line:
        store_type='Weapons'
        store[store_type]=[]
        continue
    if 'Armor:' in line:
        store_type='Armor'
        store[store_type]=[[0,0,0]] #No armor is an option
        continue
    if 'Rings:' in line:
        store_type='Rings'
        store[store_type]=[[0,0,0],[0,0,0]] #No out of two rings is an option
        continue
    #print(line)
    if len(line)>1:
        store[store_type].append([int(d) for d in re.findall('\d+',line)])
f.close()

boss_hp=100
boss_dmg=8
boss_arm=2
own_hp=100

shopping_list=list()
#Lijst van alles wat te koop is gesorteerd 
for [cost1,dmg1,arm1] in store['Weapons']:
    for [cost2,dmg2,arm2] in store['Armor']:
        for [cost3,dmg3,arm3],[cost4,dmg4,arm4] in combinations(store['Rings'],2):
            shopping_list.append((cost1+cost2+cost3+cost4,dmg1+dmg2+dmg3+dmg4,arm1+arm2+arm3+arm4))
shopping_list.sort()

for cost,own_dmg,own_arm in shopping_list:
    turns_player,turns_boss = turns(own_hp,own_dmg,own_arm,boss_hp,boss_dmg,boss_arm)
    if turns_player<=turns_boss and turns_player<10**99:
        p1=cost
        break

shopping_list.sort(reverse=True)
for cost,own_dmg,own_arm in shopping_list:
    turns_player,turns_boss = turns(own_hp,own_dmg,own_arm,boss_hp,boss_dmg,boss_arm)
    if turns_boss<turns_player and turns_boss<10**99:
        p2=cost
        break

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))