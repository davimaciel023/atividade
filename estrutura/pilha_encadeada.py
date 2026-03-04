# Classe que representa um nó da estrutura encadeada
# Cada nó guarda um valor e uma referência para o próximo nó
class No:

    # Método construtor da classe
    # É executado automaticamente quando criamos um novo nó
    def __init__(self, valor):

        # Aqui armazenamos o valor que será guardado dentro do nó
        # Exemplo: 10, 20, 30 etc.
        self.valor = valor

        # Ponteiro para o próximo nó da pilha
        # Inicialmente é None porque ainda não existe próximo elemento
        self.proximo = None


# Classe que representa a estrutura da pilha encadeada
class PilhaEncadeada:

    # Construtor da pilha
    def __init__(self):

        # "topo" aponta para o elemento que está no topo da pilha
        # Inicialmente a pilha está vazia, então é None
        self.topo = None


    # Método responsável por inserir um novo elemento na pilha
    # Operação chamada de PUSH
    def push(self, valor):

        # Criamos um novo nó com o valor recebido
        novo = No(valor)

        # O novo nó passa a apontar para o antigo topo da pilha
        # Isso mantém o encadeamento dos elementos
        novo.proximo = self.topo

        # Agora o novo nó se torna o topo da pilha
        self.topo = novo


    # Método responsável por remover o elemento do topo da pilha
    # Operação chamada de POP
    def pop(self):

        # Verificamos se a pilha está vazia
        if self.topo is None:

            # Se estiver vazia, não há nada para remover
            return

        # Removemos o elemento do topo
        # Fazemos o topo apontar para o próximo nó
        # Isso "descarta" o nó que estava no topo
        self.topo = self.topo.proximo


    # Método que percorre toda a pilha e retorna os elementos
    def elementos(self):

        # Criamos uma variável chamada "atual"
        # Ela começa apontando para o topo da pilha
        atual = self.topo

        # Criamos uma lista vazia para armazenar os valores encontrados
        lista = []

        # Enquanto existir um nó atual
        while atual:

            # Pegamos o valor armazenado no nó
            # e adicionamos na lista
            lista.append(atual.valor)

            # Avançamos para o próximo nó da pilha
            atual = atual.proximo

        # Após percorrer todos os nós
        # retornamos a lista com os valores encontrados
        return lista