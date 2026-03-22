#calculo de rendimento de investimento


#Programa calcula rendimento do investimento

def calc_invest(valor,tipo):
    if(tipo == 1):
        print(f"O valor investido na poupança corrigido em 30 dias é R${(valor*1.03):.2f}")
    elif(tipo == 2):
        print(f"O valor investido na renda fixa corrigido em 30 dias é R${(valor*1.05):.2f}")
    else:
        print("Tipo de investimento inválido")
#Programa principal
def main():
    valor = float(input("Insira o valor investido:"))
    tipo = int(input("Insira 1 para poupança ou 2 para renda fixa:"))
    calc_invest(valor,tipo)
    
#Início 
if __name__=="__main__":
    main()
#Fim