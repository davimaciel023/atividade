class No:

    def __init__(self, valor):

        self.valor = valor

        self.proximo = None

class ListaEncadeada:

    def __init__(self):

        self.inicio = None


    def inserir(self, valor):

        novo = No(valor)

        if self.inicio is None:

            self.inicio = novo

            return

        atual = self.inicio

        while atual.proximo:

            atual = atual.proximo

        atual.proximo = novo


    def remover(self):

        if self.inicio is None:

            return

        self.inicio = self.inicio.proximo


    def elementos(self):

        atual = self.inicio

        lista = []

        while atual:

            lista.append(atual.valor)
            atual = atual.proximo

        return lista