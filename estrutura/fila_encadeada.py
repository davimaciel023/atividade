class No:

    def __init__(self, valor):

        self.valor = valor
        self.proximo = None


class FilaEncadeada:

    def __init__(self):
        self.inicio = None
        self.fim = None


    def enqueue(self, valor):

        novo = No(valor)

        if self.fim is None:

            self.inicio = novo
            self.fim = novo

            return

        self.fim.proximo = novo

        self.fim = novo


    def dequeue(self):

        if self.inicio is None:
            return

        self.inicio = self.inicio.proximo

        if self.inicio is None:
            self.fim = None


    def elementos(self):

        atual = self.inicio
        lista = []

        while atual:
            lista.append(atual.valor)
            atual = atual.proximo

        return lista