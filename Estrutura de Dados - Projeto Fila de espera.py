class Nodo:
    def __init__(self, numero, cor):
        self.numero = numero
        self.cor = cor
        self.proximo = None


# Gerencia a fila de espera
class FilaDeEspera:
    def __init__(self):
        self.head = None
        self.contador_verde = 1
        self.contador_amarelo = 201


    def inserirSemPrioridade(self, nodo):
        if self.head is None:
            self.head = nodo
        else:
            atual = self.head
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = nodo


    def inserirComPrioridade(self, nodo):
        if self.head is None or self.head.cor == "V":
            nodo.proximo = self.head
            self.head = nodo
        else:
            atual = self.head
            anterior = None
            while atual and atual.cor == "A":
                anterior = atual
                atual = atual.proximo
            nodo.proximo = atual
            anterior.proximo = nodo
    # Insere o cartão a partir da cor
    def inserir(self):
        cor = input("Digite a cor do cartão (A para amarelo ou V para verde): ").strip().upper()

        if cor == "A":
            numero = self.contador_amarelo
            self.contador_amarelo += 1
        elif cor == "V":
            numero = self.contador_verde
            self.contador_verde += 1
        else:
            print("Cor inválida. Tente novamente.")
            return

        novo_nodo = Nodo(numero, cor)

        if self.head is None:
            self.head = novo_nodo
        elif cor == "V":
            self.inserirSemPrioridade(novo_nodo)
        else:  # cor == "A"
            self.inserirComPrioridade(novo_nodo)

    #Classe para imprimir a lista de espera
    def imprimirListaEspera(self):
        if self.head is None:
            print("A lista de espera está vazia.")
            return

        atual = self.head
        print("Lista de Espera:")
        while atual:
            print(f"Cartão {atual.cor} - Número {atual.numero}")
            atual = atual.proximo
    #Classe para chamar o número no paciente a partir da lista de prioridades
    def atenderPaciente(self):
        if self.head is None:
            print("Nenhum paciente na fila para atender.")
            return

        paciente = self.head
        self.head = self.head.proximo

        print(f"Atenção à chamada: Cartão {paciente.cor} - Número {paciente.numero}")
# Função principal com o menu do sistema
def menu():
    fila = FilaDeEspera()

    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1 – Adicionar paciente à fila")
        print("2 – Mostrar pacientes na fila")
        print("3 – Chamar paciente")
        print("4 – Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            fila.inserir()
        elif opcao == "2":
            fila.imprimirListaEspera()
        elif opcao == "3":
            fila.atenderPaciente()
        elif opcao == "4":
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")
menu()