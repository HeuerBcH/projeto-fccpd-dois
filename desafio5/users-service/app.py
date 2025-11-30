from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

USUARIOS = [
    {
        "id": 1,
        "nome": "Lucas Martins",
        "email": "lucas.martins@loja.com.br",
        "telefone": "+55 11 91234-5678",
        "endereco": "Av. Paulista, 1500 - São Paulo, SP"
    },
    {
        "id": 2,
        "nome": "Juliana Pereira",
        "email": "juliana.pereira@loja.com.br",
        "telefone": "+55 21 98765-4321",
        "endereco": "Rua Copacabana, 250 - Rio de Janeiro, RJ"
    },
    {
        "id": 3,
        "nome": "Rafael Cardoso",
        "email": "rafael.cardoso@loja.com.br",
        "telefone": "+55 31 99876-5432",
        "endereco": "Av. Afonso Pena, 800 - Belo Horizonte, MG"
    }
]

@app.route('/')
def inicio():
    return jsonify({
        'service': 'Users Service',
        'version': '1.0.0',
        'status': 'online'
    })

@app.route('/users', methods=['GET'])
def listar_usuarios():
    return jsonify({
        'success': True,
        'count': len(USUARIOS),
        'data': USUARIOS
    })

@app.route('/users/<int:user_id>', methods=['GET'])
def buscar_usuario(user_id):
    usuario = next((u for u in USUARIOS if u['id'] == user_id), None)
    
    if usuario:
        return jsonify({
            'success': True,
            'data': usuario
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Usuário não encontrado'
        }), 404

@app.route('/health', methods=['GET'])
def verificar_saude():
    return jsonify({
        'status': 'healthy',
        'service': 'users-service',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Users Service iniciando na porta 3001...")
    app.run(host='0.0.0.0', port=3001, debug=True)

