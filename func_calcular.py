import menu
import func_simulation

def calcular():
    opcao = None
    valor_inicial = float(input("Qual o valor incial: "))
    taxa = float(input("Qual a taxa aplicada: "))
    aporte = float(input("Qual o aporte mensal?: "))
    valor_desejado = float(input("Qual seu valor desejado? "))

    saldo = valor_inicial
    mes = 0

    while saldo < valor_desejado:
        saldo = saldo * (1 + taxa) + aporte
        mes = mes + 1

    print(f"\nVoce conseguira alcançar o valor desejado em {mes} meses, valor resultante: {saldo:.2f}")

    while opcao != 0:
        print("\n=== SIMULADOR DE INVESTIMENTOS PRO ===")
        print("1. Simular por Tempo Fixo")
        print("0. Voltar para menu")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            func_simulation.simulacao()
            pass            
        elif opcao == '0':
            menu.menu()
        else:
            print("Opção inválida.")