import random


def NB(i_bomb, j_bomb, ground):
    '''
    baraye moshakhas kardan tedad bomb dor har cell
    har jaee ke be 'B' berese be cell haye atrafesh 1
    vahed ezafe mikone
    '''
    for i in range(i_bomb - 1, i_bomb + 2):
        for j in range(j_bomb - 1, j_bomb + 2):
            if i != -1 and j != -1:
                try:
                    ground[i][j] += 1
                except:
                    continue


def GR(ground, l, char):
    '''
    sakht avalie zamin ha
    '''
    for i in range(l):
        ground.append([])
        for j in range(l):
            ground[-1].append(char)


def PG(flag, l, ground_base):
    '''
    namayesh safhe bazi
    '''
    print(f"( FLAGS:{flag} )".center(32, "-"))
    print("   ", end='')
    for i in range(l):
        print(f"\033[0m {i} ", end='')
    print("\n  ", "___" * l)
    for i in range(l):
        print(f"\033[0m{i}", end="|")
        for j in range(l):
            try:
                if ground_base[i][j] == "-":
                    print(f"\033[0m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == "F":
                    print(f"\033[0m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == "B":
                    print(f"\033[0m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 0:
                    print(f"\033[90m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 1:
                    print(f"\033[96m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 2:
                    print(f"\033[94m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 3:
                    print(f"\033[92m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 4:
                    print(f"\033[93m  {ground_base[i][j]}", end="")
                if ground_base[i][j] == 5:
                    print(f"\033[91m  {ground_base[i][j]}", end="")
                if ground_base[i][j] >= 6:
                    print(f"\033[95m  {ground_base[i][j]}", end="")
            except:
                continue
        print()
    print("\033[0m ")


def ZERO(ground_base, i_cell, j_cell, ground):
    '''bas kardan motevali cell haye ='0' '''
    ground_base[i_cell][j_cell] = ground[i_cell][j_cell]
    for x in range(3404):
        for i in range(len(ground_base)):
            for j in range(len(ground_base)):
                if ground_base[i][j] == 0:
                    for a in range(i - 1, i + 2):
                        for b in range(j - 1, j + 2):
                            if a != -1 and b != -1:
                                try:
                                    ground_base[a][b] = ground[a][b]
                                except:
                                    continue
