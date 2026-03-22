#Receba o preço atual e a média mensal de um produto. Calcule e mostre o novo preço

#Programa calcula novo preço

def calc_novo_preco(med_mensal,preco):
    if ((med_mensal < 500) and (preco < 30.00)):
        print(f"O novo preço é {(preco*1.1):.2f}")
    elif ((med_mensal >= 500 and med_mensal < 1000) and ( preco >= 30.00 and preco < 80.00)):
        print(f"O novo preço é {(preco*1.15):.2f}")
    elif((med_mensal >= 1000)and(preco >= 80.00)):
        print(f"O novo preço é  {(preco*0.95):.2f}")
    else:
        print(f"O preço se manterá {preco:.2f}")
    
#Programa Principal
def main():    
    preco = float(input("Insira o preço atual:"))
    med_mensal = float(input("Insira a média mensal:"))
    calc_novo_preco(med_mensal,preco)
    
#Início  
if __name__=="__main__":
    main()
    
#Fim