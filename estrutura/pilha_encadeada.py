class No:

    def __init__(self, valor):

        self.valor = valor
        self.proximo = None


class PilhaEncadeada:

    def __init__(self):

        self.topo = None

    def push(self, valor):

        novo = No(valor)
        novo.proximo = self.topo
        self.topo = novo


    def pop(self):

        if self.topo is None:
            return

        self.topo = self.topo.proximo


    def elementos(self):

        atual = self.topo
        lista = []

        while atual:

            lista.append(atual.valor)
            atual = atual.proximo

        return lista