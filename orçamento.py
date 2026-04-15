import math


def validar_nome():
    while True:
        nome = input('Qual o seu nome? : ')
        nome = ' '.join(nome.split())

        if nome.replace(' ', '').isalpha():
            return nome
        else:
            print('Digite apenas letras!')


def validar_cpf():
    while True:
        cpf = input('Digite seu CPF? : ')
        cpf = cpf.replace('.', '').replace('-', '')

        if len(cpf) == 11 and cpf.isdigit():
            return cpf
        else:
            print('CPF inválido! Digite 11 números.')


def validar_email():
    while True:
        email = input('Digite o seu email? : ').strip()

        if ' ' in email:
            print('EMAIL INVÁLIDO! CUIDADO COM OS ESPAÇOS!')
        elif '@' in email and '.' in email:
            return email
        else:
            print('EMAIL INVÁLIDO')


def ler_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print('Digite um valor correto!')


def ler_int(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print('Digite um número válido!')

def gerar_relatorio(nome, cpf, email, endereco, valor_material, mao, forma_pagamento, quantidades):
    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:

        # TÍTULO
        arquivo.write("RELATÓRIO DE ORÇAMENTO\n\n")

        # DADOS DO CLIENTE
        arquivo.write(f"Nome: {nome}\n")
        arquivo.write(f"CPF: {cpf}\n")
        arquivo.write(f"Email: {email}\n")
        arquivo.write(f"Endereço: {endereco}\n\n")

        # PRODUTOS 👇
        arquivo.write("PRODUTOS:\n")
        for item, quantidade in quantidades.items():
            arquivo.write(f"{item}: {quantidade}\n")

        arquivo.write("\n")

        # VALORES
        arquivo.write(f"Valor material: R$ {valor_material:.2f}\n")
        arquivo.write(f"Mão de obra: R$ {mao:.2f}\n")
        arquivo.write(f"Total: R$ {valor_material + mao:.2f}\n")

        # PAGAMENTO
        arquivo.write(f"Pagamento: {forma_pagamento}\n")



def calcular_quantidades_piso(medida1, medida2):
    medida1_com_acrescimo = medida1 * 1.10
    medida2_com_acrescimo = medida2 * 1.10

    quantidades = {
        'piso': math.ceil(medida1_com_acrescimo / 5.24),
        'rodape': math.ceil(medida2_com_acrescimo / 2.4),
        'cola_piso': math.ceil(medida1_com_acrescimo / 13),
        'cola_rodape': math.ceil(medida2_com_acrescimo / 15),
        'nivela': math.ceil(medida1_com_acrescimo / 3),
        'prime': math.ceil(medida1_com_acrescimo / 40),
        'selante': math.ceil(medida2_com_acrescimo / 10)
    }

    return quantidades


def calcular_valores_piso(quantidades):
    valores = {
        'piso_v': 262 * quantidades['piso'],
        'rodape_v': 35 * quantidades['rodape'],
        'cola_piso_v': 130 * quantidades['cola_piso'],
        'cola_rodape_v': 45 * quantidades['cola_rodape'],
        'nivela_v': 90 * quantidades['nivela'],
        'prime_v': 120 * quantidades['prime'],
        'selante_v': 15 * quantidades['selante']
    }

    return valores


def calcular_mao_de_obra(medida1, medida2):
    mao_de_obra_fixa = 500 + (15 * medida2)
    mao_de_obra_por_m2 = (22 * medida1) + (15 * medida2)

    if medida1 <= 10:
        return mao_de_obra_fixa
    else:
        return mao_de_obra_por_m2


def exibir_quantidades(quantidades):
    print('QUANTIDADES DE INSUMOS\n')
    print(f'Quantidade de piso = {quantidades["piso"]} cx')
    print(f'Quantidade de rodapé = {quantidades["rodape"]} uni')
    print(f'Quantidade de adesivo acrílico = {quantidades["cola_piso"]} uni')
    print(f'Quantidade de cola para rodapé = {quantidades["cola_rodape"]} uni')
    print(f'Quantidade de nivela = {quantidades["nivela"]} uni')
    print(f'Quantidade de prime = {quantidades["prime"]} uni')
    print(f'Quantidade de selante = {quantidades["selante"]} uni')


def exibir_valores(valores, valor_total_material, mao):
    print('\nValores unitários e preço final incluindo mão de obra:\n')
    print(f'Piso = R$ {valores["piso_v"]:.2f}')
    print(f'Rodapé = R$ {valores["rodape_v"]:.2f}')
    print(f'Adesivo acrílico = R$ {valores["cola_piso_v"]:.2f}')
    print(f'Cola para rodapé = R$ {valores["cola_rodape_v"]:.2f}')
    print(f'Nivela = R$ {valores["nivela_v"]:.2f}')
    print(f'Prime = R$ {valores["prime_v"]:.2f}')
    print(f'Selante = R$ {valores["selante_v"]:.2f}')

    print(f'\nValor total Material = R$ {valor_total_material:.2f}')
    print(f'Valor total Mão de obra = R$ {mao:.2f}')
    print(f'Valor total Mão de obra + Material = R$ {mao + valor_total_material:.2f}')

    print('\nOBS: MATERIAL E MÃO DE OBRA DEVEM SER PAGOS A PARTE.')
    print('MÉTODO DE PAGAMENTO DE MÃO DE OBRA DEVE SER FEITO DIRETAMENTE COM O TÉCNICO!')


def escolher_pagamento(valor_total_material):
    print('\nQual a forma de pagamento? - OBS: SOMENTE MATERIAL!!\n')

    while True:
        pagamento = ler_int('1: À vista 10% de desconto\n2: Crédito em até 5x sem juros\n\nQual seria? : ')
        print('')

        if pagamento == 1:
            valor_com_desconto = valor_total_material * 0.90
            print('Você selecionou * À VISTA * o valor do pagamento com desconto é:')
            print('R$ {:,.2f}'.format(valor_com_desconto))
            return 'À vista'
        elif pagamento == 2:
            print('Você selecionou * CRÉDITO * o valor do pagamento é:')
            print('R$ {:,.2f} em até 5x sem juros'.format(valor_total_material))
            return 'Crédito'
        else:
            print('Escolha uma opção correta!')


def confirmar_informacoes(nome, cpf, email, endereco_entrega, valor_total_material, mao):
    print('')
    print('CONFIRMANDO INFORMAÇÕES:')
    print('')
    print(nome)
    print(cpf)
    print(email)
    print(endereco_entrega)
    print('')
    print('Valor Total de material = R$ {:.2f}'.format(valor_total_material))
    print('Valor Total de mão de obra = R$ {:.2f}'.format(mao))
    print('Valor Frete = * A COMBINAR *')
    print('')
    print('1 - PAGAMENTOS DE MATERIAIS NO CRÉDITO DEVEM SER FEITOS EM LOJA, NÃO FAZEMOS LINK DE PAGAMENTO.')
    print('2 - NOSSAS ENTREGAS SÃO TERCEIRIZADAS, COMBINAR A ENTREGA SOMENTE COM A AGENDA DO TÉCNICO.')
    print('3 - NOSSOS INSTALADORES SÃO TERCEIRIZADOS, PAGAMENTO DE MÃO DE OBRA DEVE SER DIRETAMENTE COM O TÉCNICO.')
    print('4 - VISITA TÉCNICA SOMENTE EM UM RAIO DE 30KM, PASSANDO DISSO TERÁ UMA TAXA DE R$50,00.')
    print('5 - NÃO REALIZAMOS OBRAS SEM ANTES UMA VISITA TÉCNICA, APENAS VENDA DE MATERIAL AVULSO.')
    print('6 - LIMITE DE TEMPO COM MATERIAL NO ESTOQUE APÓS A COMPRA É DE 14 DIAS.')
    print('7 - GARANTIA DE 1 ANO DE MÃO DE OBRA E 10 ANOS DO MATERIAL.')


def orçamento_piso(nome, cpf, email, endereco_entrega):
    print('')
    print('INFORME A MEDIDA CHEIA DO AMBIENTE')
    print('')

    medida1 = ler_float('Qual é o m² do ambiente? : ')
    medida2 = ler_float('Quantos metros lineares para cálculo do rodapé? : ')

    quantidades = calcular_quantidades_piso(medida1, medida2)
    exibir_quantidades(quantidades)

    valores = calcular_valores_piso(quantidades)
    valor_total_material = sum(valores.values())
    mao = calcular_mao_de_obra(medida1, medida2)

    exibir_valores(valores, valor_total_material, mao)
    forma_pagamento = escolher_pagamento(valor_total_material)
    confirmar_informacoes(nome, cpf, email, endereco_entrega, valor_total_material, mao)

    gerar_relatorio(
        nome,
        cpf,
        email,
        endereco_entrega,
        valor_total_material,
        mao,
        forma_pagamento,
        quantidades
    )


def main():
    print('##### CADASTRO #####\n')

    nome = validar_nome()
    cpf = validar_cpf()
    email = validar_email()
    endereco_entrega = input('Digite o endereço completo: ')

    while True:
        orcamento = ler_int(
            '\nEscolha a opção abaixo para orçamento:\n'
            '1 = PISO\n'
        )

        if orcamento == 1:
            orçamento_piso(nome, cpf, email, endereco_entrega)
            break
        elif orcamento >=2:
            print('\nEscolha o numero valido !.')
            break
        else:
            print('Escolha uma opção válida!')

main()