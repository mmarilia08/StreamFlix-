from flask import Flask, request, jsonify

app = Flask(__name__)

filmes =[
  {
      
    "id": 1,
    "titulo": "Matrix",
    "diretor": "Wachowski"
  },
  {
    "id": 2,
    "titulo": "O Senhor dos Anéis",
    "diretor": "Peter Jackson"
  },
  {
    "id": 3,
    "titulo": "Gladiador",
    "diretor": "Ridley Scott"
  }
]

@app.route('/filmes', methods=['GET'])
def listar_filmes():
    return jsonify(filmes)

@app.route('/filmes', methods=['POST'])
def adicionar_filme():
    novo_filme = request.json
    if not novo_filme.get('id') or not novo_filme.get('titulo'):
        return jsonify({'erro': 'ID e título são obrigatórios'}), 400
 
    for filme in filmes:
        if filme['id'] == novo_filme['id']:
            return jsonify({'erro': 'ID já existente'}), 400
    filmes.append(novo_filme)
    return jsonify(novo_filme), 201

@app.route('/filmes/<int:filme_id>', methods=['GET'])
def buscar_filme(filme_id):
    for filme in filmes:
        if filme['id'] == filme_id:
            return jsonify(filme)
    return jsonify({'erro': 'Filme não encontrado'}), 404

@app.route('/filmes/<int:filme_id>', methods=['DELETE'])
def deletar_filme(filme_id):
    for i, filme in enumerate(filmes):
        if filme['id'] == filme_id:
            del filmes[i]
            return jsonify({'mensagem': 'Filme deletado com sucesso'})
    return jsonify({'erro': 'Filme não encontrado'}), 404

@app.route('/filmes/<int:filme_id>', methods=['PUT'])
def atualizar_filme(filme_id):
    dados = request.json
    for filme in filmes:
        if filme['id'] == filme_id:
            filme.update(dados)
            return jsonify(filme)
    return jsonify({'erro': 'Filme não encontrado'}), 404

@app.route('/')
def index():
    return jsonify({'mensagem': 'API de filmes está rodando. Use /filmes para interagir.'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
