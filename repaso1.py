# Instrucciones de entrada y salida
# print() o print(f)
#print('Hola mundo')
#print(f'Hola mundo numeros {10}')
#Entrada de datos
#input('Escribe un numero') #se introducen solo letras
#casting para convertir a valores especificos
#f = 0.0
#f = float(input('Escribe un numero con decimales'))
#a = 0
#a = int(input('Escribe un numero'))
#c = 120
#print(str(c))
#v = ""
#v = str(c)
# Nota: solo las variables que no se introducen por teclado se obliga a inicializarlas.

# Hacer un programa que lea nombre y precio de un producto, el programa calculara el costo y el precio de venta
# costo involucra el 12% y iva 16%

for i in range(1,5): #rango valor  inicial hasta valor final sin incluirlo
#while(True): hasta que el usuario quiera
    precio = 12.55
    nombre = input('Escribe el nombre del producto\n')
    precio = float(input("Escribe el precio del producto\n"))
    costo = precio * 1.12
    precioventa = costo * 1.16
    print(f'el costo es {costo:.2f} y el precio de venta {precioventa:.2f}\n')#:.2f limita el numero de decimales a 2
    print(f'el costo es {costo} y el precio de venta {precioventa}\n')
   # res = input('Deseas otro numero (s/n) \n')
   #if res == 'n' or res == 'N':
         #break





