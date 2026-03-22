#Receba 2 valores inteiros. Calcule e mostre o resultado da diferença do maior pelo menos valor.

#Declarar
N1: int = 0
N2: int = 0

#Programa diferença maior menor
def difer():
    global N1,N2
    if (N1 > N2):
        print ("A diferença do maior pelo menor é", N1 - N2) 
    elif (N1 < N2):
        print ("A diferença do maior pelo menor é", N2 - N1) 
    else: 
        print ("A diferença do maior pelo menor é", N2 - N1)
    
#Procedimento principal    
def main():    
    global N1,N2
    N1 = int (input("Insira o primeiro número:"))
    N2 = int(input("Insira o segundo número:"))
    difer()


#Início
if __name__ == "__main__":
    main()
   
#Fim
    