# 1
def Behruz():
    def Behruz1(name):
        print(f"Anvar lasha {name} Aziz Alyosha!")
    Behruz1('lasha')

Behruz()


# 2
yuzasi = lambda a, h: 0.5 * a * h
print("Uchburchak yuzasi:", yuzasi(10, 5))


# 3
sonlar = [-3, 5, -7, 9, 0, -1, 4]
musbatlar = list(filter(lambda x: x >= 0, sonlar))
print("Musbat sonlar:", musbatlar)


# 4
sozlar = ['Anvar', 'Aziz', 'Behruz']
katta = list(map(lambda x: x.upper(), sozlar))
print("Katta harflar:", katta)


# 5
ismlar = ['Begi', 'Behruz', 'Aziz', 'Anvar']
tartiblangan = sorted(ismlar, key=lambda x: len(x))
print("Ismlar uzunligi boyicha tartiblangan:", tartiblangan)