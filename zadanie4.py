n = int(input())
liczby = []

for i in range(n):
    liczby.append(int(input()))

maks = liczby[0]
indeks_1 = 0

for indeks in range(1, len(liczby)):
    if liczby[indeks] >= maks:
        maks = liczby[indeks]
        indeks_1 = indeks

print(f"Największa: {maks}")
print(f"Indeks: {indeks_1}")  
    
