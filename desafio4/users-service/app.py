from flask import Flask, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

USUARIOS = [
    {
        "id": 1,
        "nome": "Roberto Mendes",
        "email": "roberto.mendes@empresa.com.br",
        "criado_em": "2023-02-10T08:30:00"
    },
    {
        "id": 2,
        "nome": "Fernanda Lima",
        "email": "fernanda.lima@empresa.com.br",
        "criado_em": "2023-04-18T11:45:00"
    },
    {
        "id": 3,
        "nome": "Marcelo Souza",
        "email": "marcelo.souza@empresa.com.br",
        "criado_em": "2023-07-05T14:20:00"
    },
    {
        "id": 4,
        "nome": "Patricia Alves",
        "email": "patricia.alves@empresa.com.br",
        "criado_em": "2023-09-12T09:00:00"
    },
    {
        "id": 5,
        "nome": "Gustavo Rocha",
        "email": "gustavo.rocha@empresa.com.br",
        "criado_em": "2023-12-01T16:30:00"
    }
]

@app.route('/')
def inicio():
    return jsonify({
        'service': 'Users Service',
        'version': '1.0.0',
        'status': 'online',
        'endpoints': {
            '/users': 'GET - Lista todos os usuários',
            '/users/<id>': 'GET - Busca usuário por ID',
            '/health': 'GET - Health check'
        }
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
    print("Users Service iniciando na porta 8001...")
    app.run(host='0.0.0.0', port=8001, debug=True)

