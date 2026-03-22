#Receba um valor inteiro. Verifique e mostre se é divisível por 2 e 3. 

#Declaração de variáveis

N:int = 0



#Programa verifica se é divisível por 2 e 3
def verif_divis():
    if ((N%6) == 0):
       print ("O número é divisível por 2 e 3")
    else:
       print ("O número não é divisível por 2 e 3")
    
def main():
    global N
    N = int(input("Insira um número:"))
    verif_divis()
#Início
if __name__=="__main__":
    main()
    
#Fim