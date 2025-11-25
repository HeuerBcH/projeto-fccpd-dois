from flask import Flask, jsonify
import datetime
import os

app = Flask(__name__)

@app.route('/')
def hello():
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return jsonify({
        'message': 'Olá! Servidor Flask rodando na rede Docker',
        'timestamp': timestamp,
        'hostname': os.environ.get('HOSTNAME', 'unknown')
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

