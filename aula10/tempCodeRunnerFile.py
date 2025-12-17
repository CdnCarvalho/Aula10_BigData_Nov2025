for num in range(1, 4):
    try:
        venda = float(input('Informe o valor da venda: '))
        meta = float(input('Informe a meta: '))
    except ValueError:
        print('Erro!!! Digite apenas números')