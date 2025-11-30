from flask import Flask, jsonify, request
from datetime import datetime, timedelta

app = Flask(__name__)

PEDIDOS = [
    {
        "id": 1,
        "user_id": 1,
        "produto": "Smartphone Samsung Galaxy",
        "quantidade": 1,
        "valor_total": 2800.00,
        "status": "entregue",
        "data_pedido": "2024-01-08T14:20:00",
        "data_entrega": "2024-01-14T10:15:00"
    },
    {
        "id": 2,
        "user_id": 1,
        "produto": "Fone Bluetooth JBL",
        "quantidade": 1,
        "valor_total": 320.00,
        "status": "em_transito",
        "data_pedido": "2024-01-22T11:30:00",
        "data_entrega": None
    },
    {
        "id": 3,
        "user_id": 2,
        "produto": "Tablet iPad Air",
        "quantidade": 1,
        "valor_total": 4200.00,
        "status": "processando",
        "data_pedido": "2024-01-26T09:45:00",
        "data_entrega": None
    },
    {
        "id": 4,
        "user_id": 3,
        "produto": "Smart TV 50 polegadas",
        "quantidade": 1,
        "valor_total": 2100.00,
        "status": "entregue",
        "data_pedido": "2024-01-03T15:00:00",
        "data_entrega": "2024-01-10T13:45:00"
    },
    {
        "id": 5,
        "user_id": 2,
        "produto": "Câmera GoPro Hero",
        "quantidade": 1,
        "valor_total": 1850.00,
        "status": "entregue",
        "data_pedido": "2024-01-16T10:20:00",
        "data_entrega": "2024-01-21T16:00:00"
    }
]

@app.route('/')
def inicio():
    return jsonify({
        'service': 'Orders Service',
        'version': '1.0.0',
        'status': 'online'
    })

@app.route('/orders', methods=['GET'])
def listar_pedidos():
    user_id = request.args.get('user_id', type=int)
    
    if user_id:
        pedidos = [p for p in PEDIDOS if p['user_id'] == user_id]
        return jsonify({
            'success': True,
            'count': len(pedidos),
            'filter': {'user_id': user_id},
            'data': pedidos
        })
    else:
        return jsonify({
            'success': True,
            'count': len(PEDIDOS),
            'data': PEDIDOS
        })

@app.route('/orders/<int:order_id>', methods=['GET'])
def buscar_pedido(order_id):
    pedido = next((p for p in PEDIDOS if p['id'] == order_id), None)
    
    if pedido:
        return jsonify({
            'success': True,
            'data': pedido
        })
    else:
        return jsonify({
            'success': False,
            'error': 'Pedido não encontrado'
        }), 404

@app.route('/orders/user/<int:user_id>', methods=['GET'])
def pedidos_por_usuario(user_id):
    pedidos = [p for p in PEDIDOS if p['user_id'] == user_id]
    
    return jsonify({
        'success': True,
        'count': len(pedidos),
        'user_id': user_id,
        'data': pedidos
    })

@app.route('/health', methods=['GET'])
def verificar_saude():
    return jsonify({
        'status': 'healthy',
        'service': 'orders-service',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Orders Service iniciando na porta 3002...")
    app.run(host='0.0.0.0', port=3002, debug=True)

