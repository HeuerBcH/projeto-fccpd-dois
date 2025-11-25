from flask import Flask, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

USUARIOS = [
    {
        "id": 1,
        "nome": "Ana Silva",
        "email": "ana.silva@email.com",
        "criado_em": "2023-01-15T10:00:00"
    },
    {
        "id": 2,
        "nome": "Bruno Costa",
        "email": "bruno.costa@email.com",
        "criado_em": "2023-03-22T14:30:00"
    },
    {
        "id": 3,
        "nome": "Carla Santos",
        "email": "carla.santos@email.com",
        "criado_em": "2023-06-10T09:15:00"
    },
    {
        "id": 4,
        "nome": "Diego Oliveira",
        "email": "diego.oliveira@email.com",
        "criado_em": "2023-08-05T16:45:00"
    },
    {
        "id": 5,
        "nome": "Elena Ferreira",
        "email": "elena.ferreira@email.com",
        "criado_em": "2023-11-20T11:20:00"
    }
]

@app.route('/')
def home():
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
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'users-service',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Users Service iniciando na porta 8001...")
    app.run(host='0.0.0.0', port=8001, debug=True)

