# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

def string_to_molecules(string):
     molecules=list()
     last=string[0]
     for s in string[1:]:

         if s.islower():
             last=last+s
         else:
             molecules.append(last)
             last=s

     molecules.append(last)    
     return molecules

def get_molecule_options(molecules,changes):
    pos_strings=list()
    for i,mol in enumerate(molecules):
        if mol not in changes:
            continue
        before=''.join(molecules[:i])
        after=''.join(molecules[i+1:])
        for change in changes[mol]:
            pos_strings.append(before+change+after)
    return list(set(pos_strings))

import time
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
changes=dict()
reverse=dict()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    if line=='':
        break
    [a,b]=line.split(' > ')
    if a in changes:
        changes[a].append(b)
    else:
        changes[a]=[b]
    reverse[b]=a
string=f.readline().replace('\n','')
medicine=string
f.close()


molecules=string_to_molecules(string)
molecules_options=get_molecule_options(molecules,changes)

print("Part 1",len(molecules_options))      


end='e'
string=medicine
#Probeer achterste voren bij e te komen, vervang steeds een zo lang mogelijk deel om zo snel mogelijk bij e te komen!
#Lijst van alle omgedraaide opties, gesorteerd op lengte en alfabet
reverse_keys=sorted(list(reverse.keys()),key= lambda a: [len(a),a],reverse=True)

steps=0
while string!=end:
    #print(string)
    #Vervang direct de langste die je tegenkomt en ga door
    for change in reverse_keys:
        if change in string:
            #print(change,reverse[change])
            ind=string.find(change)
            #Plak de string weer inelkaar
            string=string[:ind]+reverse[change]+string[ind+len(change):]
            steps+=1
            break
print("Part 2",steps)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))