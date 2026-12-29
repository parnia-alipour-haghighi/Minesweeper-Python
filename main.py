import random
import time
from imports import NB  # tedad bomb haye dor har cell
from imports import GR  # sakht avalie zamin ha
from imports import PG  # namayesh safhe bazi
from imports import ZERO  # baz kardan cell haye '0'

'''aval zamin ro be soorat 10x10 sefr mizarim'''
ground = []
l = 10
GR(ground, l, 0)

'''bomb ha ra be soorat random vali ba tedad moshakhas jagozari mikonim'''
BOMB = 15
for bomb in range(BOMB):
    while True:

        i_bomb = random.randint(0, l - 1)
        j_bomb = random.randint(0, l - 1)
        if ground[i_bomb][j_bomb] != "B":
            ground[i_bomb][j_bomb] = "B"

            '''baraye moshakhas kardan tedad bomb dor har cell
            har jaee ke be 'B' berese be cell haye atrafesh 1
            vahed ezafe mikone'''
            NB(i_bomb, j_bomb, ground)

            break

'''10 ta bomb darim pas 10 ta ham flag niaz darim'''
flag = BOMB

'''sakht zamini ke carbar tei bazi mibine'''
ground_base = []
GR(ground_base, l, "-")

round = 0
'''baraye tavali bazi be 'while True:' niaz darim'''
while True:

    '''print safhe zamini ke carbar tei bazi mibine'''
    PG(flag, l, ground_base)
    # PG(flag, l, ground)  # taghalob

    '''entekhab cell & blow or flag'''
    i_cell = int(input("enter the amount of 'i' : "))
    j_cell = int(input("enter the amount of 'j' : "))
    BorF = input("enter 'B' to blow and 'F' to flag: ")

    '''start time after blowing the first cell'''
    round += 1
    if round == 1:
        S_time = time.time()

    '''agar flag:'''
    try:
        if BorF == "F" and ground_base[i_cell][j_cell] == "-":
            if flag != 0:
                ground_base[i_cell][j_cell] = "F"
                flag -= 1

            else:
                print("youre out of flags :(")
        else:
            if BorF == "F" and ground_base[i_cell][j_cell] == "F":
                ground_base[i_cell][j_cell] = "-"
                flag += 1
    except:
        continue

    '''agar bomb:'''
    if BorF == "B":
        try:
            if ground_base[i_cell][j_cell] == "-":
                # agar bomb bood:
                if ground[i_cell][j_cell] == "B":
                    print("( YOU LOST )".center(32, "-"))

                    '''zamani ke karbar sarf kard va bakht'''
                    E_time = time.time()
                    rec = E_time - S_time
                    print(f"( TIME: {rec:.3f} secondes == {(rec / 60):.3f} minutes )".center(32, "-"))

                    file = open("result.txt", "r")
                    try:
                        rec_f = float(file.read())
                        print(f"( BEST TIME : {rec_f:.3f} seconds == {(rec_f / 60):.3f} minutes )")
                    except:
                        break
                    file.close()
                    break

                # agar adad bozorg tar az 0 bood:
                elif ground[i_cell][j_cell] > 0:
                    ground_base[i_cell][j_cell] = ground[i_cell][j_cell]

                # agar 0 bood:
                else:
                    ZERO(ground_base, i_cell, j_cell, ground)

            else:
                print("can't blow that...")
        except:
            continue

    # win
    f = 0
    _ = 0
    for i in ground_base:
        f += i.count("F")
        _ += i.count("-")
    if f + _ == BOMB:
        E_time = time.time()
        print("( YOU WON )".center(32, "-"))

        '''zamani ke karbar sarf karde ta bebare'''
        rec = E_time - S_time
        print(f"( TIME: {rec:.3f} secondes == {(rec / 60):.3f} minutes )".center(32, "-"))

        '''sabt record dar file'''
        file = open("result.txt", "r")
        r_f = file.read()
        if len(r_f) != 0:
            record = float(r_f)
            file.close()
            if rec > record:
                print("( NEW RECORD )".center(32, "-"))
                file = open("result.txt", "w")
                file.write(str(int(rec * 1000) / 1000))
                file.close()
            else:
                file = open("result.txt", "r")
                rec_f = float(file.read())
                print(f"( BEST TIME : {rec_f:.3f} seconds == {(rec_f) / 60:.3f} minutes )")
                file.close()
        else:
            print("( NEW RECORD )".center(32, "-"))
            file = open("result.txt", "w")
            file.write(str(int(rec * 1000) / 1000))
            file.close()

        break
