#hacer un programa que lea nombre, edad y sexo de 5 personas, estos elementos tienen que estar dentro de una lista.

def inicio():
    c = 0
    while True:
        n=input('Escribe el nombre')
        e=input('Escribe la edad')
        s=input('Escribe el sexo')
        lis.append([n, e, s])
        c+=1
        if c >=5:
            break
    print(lis)

lis = []

if __name__ == "__main__": #metodo principal
    inicio()

    
