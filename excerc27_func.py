# Calculo de velocidade média de um circuito

# Programa verifica negativo
def verif_negat(n):
    while n <= 0:
        print("Insira apenas valores positivos!")
        n = float(input("Digite novamente: "))
    return n


# Programa calcular velocidade média       
def calc_vel_med(voltas, extenc, durac_minutos):
    distancia_km = (voltas * extenc) / 1000
    durac_horas = durac_minutos / 60
    vel_media = distancia_km / durac_horas
    print(f"Velocidade média: {vel_media:.2f} km/h")


# Programa principal
def main():
    extenc = float(input("Insira a extensão do circuito em metros: "))
    extenc = verif_negat(extenc)

    voltas = float(input("Insira o número de voltas: ")) 
    voltas = verif_negat(voltas)

    durac_minutos = float(input("Insira a duração em minutos: "))
    durac_minutos = verif_negat(durac_minutos)

    calc_vel_med(voltas, extenc, durac_minutos)


# Início
if __name__ == "__main__":
    main()
# Fim