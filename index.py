def limpa_tela():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    print("Sistema Inicializado com sucesso... ")

limpa_tela()
main()