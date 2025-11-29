import copy
print("Hi, I'm a robot that has been assigned a number of steps."
"I have limited energy, so I don't have enough energy to perform all the steps in the entire sequence;\n this will be defined later in the text by variable b."
"My sensors aren't as reliable as I'd like, so I repeatedly make errors by swapping the south and west commands."
"Sometimes I move west and sometimes east; that depends on your decision."
"Your task is to define the movements the robot can perform, and then also specify\n how many steps the robot will take in a row.\n"
"Tell him also how many mistakes he can make.\n"
"       For example, your entrance can appear 7 5 2.\n"
"The first number is variable a, the second is variable b, and the third is variable c.\n"
"a is the number of steps entered, b is the number of consecutive steps performed, c is the error rate"
"a must be greater than b and c, and also b must be greater than c.\n"
"Now write your entrance in the format (a[space]b[space]c), that you will write once in code.\n"
"       example of entry 5 3 2\n")
input("Press enter to continue...  This is the first part of the code and also your first entrance")
print(
"Then you will write down which side the robot will move to and by how much.\n"
"The first thing you will write is the cardinal point. This mark Z is West, and V is East.\n"
      "after each step press Enter")
"""print("example of whole code is : \n"
      "5 4 3\n"
      "Z 44\n"
      "V 55\n"
      "V 99\n"
      "Z 99\n"
      "V 77\n")"""
bool = True
def ii():
    a = input()
    aa = a.split()
    return aa
def pocetcislic(pocet_cislic):
    tolikratsezdenachazi_pocet_p = 1
    while p != pocet_cislic:
        tolikratsezdenachazi_pocet_p += 1
        pocet_cislic = pocet_cislic - 1
    return tolikratsezdenachazi_pocet_p

while bool:
    aa = ii()
    o = 200000
    for i in aa:
        i = int(i)
        if o >= i and i >= 0:
            bool = False
        else:
            del(aa)
            bool = True
            break
        o = i

n = int(aa[0])
p = int(aa[1])
k = aa[2]

cisloplus,seznam_od_kud = 0,0
seznam,seznam_cisel = [],[]
for iii in range(n):
    seznam.append(input())
pocet_seznam = len(seznam)
for iiii in range(pocet_seznam):
        radek = seznam[0+cisloplus]
        oddeleno = radek.split()
        if oddeleno[0] == "V":
            seznam_se_slovy = int(oddeleno[1]) * -1
        elif oddeleno[0] == "Z":
            seznam_se_slovy = int(oddeleno[1])
        seznam_cisel.append(seznam_se_slovy)
        cisloplus += 1
        radek = None
if int(k) > 0:
    pozice = 0
    pocatecni_pozice = 0
    nejvyssi_hodnota = 0
    seznamek02 = []
    seznamek = []
    seznam_na_scitani = []
    cisla = seznam_cisel
    seznam_s_cisly_na_secteni = []
    for i in range(pocetcislic(n)):
        for ii in range(p):
            pozice = ii + pozice + pocatecni_pozice
            seznamek.append(cisla[pozice])
            pozice = 0
        kladna_cisla = []
        xx = int(0)
        seznam_scitaci = []
        posunuti_0 = 0
        nn = 0
        kopie_seznamek = seznamek
        while nn != len(seznamek):
            seznamek = list(kopie_seznamek)
            zacatek = seznamek[nn]
            seznam_scitaci.append(zacatek)
            del seznamek[nn]
            xx += 1
            while not xx == int(k) * p: # xx == int(k)
                xx += 1
                try:
                    seznam_scitaci.append(seznamek[posunuti_0])
                    posunuti_0 += 1
                except:
                    pass
                if len(seznam_scitaci) == p:
                    pocet = 0
                    secteno = sum(seznam_scitaci)
                    if nejvyssi_hodnota < abs(secteno):
                        nejvyssi_hodnota = abs(secteno)
                        stala = nejvyssi_hodnota
                    for index1,prvek_scitaci in enumerate(seznam_scitaci):
                        kopie_seznam_scitaci = copy.deepcopy(seznam_scitaci)
                        del kopie_seznam_scitaci[index1]
                        prvek_scitaci *= -1
                        for index2,men_kazdy_prvek in enumerate(kopie_seznam_scitaci):
                            kopie_seznam_scitaci[index2] = men_kazdy_prvek * -1
                            secteno = sum(kopie_seznam_scitaci)+prvek_scitaci
                            if nejvyssi_hodnota < abs(secteno):
                                nejvyssi_hodnota = abs(secteno)
                                stala = nejvyssi_hodnota
                            kopie_seznam_scitaci[index2] = men_kazdy_prvek * -1
                    pocet = 0
                else:
                    pass
                if len(seznam_scitaci) == p:
                    posunuti_0 = 0
                    seznam_scitaci = []
            xx = 0
            nn += 1
            seznam_scitaci = []
            posunuti_0 = 0
        nn = 0
        seznamek = []
        pocatecni_pozice += 1
if int(k) == 0:
    seznam_secti_cisla = []
    absolutni_nula = 0
    maxx = 0
    stala = 0
    maximum_porovnani = 0
    cisloplus1 = 0
    for pocet_cisel1 in range(pocetcislic(pocet_seznam)):
        cisloplus2 = 0
        for _i in range(p):
            maxx = seznam_cisel[cisloplus2 + cisloplus1] + maxx
            cisloplus2 += 1
        if abs(stala) < abs(maxx):
            stala = maxx
        maxx = 0
        cisloplus1 += 1
print(abs(stala))
