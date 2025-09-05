import time
import random
dragon = {
"name" : "naga",
"defense" : 500,
"attack" : 500,
"health" : 1000
}
god = {
    'force' : float('inf')
}
knight = {
"name" : "kesatria",
"defense" : 250,
"attack" : 250,
"health" : 500
}

while True:
    user_input = input("start the game 1/0?")
    if user_input == "1":
     print("game started")
     time.sleep(2)
     print(f"seorang kesatria")
     time.sleep(2)
     print(f"sedang bersantai menikmati hari libur di pegunungan")
     time.sleep(2)
     print(f"dari perut awan yang bergelora,keluar lah naga menerobos keatas langit, tubuh nya menutup cahaya dengan tatapan seperti akan menyerang")
     time.sleep(2)
     print(f"namun kesatria itu tidak ketakutan, ia pun bersiap dengan pedang bersamanya,dan memulai pertarungan antara hidup atau mati")
     while dragon['health'] > 0 and knight ['health'] > 0:
         battle_input = input("NARATOR: astaga naga! dia sangat besar!, hey kau bisa menyerang(3) dan bertahan(4)! bijaklah!")
         if battle_input == "H":
             print("kamu mengandalkan kekuatan tuhan")
             dragonSOUL = (dragon['health'] + dragon['defense'])
             infdmg = dragonSOUL + god['force']
             dragon['health'] -= infdmg
             print("telapak kananmu membuka.. dihadpan naga")
             time.sleep(2)
             print("tatapan naga bengong")
             time.sleep(2)
             print("sebuah cahaya ilahi menyinari semuanya..")
             time.sleep(2)
             print("naga: BRA-(APA APAAN INI ANJ-)")
             time.sleep(2)
             if dragon['health'] <= 0:
                 print("sang naga menjadi debu, kamu menang karena izin tuhan.")
                 break
         if battle_input == "0":
             print("kamu berdoa pada tuhan dan meminta berkat nya...")
             time.sleep(6)
             print("Sepertinya tuhan menjawab doa mu!")
             time.sleep(1)
             print("dada mu mulai tegak, tatapan naga mulai heran padamu.")
             knight['health'] += 50
             knight['attack'] += 50
             knight['defense'] += 50
             dragon['attack'] = max(0, dragon['attack'] - 50)
             dragon['defense'] = max(0, dragon['defense'] - 50)
         if battle_input == "4":
             print("kamu memilih bertahan, naga siap menyerang!")
             time.sleep(2)
             defense_rose = knight['defense']*2
             block_percent = random.choice([0.25,0.7,0.5,0.8])
             damage_taken = int(defense_rose - dragon['attack']) * (1 - block_percent)
             damage_taken = (0, damage_taken)
             print(f"si naga menyerang! dengan serangan {dragon['attack']},kerusakan diterima{damage_taken} hp kesatria {knight['health']}")
         if battle_input == "3":
             print("kamu memilih menyerang!")
             time.sleep(2)
             battle_input2 = input("(2)serang dengan pedang,(5)serang dengan kuat")
             if battle_input2 == "5":
                 print("kamu menegakan kuda kuda, memfokus tenaga mu pada sendimu!")
                 time.sleep(2)
                 damagec = dragon['defense'] - knight['attack'] * 1.5
                 damagec = max(0, damagec)
                 dragon['health'] -= damagec
                 print(f"{damagec}")
                 time.sleep(3)
                 print("serangan mu mutlak melukai sang naga!")
                 time.sleep(2)
                 print(f"hp naga menurun{dragon['health']}")
                 time.sleep(2)
                 print("sepertinya dia sangat murka..")
                 time.sleep(2)
                 damagec2 =  dragon['attack'] * 1.5 - knight['defense']
                 damagec2 = max(0, damagec2)
                 knight['health'] -= damagec2
                 print(f"naga meluncur ke langit!. ia pun menerkam kesatria dengan benturan keras!{damagec2},hp kamu {knight['health']}")
                 if dragon['health'] <= 0:
                     print("kesatria menang dengan jaya!")
                     break
                 if knight['health'] <= 0:
                     print("game over, naga telah berhasil menjaga wilayah")
                     print("kamu hancur menjadi daging cincang pasca tabrakan itu...")
                     break
             if battle_input2 == "2":
                 damage = dragon['defense'] - knight['attack']
                 damage = max(0, damage)
                 dragon['health'] -= damage
                 print(f"kamu menyerang sang naga dengan pedang!, kamu memberikan {damage}!,darah naga{dragon['health']}")
                 time.sleep(4)
                 print(f"NARATOR: sepertinya ia gak menyukai itu...")
                 time.sleep(2)
                 damage2 = dragon['attack'] - knight['defense']
                 damage2 = (0, damage2)
                 knight['health'] -= damage2
                 print(f"naga memberikan serangan{damage2}!, hp kesatria {knight['health']}")
                 if knight['health'] <= 250 and knight['health'] > 0:
                     print("NARATOR:peringatan Hp mu kritis!, satu tamparan lagi anda lenyap!")
                     if dragon['health'] < 0:
                         print("kamu menang meski dengan luka")
                     if knight['health'] < 0:
                         print("knight tewas mengenaskan. lalu jadi debu.")
                         break
    elif user_input == "0":
       print("game closed")
       break
    