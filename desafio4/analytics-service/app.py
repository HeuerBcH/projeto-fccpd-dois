from flask import Flask, jsonify
from datetime import datetime, timedelta
import requests
import os

app = Flask(__name__)

USERS_SERVICE_URL = os.environ.get('USERS_SERVICE_URL', 'http://users-service:8001')

def calcular_dias_ativo(data_criacao_str):
    try:
        data_criacao = datetime.fromisoformat(data_criacao_str)
        dias_ativo = (datetime.now() - data_criacao).days
        return max(0, dias_ativo)
    except:
        return 0

def obter_status_usuario(dias_ativo):
    if dias_ativo < 30:
        return "Novo"
    elif dias_ativo < 180:
        return "Ativo"
    elif dias_ativo < 365:
        return "Experiente"
    else:
        return "Veterano"

def buscar_usuarios():
    try:
        response = requests.get(f"{USERS_SERVICE_URL}/users", timeout=5)
        if response.status_code == 200:
            return response.json().get('data', [])
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(f"Erro ao conectar com users-service: {e}")
        return None

@app.route('/')
def inicio():
    return jsonify({
        'service': 'Analytics Service',
        'version': '1.0.0',
        'status': 'online',
        'users_service': USERS_SERVICE_URL,
        'endpoints': {
            '/analytics': 'GET - Análise combinada de usuários',
            '/analytics/<id>': 'GET - Análise de usuário específico',
            '/health': 'GET - Health check'
        }
    })

@app.route('/analytics', methods=['GET'])
def analisar_usuarios():
    usuarios = buscar_usuarios()
    
    if usuarios is None:
        return jsonify({
            'success': False,
            'error': 'Não foi possível conectar ao serviço de usuários'
        }), 503
    
    analytics = []
    total_ativos = 0
    
    for usuario in usuarios:
        dias_ativo = calcular_dias_ativo(usuario['criado_em'])
        status = obter_status_usuario(dias_ativo)
        
        if dias_ativo > 0:
            total_ativos += 1
        
        analytics.append({
            'id': usuario['id'],
            'nome': usuario['nome'],
            'email': usuario['email'],
            'dias_ativo': dias_ativo,
            'status': status,
            'criado_em': usuario['criado_em'],
            'mensagem': f"Usuário {usuario['nome']} {status.lower()} desde {usuario['criado_em'][:10]} ({dias_ativo} dias ativo)"
        })
    
    return jsonify({
        'success': True,
        'source': 'analytics-service',
        'users_source': USERS_SERVICE_URL,
        'total_usuarios': len(analytics),
        'total_ativos': total_ativos,
        'data': analytics
    })

@app.route('/analytics/<int:user_id>', methods=['GET'])
def analisar_usuario(user_id):
    try:
        response = requests.get(f"{USERS_SERVICE_URL}/users/{user_id}", timeout=5)
        
        if response.status_code == 404:
            return jsonify({
                'success': False,
                'error': 'Usuário não encontrado'
            }), 404
        
        if response.status_code != 200:
            return jsonify({
                'success': False,
                'error': 'Erro ao buscar usuário'
            }), 503
        
        usuario = response.json().get('data')
        dias_ativo = calcular_dias_ativo(usuario['criado_em'])
        status = obter_status_usuario(dias_ativo)
        
        return jsonify({
            'success': True,
            'data': {
                'id': usuario['id'],
                'nome': usuario['nome'],
                'email': usuario['email'],
                'dias_ativo': dias_ativo,
                'status': status,
                'criado_em': usuario['criado_em'],
                'mensagem': f"Usuário {usuario['nome']} {status.lower()} desde {usuario['criado_em'][:10]} ({dias_ativo} dias ativo)"
            }
        })
        
    except requests.exceptions.RequestException as e:
        return jsonify({
            'success': False,
            'error': f'Erro ao conectar com users-service: {str(e)}'
        }), 503

@app.route('/health', methods=['GET'])
def verificar_saude():
    users_health = 'unknown'
    
    try:
        response = requests.get(f"{USERS_SERVICE_URL}/health", timeout=3)
        if response.status_code == 200:
            users_health = 'connected'
        else:
            users_health = 'error'
    except:
        users_health = 'disconnected'
    
    return jsonify({
        'status': 'healthy',
        'service': 'analytics-service',
        'users_service_status': users_health,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print(f"Analytics Service iniciando na porta 8002...")
    print(f"Conectando ao Users Service em: {USERS_SERVICE_URL}")
    app.run(host='0.0.0.0', port=8002, debug=True)

