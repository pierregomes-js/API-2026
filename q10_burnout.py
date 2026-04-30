def main():
    n = int(input('N de respondentes: '))
    maior_exaustao = 0
    nome_exaustao = ''
    maior_realizacao = 0
    nome_realz = ''
    somatorio = 0


    for i in range(n):
        nome = input('Nome: ')
        p1 = obter_respostas('1. Sinto-me emocionalmente esgotado (a) pelos meus estudos/trabalho: ')
        p2 = obter_respostas('2. Sinto-me esgotado(a) ao final de um dia de estudos/trabalho: ')
        p3 = obter_respostas('3. Acordar de manhã e ter que enfrentar mais um dia me causa cansaço: ')

        score_1 = calcular_escores(p1, p2, p3)
        dim_1 = classificar_dimensao(score_1)

        if score_1 > maior_exaustao:
            maior_exaustao = score_1
            nome_exaustao = nome

        p4 = obter_respostas('4. Sinto que me tornei mais indiferente com as pessoas ao meu redor: ')
        p5 = obter_respostas('5. Tenho me preocupado menos com o impacto do meu trabalho/estudo nas pessoas: ')
        p6 = obter_respostas('6. Sinto que as pessoas ao meu redor me culpam por alguns dos seus problemas: ')

        score_2 = calcular_escores(p4, p5, p6)
        dim_2 = classificar_dimensao(score_2)

        p7 = obter_respostas('7. Consigo lidar eficazmente com os problemas que surgem no meu dia a dia.')
        p8 = obter_respostas('8. Sinto que estou tendo uma influência positiva na vida das pessoas.')
        p9 = obter_respostas('9. Sinto-me estimulado(a) após trabalhar ou estudar com outras pessoas.')

        score_3 = calcular_escores(p7, p8, p9)
        dim_3 = classificar_dimensao(score_3)

        if score_3 > maior_realizacao:
            maior_realizacao = score_3
            nome_realz = nome

        somatorio = p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8 + p9

        laudo = exibit_laudo(nome, dim_1, dim_2, dim_3, score_1, score_2, score_3)
        print(laudo)

    resumo = f'''
    ======= RESUMO DO ESTUDO ========
    Respondentes       : {n}
    Maior Exaustão     : {nome_exaustao} ({maior_exaustao:.2f})
    Maior Realização   : {nome_realz}    ({maior_realizacao:.2f})
    Média Geral Burnout: {(somatorio / n):.2f}
    '''
    print(resumo)

def obter_respostas(texto):
    while True: 
        try:
            resposta = int(input(texto))
            if resposta < 7:
                return resposta
            else:
                erro = 1 / 0
        except:
            while resposta >= 7:
                print('Resposta inválida, digite novamente.')
                resposta = int(input(texto))
            return resposta


def calcular_escores(p1, p2, p3):
    return (p1 + p2 + p3) / 3


def classificar_dimensao(score):
    if score >= 4:
        return 'Alto'
    elif score >= 2.1:
        return 'Moderado'
    else:
        return 'Baixo'



def exibit_laudo(nome, dim1, dim2, dim3, sc1, sc2, sc3):
    return f'''
=======LAUDO: {nome}===========
Exaustão Emocional: {sc1:.2f} - {dim1}
Despersonalização : {sc2:.2f} - {dim2}
Realização        : {sc3:.2f} - {dim3}

    Atenção: 2 dimensão(ões) em nível crítico.
    Recomenda-se acompanhamento profissional.
'''


main()