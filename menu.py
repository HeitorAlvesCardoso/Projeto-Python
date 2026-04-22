import func_simulation
import func_calcular

def menu():
    opcao = None
    while opcao != 0:
        print("\n=== SIMULADOR DE INVESTIMENTOS PRO ===")
        print("1. Simular por Tempo Fixo")
        print("2. Calcular Tempo para Meta")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            func_simulation.simulacao()
            pass 
        elif opcao == '2':
            func_calcular.calcular()
            pass            
        elif opcao == '0':
            exit()
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()