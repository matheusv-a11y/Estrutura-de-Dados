"""
Inventário de RPG com lista encadeada.

Cenário: a mochila de um herói. Cada item é um nó da lista.
A lista encadeada foi implementada pelo grupo (sem list, deque etc. na estrutura central).

n = quantidade de itens diferentes na mochila.
Mochila vazia (n = 0) é tratada como caso especial: todas as funções terminam em O(1).
Os nomes dos itens são comparados sem diferenciar maiúsculas de minúsculas.
"""


class Item:
    def __init__(self, nome, tipo, peso, quantidade):
        self.nome = nome
        self.tipo = tipo
        self.peso = peso
        self.quantidade = quantidade

    def __str__(self):
        return f"{self.nome} | tipo: {self.tipo} | peso: {self.peso} | qtd: {self.quantidade}"


class Node:
    def __init__(self, item):
        self.data = item
        self.next = None


class Inventario:
    def __init__(self):
        self.head = None

    # 1) Adicionar item
    # Se o item já existe, soma a quantidade; senão, insere no início.
    # Complexidade de tempo:
    #   Melhor caso: O(1) — lista vazia ou item já logo na cabeça (head).
    #   Caso médio e pior caso: O(n) — buscar_item percorre a lista até encontrar
    #   ou chegar ao fim (ex.: item ausente ou no final).
    #   A inserção na cabeça em si é O(1).
    def adicionar_item(self, item):
        existente = self.buscar_item(item.nome)  # O(1) melhor caso; O(n) médio/pior caso
        if existente is not None:
            existente.quantidade += item.quantidade
            return "atualizado"

        novo_no = Node(item)
        novo_no.next = self.head  # funciona também com lista vazia (head é None)
        self.head = novo_no
        return "adicionado"

    # 2) Remover item pelo nome
    # Complexidade de tempo:
    #   Melhor caso: O(1) — lista vazia ou item na cabeça.
    #   Caso médio e pior caso: O(n) — percorre até o nó anterior ao alvo ou até o fim.
    def remover_item(self, nome):
        if self.head is None:  # lista vazia
            return False

        if self.head.data.nome.lower() == nome.lower():  # remoção da cabeça
            self.head = self.head.next
            return True

        aux = self.head
        while aux.next is not None:  # procura o nó ANTERIOR ao que será removido
            if aux.next.data.nome.lower() == nome.lower():
                aux.next = aux.next.next  # pula o nó removido
                return True
            aux = aux.next
        return False  # item não existe

    # 3) Buscar item pelo nome
    # Complexidade de tempo:
    #   Melhor caso: O(1) — item na cabeça.
    #   Caso médio e pior caso: O(n) — item no último nó ou inexistente.
    def buscar_item(self, nome):
        aux = self.head
        while aux is not None:
            if aux.data.nome.lower() == nome.lower():
                return aux.data
            aux = aux.next
        return None

    # 4) Listar itens
    # Complexidade: O(n) para uma mochila com n >= 1 itens, pois visita cada nó.
    # Caso especial: mochila vazia (n = 0), retorna em O(1).
    def listar(self):
        if self.head is None:
            print("A mochila está vazia.")
            return
        aux = self.head
        while aux is not None:
            print(" -", aux.data)
            aux = aux.next

    # 5) Operação do cenário: usar item (consome 1 unidade; remove o nó se zerar)
    # Complexidade de tempo:
    #   Melhor caso: O(1) — item na cabeça com quantidade > 1.
    #   Caso médio e pior caso: O(n) — busca O(n) e, se zerar, remoção O(n).
    def usar_item(self, nome):
        item = self.buscar_item(nome)  # O(1) melhor caso; O(n) médio/pior caso
        if item is None:
            return False
        item.quantidade -= 1
        if item.quantidade == 0:
            self.remover_item(nome)  # O(1) na cabeça; O(n) nos demais casos
        return True

    # 6) Operação do cenário: peso total da mochila
    # Complexidade: O(n) para n >= 1, pois percorre todos os nós.
    # Caso especial: mochila vazia (n = 0), retorna 0.0 em O(1).
    def peso_total(self):
        total = 0.0
        aux = self.head
        while aux is not None:
            total += aux.data.peso * aux.data.quantidade
            aux = aux.next
        return total


def ler_numero(texto, tipo=int, permitir_zero=False):
    try:
        valor = tipo(input(texto))
        if permitir_zero:
            if valor < 0:
                print("Digite um valor maior ou igual a zero.")
                return None
        else:
            if valor <= 0:
                print("Digite um valor maior que zero.")
                return None
        return valor
    except ValueError:
        print("Valor inválido.")
        return None


def menu():
    print("\n=== Mochila do Herói ===")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Buscar item")
    print("4 - Listar mochila")
    print("5 - Usar item")
    print("6 - Peso total")
    print("0 - Sair")


def main():
    mochila = Inventario()

    while True:
        menu()
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Nome: ").strip()
            tipo = input("Tipo (arma, poção, armadura...): ").strip()
            peso = ler_numero("Peso: ", float, permitir_zero=True)
            qtd = ler_numero("Quantidade: ", int, permitir_zero=False)
            if nome and tipo and peso is not None and qtd is not None:
                status = mochila.adicionar_item(Item(nome, tipo, peso, qtd))
                if status == "atualizado":
                    print("Quantidade do item atualizada na mochila!")
                else:
                    print("Item adicionado!")

        elif opcao == "2":
            nome = input("Nome do item: ").strip()
            print("Removido!" if mochila.remover_item(nome) else "Item não encontrado.")

        elif opcao == "3":
            nome = input("Nome do item: ").strip()
            item = mochila.buscar_item(nome)
            print(item if item else "Item não encontrado.")

        elif opcao == "4":
            mochila.listar()

        elif opcao == "5":
            nome = input("Nome do item: ").strip()
            print("Item usado!" if mochila.usar_item(nome) else "Item não encontrado.")

        elif opcao == "6":
            print(f"Peso total: {mochila.peso_total():.2f}")

        elif opcao == "0":
            print("Até a próxima aventura!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
