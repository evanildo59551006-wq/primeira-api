from flask import Flask, jsonify

app = Flask(__name__)

alunos = [
    {"id": 1, "nome": "Ana", "cuso": "Tecnico em Imformatica"},
    {"id": 2, "nome": "Bruno", "cuso": "Tecnico em Imformatica"},
    {"id": 3, "nome": "Carla", "cuso": "Tecnico em Imformatica"}

]


@app.route("/")
def home():
    return jsonify({
        "mensage": "Minha primeira API estça funcionado",
        "statUs": "OK"
    })


@app.route("/test")
def health():
    return jsonify({
        'Statos': "ok",
        "mensagem": "API esta saudavel e funcionado"
    })


@app.route("/alunos")
def lista_alunos():
    return jsonify(alunos)


@app.route("/alunos/<int:id>")
def buscar_aluno(id):
    for aluno in alunos:
        if aluno["id"] == id:
            return jsonify(aluno)
    return jsonify(({"erro": "Aluno nao encontrado"}), 404)



if __name__ == "__main__":
    app.run(debug=True)
