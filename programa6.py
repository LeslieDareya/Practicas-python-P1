def resultados():
   c2 = 0
   print(f'la lista tiene {len(carc)}')
   for i in arr:
    if i != -1:
        c2 += 1
   print(f'el arreglo tiene {c2}')
   print(carc)
   print(arr)


def hola(): #DEFINICION DE METODO O FUNCION
   c = 0
   while(True): #CICLO INFINITO
    a = input('Escribe un dato: ')
    if a.isdigit(): #VALIDAR DIGITOS
        arr[c] = int(a)
    elif a.isalpha(): #VALIDAR LETRAS
        carc.append(a) #Agrega elemento al final de la lista
    c += 1

    if c >=10:
        break
    resultados()
    
carc= []
arr =[-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]

if __name__ == '_main_': #METODO PRINCIPAL
    hola()