#Hacer un programa que lea 10 datos, si el dato es un numero se almacenara en un arreglo, si es un caracter o
#caracteres
#se metera a una lista, cuando finalice el programa nos mostrara cuantos elementos numericos y cuantos
#caracteres hay en cada estructura.

arr = [-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
car = []
c = 0 #contador
c2 = 0
while(True):
    a = input('Escribe un dato o valor\n')
    if a.isdigit():
        arr[c] = int(a)
    elif a.isalpha():
        car.append(a)
    c += 1
    if c >10:
        break
print(f'la lista tiene {len(car)}')
for i in arr:
    if i != -1:
        c2 += 1
print(f'el arreglo tiene {c2}')
print(car)
print(arr)

