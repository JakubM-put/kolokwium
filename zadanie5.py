n = int(input())
wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik > 100 or wynik < 0:
        print("Niepoprawny wynik")
        wynik = int(input())

    wyniki.append(wynik)

p = int(input())
prog = 0
suma = 0

for wynik in wyniki:
    if wynik >= p:
        suma = suma + wynik
        prog = prog + 1


print(f"Wyniki: {wyniki}")
print(f"Co najmniej próg: {prog}")
print(f"Suma wyników: {suma}")
