# Classe que representa um nó da estrutura encadeada
class No:

    # Método construtor da classe, executado quando criamos um novo nó
    def __init__(self, valor):

        # Guarda o valor que será armazenado dentro do nó
        # Exemplo: 10, 20, 30 etc.
        self.valor = valor

        # Ponteiro para o próximo nó da fila
        # Começa como None porque ainda não sabemos qual será o próximo elemento
        self.proximo = None


# Classe que representa a estrutura da fila encadeada
class FilaEncadeada:

    # Método construtor da fila
    def __init__(self):

        # Ponteiro que indica o primeiro elemento da fila
        # Inicialmente a fila está vazia, então é None
        self.inicio = None

        # Ponteiro que indica o último elemento da fila
        # Também começa como None porque a fila está vazia
        self.fim = None


    # Método responsável por inserir um novo elemento no final da fila
    def enqueue(self, valor):

        # Cria um novo nó contendo o valor que foi passado como parâmetro
        novo = No(valor)

        # Verifica se a fila está vazia
        # Isso acontece quando o ponteiro do fim é None
        if self.fim is None:

            # Se estiver vazia, o novo nó será o primeiro da fila
            self.inicio = novo

            # E também será o último da fila
            self.fim = novo

            # Encerra o método porque já inserimos o primeiro elemento
            return

        # Caso a fila já tenha elementos:
        # O último nó da fila passa a apontar para o novo nó
        self.fim.proximo = novo

        # Agora o novo nó se torna o último da fila
        self.fim = novo


    # Método responsável por remover um elemento da fila
    def dequeue(self):

        # Verifica se a fila está vazia
        if self.inicio is None:

            # Se estiver vazia, não há nada para remover
            return

        # O primeiro elemento da fila é removido
        # Isso acontece movendo o ponteiro de início para o próximo nó
        self.inicio = self.inicio.proximo

        # Se depois da remoção o início virou None
        # significa que a fila ficou vazia
        if self.inicio is None:

            # Então o ponteiro do fim também deve virar None
            self.fim = None


    # Método usado para percorrer toda a fila e retornar os elementos
    def elementos(self):

        # Criamos uma variável chamada atual
        # Ela começa apontando para o primeiro elemento da fila
        atual = self.inicio

        # Criamos uma lista vazia para armazenar os valores encontrados
        lista = []

        # Enquanto existir um nó atual
        while atual:

            # Pegamos o valor armazenado no nó
            # e adicionamos na lista
            lista.append(atual.valor)

            # Avançamos para o próximo nó da fila
            atual = atual.proximo

        # Depois de percorrer toda a fila
        # retornamos a lista com todos os valores
        return lista