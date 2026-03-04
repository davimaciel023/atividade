class Valor:  #Aqui eu estou definindo o modelo do meu Nó
    def __init__(self, valor): #Tô dizendo que ele vai iniciar e vai receber um parametro
        self.valor = valor # O parametro que eu passei na funcão eu guardo nessa variável "self.valor" que vai ser o que u usuário digitar
        self.prox = None # Aqui eu estou criando uma nova variavel que vai guardar o proximo valor que o usuário digitar


def listar(lista): # Aqui será a função que vai pegar o valor que o usuário digitar e criar a lista
    atual = lista # Aqui eu crio uma variável chamada "atual" que receberá a lista completa com os numero que o usuário digitou

    while atual: # Inicio um loop de repetição para percorrer toda a lista
        print(atual.valor, end="->") # Aqui eu tô exibindo os valores da lista, uma por uma
        atual = atual.prox # Aqui eu to dizendo que a variavel agora vai ser o valor do proximo numero da lista

    print("Encerrou") # quando o loop encerrar, aqui vai mostrar que encerrou


lista = None  # Aqui eu crio uma variavel com o nome de lista para receber os numeros, e inicialmente eu digo que ele é None

while True: # Inicio um loop de repetição para saber os numeros 
    numero = int(input("Digite um número: ")) # Aqui eu pergunto os numeros ao usuário


    novo = Valor(numero) # Aqui eu crio uma variavel que receberá a Class crianda lá em cima, e passo com parametro o numero que o usuário digitou

    if lista is None: # Verifico se a lista está vazia, se sim, a variavel receberá a variavel "novo"
        lista = novo
    else: # Se não estiver vazia, crio uma variavel com o nome "atual" para receber a lista atual
        atual = lista
        while atual.prox: # crio um loop para armazernar o proximo valor da lista
            atual = atual.prox
        atual.prox = novo


    if numero == 0: # Se o usuário digitar 0, o loop para
        break

print("Lista final:")  
listar(lista) #chamo a função que criei em cima, e passo como parametro a lista completa