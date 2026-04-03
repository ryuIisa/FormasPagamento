print('{:─^50}'.format(' ໒꒱ SISTEMA DE FORMAS DE PAGAMENTO ໒꒱ '))
preço = float(input('Digite o preço das compras: R$ '))
op = int(input('''Formas de pagamento: 
꒰1꒱ à vista dinheiro/cheque
꒰2꒱ à vista cartão
꒰3꒱ 2x no cartão
꒰4꒱ 3x ou mais no cartão
Digite a opção de pagamento: '''))
if op == 1 or op == 2 or op == 3:
    print('Sua compra de ', end='')
    if op == 1:
        desc = preço * 0.90
        print(f'R${preço:.2f} vai custar R${desc:.2f} no final.')
    elif op == 2:
        desc = preço * 0.95
        print(f'R${preço:.2f} vai custar R${desc:.2f} no final.')
    else:
        print(f'R${preço:.2f} vai custar R${preço / 2} em 2x SEM JUROS no final.')
else:
    parcelas = int(input('Quantas parcelas? '))
    juros = preço * 1.2
    print(f'''Sua compra será parcelada em {parcelas}x de R${juros / parcelas:.2f} no cartão COM JUROS.
Sua compra de R${preço:.2f} vai custar R${juros:.2f} no final.''')
