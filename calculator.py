import os
operacoes_permitidas = {'+', '-', '/', '*'}
comandos_app = {'i', 's'}

os.system('cls')

while True:
    resposta = input('Pressione I para iniciar ou S para sair \n')
    if resposta not in comandos_app:
        raise ValueError('Escolha inválida! Tente novamente')
    elif resposta.strip().lower() == 'i':
        try:
            operacao = input('Insira qual operação deseja realizar: \n + para soma \n - para subtração \n / para divisão \n * para multiplicação \n').strip()
            if operacao not in operacoes_permitidas:
                raise(ValueError, TypeError)
            else:
                if operacao == '+':
                    n1 = float(input('Insira o primeiro valor: '))
                    n2 = float(input('Insira o segundo valor: '))
                    print(f'{n1} + {n2} = {n1+n2}')
                elif operacao == '-':
                    n1 = float(input('Insira o primeiro valor: '))
                    n2 = float(input('Insira o segundo valor: '))
                    print(f'{n1} - {n2} = {n1-n2}')
                elif operacao == '*':
                    n1 = float(input('Insira o primeiro valor: '))
                    n2 = float(input('Insira o segundo valor: '))
                    print(f'{n1} * {n2} = {n1*n2}')
                elif operacao == '/':
                    n1 = float(input('Insira o primeiro valor: '))
                    n2 = float(input('Insira o segundo valor: '))
                    if n2 == 0:
                        raise ZeroDivisionError
                    else:
                        print(f'{n1}/{n2} = {n1/n2}')
        except (TypeError, ValueError):
            print('Insira um valor válido!')
    elif resposta.strip().lower() == 's':
        print('Programa encerrado. Até a próxima!')
        break
