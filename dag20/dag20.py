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
inp=34000000

def house_score(n):
    if n in mem:
        return mem[n]
    presents=0
    for m in range(1,n+1):
        if n%m==0:
            presents+=m*10
    mem[n]=presents
    return presents

def house_score2(n):
    if n in mem2:
        return mem2[n]
    presents=0
    for m in range(n//50,n+1):
        if n%m==0:
            presents+=m*11
    mem2[n]=presents
    return presents

#Voeg zoveel mogelijk unieke divisors toe zonder het getal onnodig hoger te maken
#1x2x3x4x5x7x9x11*13
#Daarna steeds een refinement om te kijken of nauwkeuriger beter is, met vorige n als upperbound

primes=[1,2,3,5,7,11,13]
max_n=100
base=1*2*3*5*7*11*13
best=0
optimum=False
mem=dict()
while primes:
    if optimum==True:
        break
    for n in range(1,max_n+1):
        a=house_score(base*n)
        if a>inp:
            print(base*n,a,max_n)
            if best==base*n:
                optimum=True
                break
            best=base*n
            max_n=primes[-1]*n
            base=base//primes[-1]
            primes=primes[:-1]
            break
print("Part 1",best)


primes=[1,2,3,5,7,11,13]
max_n=100
base=1*2*3*5*7*11*13
best=0
mem2=dict()
optimum=False
while primes:
    if optimum==True:
        break
    for n in range(1,max_n+1):
        a=house_score2(base*n)
        if a>inp:
            print(base*n,a,max_n)
            if best==base*n:
                optimum=True
                break
            best=base*n
            max_n=primes[-1]*n
            base=base//primes[-1]
            primes=primes[:-1]
            break
print("Part 2",best)            
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
