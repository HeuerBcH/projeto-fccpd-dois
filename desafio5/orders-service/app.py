from flask import Flask, jsonify, request
from datetime import datetime, timedelta

app = Flask(__name__)

PEDIDOS = [
    {
        "id": 1,
        "user_id": 1,
        "produto": "Notebook Dell",
        "quantidade": 1,
        "valor_total": 3500.00,
        "status": "entregue",
        "data_pedido": "2024-01-10T10:00:00",
        "data_entrega": "2024-01-15T14:30:00"
    },
    {
        "id": 2,
        "user_id": 1,
        "produto": "Mouse Logitech",
        "quantidade": 2,
        "valor_total": 150.00,
        "status": "em_transito",
        "data_pedido": "2024-01-20T09:15:00",
        "data_entrega": None
    },
    {
        "id": 3,
        "user_id": 2,
        "produto": "Teclado Mecânico",
        "quantidade": 1,
        "valor_total": 450.00,
        "status": "pendente",
        "data_pedido": "2024-01-25T16:45:00",
        "data_entrega": None
    },
    {
        "id": 4,
        "user_id": 3,
        "produto": "Monitor 27 polegadas",
        "quantidade": 1,
        "valor_total": 1200.00,
        "status": "entregue",
        "data_pedido": "2024-01-05T11:20:00",
        "data_entrega": "2024-01-12T10:00:00"
    },
    {
        "id": 5,
        "user_id": 2,
        "produto": "Webcam HD",
        "quantidade": 1,
        "valor_total": 280.00,
        "status": "entregue",
        "data_pedido": "2024-01-18T13:30:00",
        "data_entrega": "2024-01-22T15:00:00"
    }
]

@app.route('/')
def home():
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
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'orders-service',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("Orders Service iniciando na porta 3002...")
    app.run(host='0.0.0.0', port=3002, debug=True)

