# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""
import math
import time
start_time = time.time_ns()
p1=0
p2=0

boss_hp=71
boss_dmg=10

#Name,   cost,dmg,hhp,hmana,arm,timer
effects={
'missile': [ 53,4,0,0  ,0,1],
'drain':    [73,2,2,0  ,0,1],
'shield':  [113,0,0,0  ,7,6],
'poison':  [173,3,0,0  ,0,6],
'recharge':[229,0,0,101,0,5],
'nothing':[0,0,0,0,0,1]
}

def resolve_game(pla_hp,pla_mana,boss_hp,boss_dmg,active_effects,mana_spent,hist,constant_damage):
    global min_mana
    global min_boss
    if mana_spent>min_mana:
        return
    
    #max_damage_per_turn=effects['missile'][1]+effects['poison'][1]
    #min_turns_needed=math.ceil(boss_hp/max_damage_per_turn)
    pla_arm=0
    allowed_spells=list()
    old_boss_hp=boss_hp
    pla_hp-=constant_damage
    if pla_hp<=0:
        return
    for spell in active_effects:
        #Verwerk de effecten van spells
        if active_effects[spell]>0:
            active_effects[spell]-=1
            pla_hp+=effects[spell][2]
            pla_arm+=effects[spell][4]
            pla_mana+=effects[spell][3]   
            boss_hp-=effects[spell][1]
    #Kijk wat er mogelijk is voor de nieuwe ronde
    for spell in active_effects:
        if active_effects[spell]<=0 and effects[spell][0]<=pla_mana:
            allowed_spells.append(spell)

    #Boss turn
    for cast_spell in allowed_spells:
        #print(hist)
        #print("player has",pla_hp,"hit points",pla_arm,"armor",pla_mana,"mana")
        #print("boss has",old_boss_hp)
        #print(mana_spent,cast_spell)
        new_pla_hp,new_pla_mana,new_pla_arm,new_mana_spent=pla_hp,pla_mana,0,mana_spent
        new_active_effects=dict(active_effects)
        new_active_effects[cast_spell]=effects[cast_spell][5]
        new_boss_hp=boss_hp
        
        #Cost of the spell cast
        new_pla_mana-=effects[cast_spell][0]       
        new_mana_spent+=effects[cast_spell][0]  
        #Status effects van spell op speler zelf. Drain en armor werken direct!
        new_pla_hp+=effects[cast_spell][2]
        
        #boss turn
        for spell in new_active_effects:
            #print(hist,cast_spell)
            #print(active_effects)
            if new_active_effects[spell]>0:
                #print(spell)
                
                new_active_effects[spell]-=1
                new_boss_hp-=effects[spell][1]
                new_pla_arm+=effects[spell][4]
                new_pla_mana+=effects[spell][3]
        if new_boss_hp<=0:
            #print(hist+cast_spell)
            #print(new_boss_hp)
            #print("boss died")
            #print(new_pla_hp,new_pla_arm,new_pla_mana)
            if new_mana_spent<min_mana:
                min_mana=new_mana_spent
            return    
        new_pla_hp-=max(1,(boss_dmg-new_pla_arm))
        #print("boss",new_boss_hp)
        #print("player",new_pla_hp)
        
        if new_pla_hp>0:
            min_boss=min(min_boss,new_boss_hp)
            resolve_game(new_pla_hp,new_pla_mana,new_boss_hp,boss_dmg,new_active_effects,new_mana_spent,hist+str(cast_spell)+',',constant_damage)
    return
min_boss=10**99
min_mana=10**99
active_effects={'missile':0,'drain': 0,'shield':0,'poison':0,'recharge':0}
#a=resolve_game(10,250,14,8,active_effects,0,'')
resolve_game(50,500,71,10,active_effects,0,'',0)
print("Part 1",min_mana)
min_mana=10**99
active_effects={'missile':0,'drain': 0,'shield':0,'poison':0,'recharge':0}
resolve_game(50,500,71,10,active_effects,0,'',1)
print("Part 2",min_mana)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))