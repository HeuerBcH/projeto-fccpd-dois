from flask import Flask, jsonify
import datetime
import os

app = Flask(__name__)

@app.route('/')
def ola():
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return jsonify({
        'mensagem': 'Servidor HTTP ativo e respondendo requisições',
        'horario_resposta': timestamp,
        'identificador_container': os.environ.get('HOSTNAME', 'desconhecido'),
        'status_conexao': 'estabelecida'
    })

@app.route('/health')
def verificar_saude():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

