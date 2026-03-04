# Classe que representa um nó da lista encadeada
# Cada nó guarda um valor e uma referência para o próximo nó
class No:

    # Método construtor da classe
    # Ele é chamado automaticamente quando criamos um novo nó
    def __init__(self, valor):

        # Aqui armazenamos o valor que o usuário inseriu
        # Exemplo: 10, 20, 30 etc.
        self.valor = valor

        # Aqui criamos um ponteiro para o próximo nó da lista
        # Inicialmente ele é None porque ainda não existe próximo elemento
        self.proximo = None


# Classe que representa a estrutura da lista encadeada
class ListaEncadeada:

    # Construtor da lista
    def __init__(self):

        # "inicio" aponta para o primeiro nó da lista
        # Começa como None porque a lista inicia vazia
        self.inicio = None


    # Método responsável por inserir um novo valor na lista
    def inserir(self, valor):

        # Criamos um novo nó passando o valor digitado pelo usuário
        novo = No(valor)

        # Verificamos se a lista está vazia
        if self.inicio is None:

            # Se estiver vazia, o novo nó passa a ser o primeiro da lista
            self.inicio = novo

            # Encerramos o método porque já inserimos o primeiro elemento
            return

        # Se a lista já possui elementos
        # criamos uma variável chamada "atual"
        # que começa apontando para o início da lista
        atual = self.inicio

        # Percorremos a lista até encontrar o último nó
        # ou seja, até encontrar um nó que não tenha próximo
        while atual.proximo:

            # avançamos para o próximo nó
            atual = atual.proximo

        # Quando chegamos no último nó
        # fazemos ele apontar para o novo nó criado
        atual.proximo = novo


    # Método responsável por remover um elemento da lista
    def remover(self):

        # Verificamos se a lista está vazia
        if self.inicio is None:

            # Se estiver vazia não há nada para remover
            return

        # Aqui removemos o primeiro elemento da lista
        # fazemos o início apontar para o segundo nó
        self.inicio = self.inicio.proximo


    # Método que percorre a lista e retorna todos os elementos
    def elementos(self):

        # Criamos uma variável chamada atual
        # ela começa apontando para o primeiro nó
        atual = self.inicio

        # Criamos uma lista vazia para armazenar os valores encontrados
        lista = []

        # Enquanto existir um nó atual
        while atual:

            # Pegamos o valor armazenado no nó
            # e adicionamos dentro da lista
            lista.append(atual.valor)

            # avançamos para o próximo nó da lista
            atual = atual.proximo

        # Após percorrer toda a lista
        # retornamos a lista com todos os valores
        return lista