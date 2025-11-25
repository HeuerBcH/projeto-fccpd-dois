from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

USUARIOS = [
    {
        "id": 1,
        "nome": "Ana Silva",
        "email": "ana.silva@email.com",
        "telefone": "+55 11 98765-4321",
        "endereco": "Rua das Flores, 123 - São Paulo, SP"
    },
    {
        "id": 2,
        "nome": "Bruno Costa",
        "email": "bruno.costa@email.com",
        "telefone": "+55 21 97654-3210",
        "endereco": "Av. Atlântica, 456 - Rio de Janeiro, RJ"
    },
    {
        "id": 3,
        "nome": "Carla Santos",
        "email": "carla.santos@email.com",
        "telefone": "+55 85 96543-2109",
        "endereco": "Rua Iracema, 789 - Fortaleza, CE"
    }
]

@app.route('/')
def home():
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
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'users-service',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Users Service iniciando na porta 3001...")
    app.run(host='0.0.0.0', port=3001, debug=True)

