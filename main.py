# Incluir o ARGEPARSE no projeto

def choose_mode(number_option):
    while True:
        option = int(input("NUMERO: "))

        if option not in number_option:
            print('\nESCOLHA UMA OPÇÃO VALIDA!\n')
        
        else:
            return option

def custom_mode():
    while True: 
        number_one = int(input("1º NUMERO: "))

        number_two = int(input("2º NUMERO: "))

        if number_one not in list(range(1, 21)) or number_two not in list(range(1, 21)):
            print("\nNÚMERO DIGITADO NÃO ESTÁ NAS OPÇÕES!\n")

        elif number_one == number_two:
            print("\nVOCÊ DIGITOU DOIS NUMEROS IGUAIS!\n")

        else:
            if number_one < number_two:
                return [number_one, number_two]
            else:
                return [number_two, number_one]

def calculater_questions(list_number):
    return (min(list_number) - max(list_number))**2


if __name__ == "__main__":
    print("""JOGO DE TABUADA CLI
    Um jogo de tabuada feito em Python para praticar multiplicação diretamente pelo terminal.""".center(20, " "))

    print("-"*20)

    print("""ESCOLHA UM MODO:
1) 1 AO 10
2) 1 AO 20
3) 10 AO 20
4) PERSONALIZADO
5) SAIR""")
    
    print("-"*20)
    
    # Escolhe uma das opções
    index = choose_mode(list(range(1, 6)))

    if index == 1: list_number = [1, 10]

    elif index == 2: list_number = [1, 20]

    elif index == 3: list_number = [10, 20]

    elif index == 4: list_number = custom_mode()

    elif index == 5: exit()







