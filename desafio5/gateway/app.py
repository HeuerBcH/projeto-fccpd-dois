from flask import Flask, jsonify, request
import requests
import os
from datetime import datetime

app = Flask(__name__)

USERS_SERVICE_URL = os.environ.get('USERS_SERVICE_URL', 'http://users-service:3001')
ORDERS_SERVICE_URL = os.environ.get('ORDERS_SERVICE_URL', 'http://orders-service:3002')

def fazer_requisicao(url, timeout=5):
    try:
        response = requests.get(url, timeout=timeout)
        if response.status_code == 200:
            return response.json(), None
        else:
            return None, f"Status {response.status_code}"
    except requests.exceptions.Timeout:
        return None, "Timeout ao conectar com o serviço"
    except requests.exceptions.ConnectionError:
        return None, "Serviço indisponível"
    except Exception as e:
        return None, str(e)

@app.route('/')
def inicio():
    return jsonify({
        'service': 'API Gateway',
        'version': '1.0.0',
        'status': 'online',
        'endpoints': {
            '/users': 'GET - Lista todos os usuários',
            '/users/<id>': 'GET - Busca usuário por ID',
            '/orders': 'GET - Lista todos os pedidos',
            '/orders/<id>': 'GET - Busca pedido por ID',
            '/users/<id>/orders': 'GET - Pedidos de um usuário específico',
            '/health': 'GET - Health check de todos os serviços'
        }
    })

@app.route('/users', methods=['GET'])
def listar_usuarios():
    data, error = fazer_requisicao(f"{USERS_SERVICE_URL}/users")
    
    if error:
        return jsonify({
            'success': False,
            'error': error,
            'service': 'users-service'
        }), 503
    
    return jsonify({
        'success': True,
        'gateway': 'api-gateway',
        'service': 'users-service',
        **data
    })

@app.route('/users/<int:user_id>', methods=['GET'])
def buscar_usuario(user_id):
    data, error = fazer_requisicao(f"{USERS_SERVICE_URL}/users/{user_id}")
    
    if error:
        return jsonify({
            'success': False,
            'error': error,
            'service': 'users-service'
        }), 503
    
    return jsonify({
        'success': True,
        'gateway': 'api-gateway',
        'service': 'users-service',
        **data
    })

@app.route('/orders', methods=['GET'])
def listar_pedidos():
    user_id = request.args.get('user_id', type=int)
    
    url = f"{ORDERS_SERVICE_URL}/orders"
    if user_id:
        url += f"?user_id={user_id}"
    
    data, error = fazer_requisicao(url)
    
    if error:
        return jsonify({
            'success': False,
            'error': error,
            'service': 'orders-service'
        }), 503
    
    return jsonify({
        'success': True,
        'gateway': 'api-gateway',
        'service': 'orders-service',
        **data
    })

@app.route('/orders/<int:order_id>', methods=['GET'])
def buscar_pedido(order_id):
    data, error = fazer_requisicao(f"{ORDERS_SERVICE_URL}/orders/{order_id}")
    
    if error:
        return jsonify({
            'success': False,
            'error': error,
            'service': 'orders-service'
        }), 503
    
    return jsonify({
        'success': True,
        'gateway': 'api-gateway',
        'service': 'orders-service',
        **data
    })

@app.route('/users/<int:user_id>/orders', methods=['GET'])
def pedidos_do_usuario(user_id):
    user_data, user_error = fazer_requisicao(f"{USERS_SERVICE_URL}/users/{user_id}")
    
    if user_error:
        return jsonify({
            'success': False,
            'error': f"Erro ao buscar usuário: {user_error}",
            'service': 'users-service'
        }), 503
    
    orders_data, orders_error = fazer_requisicao(f"{ORDERS_SERVICE_URL}/orders/user/{user_id}")
    
    if orders_error:
        return jsonify({
            'success': False,
            'error': f"Erro ao buscar pedidos: {orders_error}",
            'service': 'orders-service'
        }), 503
    
    usuario = user_data.get('data', {})
    pedidos = orders_data.get('data', [])
    
    total_gasto = sum(p['valor_total'] for p in pedidos)
    
    return jsonify({
        'success': True,
        'gateway': 'api-gateway',
        'user': usuario,
        'orders': {
            'count': len(pedidos),
            'total_gasto': total_gasto,
            'data': pedidos
        }
    })

@app.route('/health', methods=['GET'])
def verificar_saude():
    status = {
        'gateway': 'ok',
        'users_service': 'unknown',
        'orders_service': 'unknown'
    }
    
    _, error = fazer_requisicao(f"{USERS_SERVICE_URL}/health", timeout=3)
    status['users_service'] = 'ok' if error is None else 'error'
    
    _, error = fazer_requisicao(f"{ORDERS_SERVICE_URL}/health", timeout=3)
    status['orders_service'] = 'ok' if error is None else 'error'
    
    return jsonify({
        'gateway': 'api-gateway',
        'timestamp': datetime.now().isoformat(),
        'services': status
    })

if __name__ == '__main__':
    print("API Gateway iniciando na porta 8080...")
    print(f"Users Service: {USERS_SERVICE_URL}")
    print(f"Orders Service: {ORDERS_SERVICE_URL}")
    app.run(host='0.0.0.0', port=8080, debug=True)

