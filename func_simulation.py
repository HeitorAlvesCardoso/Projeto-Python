import menu
import func_calcular

def simulacao():
    opcao = None
    valor_inicial = float(input("Qual o valor incial: "))
    taxa = float(input("Qual a taxa aplicada: "))
    aporte = float(input("Qual o aporte mensal?: "))
    duracao = int(input("Qual a duração do investimento em meses? "))
    saldo = valor_inicial

    for i in range(duracao):
        saldo = saldo * (1 + taxa) + aporte
        print(f"\nmes: {i+1} || investimento aplicado no mes: R$ {saldo:.2f}")

    while opcao != 0:
        print("\n=== SIMULADOR DE INVESTIMENTOS PRO ===")
        print("1. Calcular Tempo para Meta")
        print("0. Voltar para menu")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            func_calcular.calcular()
            pass            
        elif opcao == '0':
            menu.menu()
        else:
            print("Opção inválida.")

            
