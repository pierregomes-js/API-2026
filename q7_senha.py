def main():
    senha = ''
    digito_anterior = None
    valida = True
    erro = ''
    somatorio = 0

    for i in range(6):
        digito_atual = obter_digito(f'Dígito {i+1}: ')
        somatorio += digito_atual

        if i == 0 and digito_atual == 0:
            erro = 'Início não pode começar com 0. \n'
            valida = False

        if i >= 1:
            if digito_atual == digito_anterior:
                erro = 'Dígitos repetidos. \n'
                valida = False

        senha += str(digito_atual)
        digito_anterior = digito_atual

    if somatorio <= 20:
        erro = 'O somatório dos dígitos deve ser superior a 20.'
        valida = False

    print(f'Senha: {senha}')
    if valida:
        print('A senha é válida.')
    else:
        print(f'Senha inválida. {erro}')







def obter_digito(texto):
    try:
        digito = int(input(texto))
        if 0 <= digito <= 9:
            return digito
        else:
            error = 1 / 0
    except:
        while digito < 0 or digito > 9:
            print('Dígito errado.')
            digito = int(input(texto))

main()