from flask import Flask, render_template, request, redirect
from estrutura.lista_encadeada import ListaEncadeada
from estrutura.fila_encadeada import FilaEncadeada
from estrutura.pilha_encadeada import PilhaEncadeada


app = Flask(__name__)

lista = ListaEncadeada()
fila = FilaEncadeada()
pilha = PilhaEncadeada()


@app.route("/")
def home():

    return render_template(
        "index.html",
        lista=lista.elementos(),
        fila=fila.elementos(),
        pilha=pilha.elementos()
    )


@app.route("/lista/add", methods=["POST"])
def lista_add():

    valor = request.form["valor"]
    lista.inserir(valor)

    return redirect("/")


@app.route("/lista/remove")
def lista_remove():

    lista.remover()
    return redirect("/")


@app.route("/fila/add", methods=["POST"])
def fila_add():

    valor = request.form["valor"]
    fila.enqueue(valor)

    return redirect("/")


@app.route("/fila/remove")
def fila_remove():

    fila.dequeue()
    return redirect("/")


@app.route("/pilha/add", methods=["POST"])
def pilha_add():

    valor = request.form["valor"]
    pilha.push(valor)

    return redirect("/")


@app.route("/pilha/remove")
def pilha_remove():

    pilha.pop()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)