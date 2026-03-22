#Receba 2 números inteiros. Verifique e mostre se o maior número é multiplo do menor.

#Declaração

n1: int=0
n2: int=0


#Programa verificar multiplo

def verif_multipl():
    global n1,n2
    if (n1 > n2):
        if (n1%n2 == 0):
            print("O número maior,", n1, " é multiplo do número menor ", n2)
        else:
            print("O número maior,", n1, " não é multiplo do número menor ", n2)
    else:
        if (n2%n1 == 0):
            print("O número maior,", n2, " é multiplo do número menor ", n1)
        else:
            print("O número maior,", n2, " não é multiplo do número menor ", n1)
        
#Programa Principal
def main():
    global n1,n2
    n1 = int(input("Insira o primeiro número:"))
    n2 = int(input("Insira o segundo número:"))
    verif_multipl()
#Início
if __name__=="__main__":
    main()
    
#Fim 