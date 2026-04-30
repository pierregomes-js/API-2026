def main():

    opcao = int(input(menu()))
    preco = 0
    conta = 0

    while opcao != 3:
        if opcao == 1:
            preco = float(input('Insira o preço do produto: '))
            conta += preco
        if opcao == 2:
            print(f'Conta : {conta:.2f}')
        opcao = int(input(menu()))

    print(f'Total a pagar: {conta:.2f}')
    pagamento = float(input('Insira o pagamento: '))
    troco = pagamento - conta
    print(calcular_troco(troco))
        




    


    

def menu():
    return '''
    1 - Adicionar Preço do produto
    2 - Ver conta
    3 - Pagar
    : '''

def calcular_troco(troco):
    n100 = 0
    n50 = 0
    n20 = 0
    n10 = 0
    n5 = 0
    n2 = 0
    n1 = 0
    n05 = 0
    n025 = 0
    n010 = 0
    n005 = 0
    n001 = 0

    while troco > 0:
        if troco >= 100:
            troco -= 100
            n100 += 1

        elif troco >= 50:
            troco -= 50
            n50 += 1

        elif troco >= 20:
            troco -= 20
            n20 += 1

        elif troco >= 10:
            troco -= 10
            n10 += 1

        elif troco >= 5:
            troco -= 5
            n5 += 1

        elif troco >= 2:
            troco -= 2
            n2 += 1

        elif troco >= 1:
            troco -= 1
            n1 += 1

        elif troco >= 0.5:
            troco -= 0.5
            n05 += 1

        elif troco >= 0.25:
            troco -= 0.25
            n025 += 1

        elif troco >= 0.1:
            troco -= 0.1
            n010 += 1

        elif troco >= 0.05:
            troco -= 0.05
            n005 += 1

        else:
            troco -= 0.01
            n001 += 1

    return f'''
    Notas de troco: 
    notas de 100: {n100}
    notas de 50: {n50}
    notas de 20: {n20}
    notas de 10: {n10}
    notas de 5: {n5}
    notas de 2: {n2}
    notas de 1: {n1}
    notas de 0.50 : {n05}
    notas de 0.25: {n025}
    notas de 0.10: {n010}
    notas de 0.05: {n005}
    notas de 0.01: {n001}
    '''



main()