n = int(input())
suma = 0

for liczba in range(1, n+1):
    if liczba % 4 == 0:
        suma = suma + liczba

print(suma)