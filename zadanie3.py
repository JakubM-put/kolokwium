suma = 0
ilosc = 0

n = int(input())

while n != -2:
    suma = suma + n
    ilosc = ilosc + 1        
    n = int(input())

print(f"Suma: {suma}")
print(f"Liczba wartości: {ilosc}")
