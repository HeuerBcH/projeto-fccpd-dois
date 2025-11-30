from flask import Flask, jsonify, request
import psycopg2
import redis
import os
import json
from datetime import datetime

app = Flask(__name__)

HOST_POSTGRES = os.environ.get('DB_HOST', 'db')
NOME_DATABASE = os.environ.get('DB_NAME', 'desafio3db')
USUARIO_DB = os.environ.get('DB_USER', 'admin')
SENHA_DB = os.environ.get('DB_PASSWORD', 'senha123')
PORTA_POSTGRES = os.environ.get('DB_PORT', '5432')

ENDERECO_REDIS = os.environ.get('REDIS_HOST', 'cache')
PORTA_REDIS = int(os.environ.get('REDIS_PORT', '6379'))
TEMPO_CACHE = int(os.environ.get('REDIS_TTL', '60'))

redis_client = redis.Redis(host=ENDERECO_REDIS, port=PORTA_REDIS, decode_responses=True)

def obter_conexao_bd():
    try:
        conn = psycopg2.connect(
            host=HOST_POSTGRES,
            database=NOME_DATABASE,
            user=USUARIO_DB,
            password=SENHA_DB,
            port=PORTA_POSTGRES
        )
        return conn
    except Exception as e:
        print(f"Erro ao conectar ao banco: {e}")
        return None

def inicializar_bd():
    conn = obter_conexao_bd()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                    id SERIAL PRIMARY KEY,
                    nome VARCHAR(100) NOT NULL,
                    preco DECIMAL(10,2) NOT NULL,
                    estoque INTEGER DEFAULT 0,
                    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()
            
            cursor.execute("SELECT COUNT(*) FROM produtos")
            if cursor.fetchone()[0] == 0:
                cursor.execute("""
                    INSERT INTO produtos (nome, preco, estoque) VALUES
                    ('Headset Gamer', 450.00, 25),
                    ('Webcam Full HD', 380.00, 18),
                    ('Mousepad RGB', 95.00, 42),
                    ('Cadeira Gamer', 1200.00, 8)
                """)
                conn.commit()
            
            cursor.close()
            conn.close()
            print("Banco de dados inicializado com sucesso!")
        except Exception as e:
            print(f"Erro ao inicializar banco: {e}")

@app.route('/')
def inicio():
    return jsonify({
        'nome_api': 'Sistema de Gerenciamento de Produtos',
        'versao': '2.1.0',
        'status_servico': 'ativo',
        'horario_consulta': datetime.now().isoformat(),
        'rotas_disponiveis': {
            '/produtos': 'GET - Retorna catalogo completo',
            '/produtos/<id>': 'GET - Consulta produto especifico',
            '/produtos': 'POST - Adiciona novo item ao catalogo',
            '/health': 'GET - Verifica status dos servicos'
        }
    })

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    cache_key = 'produtos:all'
    
    try:
        cached = redis_client.get(cache_key)
        if cached:
            print("[CACHE] Dados recuperados do Redis - resposta otimizada")
            return jsonify({
                'origem_dados': 'cache_redis',
                'dados': json.loads(cached)
            })
    except Exception as e:
        print(f"[AVISO] Falha ao acessar cache Redis: {e}")
    
    conn = obter_conexao_bd()
    if not conn:
        return jsonify({'error': 'Erro ao conectar ao banco de dados'}), 500
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, preco, estoque, criado_em FROM produtos ORDER BY id")
        produtos = cursor.fetchall()
        
        resultado = [
            {
                'id': p[0],
                'nome': p[1],
                'preco': float(p[2]),
                'estoque': p[3],
                'criado_em': p[4].isoformat() if p[4] else None
            }
            for p in produtos
        ]
        
        try:
            redis_client.setex(cache_key, TEMPO_CACHE, json.dumps(resultado))
            print("[CACHE] Dados salvos no Redis para consultas futuras")
        except Exception as e:
            print(f"[ERRO] Impossivel salvar no cache: {e}")
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'origem_dados': 'banco_postgresql',
            'dados': resultado
        })
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 500

@app.route('/produtos/<int:produto_id>', methods=['GET'])
def buscar_produto(produto_id):
    cache_key = f'produtos:{produto_id}'
    
    try:
        cached = redis_client.get(cache_key)
        if cached:
            print(f"✓ Produto {produto_id} retornado do cache Redis")
            return jsonify({
                'source': 'cache',
                'data': json.loads(cached)
            })
    except Exception as e:
        print(f"Erro ao acessar cache: {e}")
    
    conn = obter_conexao_bd()
    if not conn:
        return jsonify({'error': 'Erro ao conectar ao banco de dados'}), 500
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, preco, estoque, criado_em FROM produtos WHERE id = %s", (produto_id,))
        produto = cursor.fetchone()
        
        if not produto:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Produto não encontrado'}), 404
        
        resultado = {
            'id': produto[0],
            'nome': produto[1],
            'preco': float(produto[2]),
            'estoque': produto[3],
            'criado_em': produto[4].isoformat() if produto[4] else None
        }
        
        try:
            redis_client.setex(cache_key, TEMPO_CACHE, json.dumps(resultado))
            print(f"✓ Produto {produto_id} armazenado no cache Redis")
        except Exception as e:
            print(f"Erro ao armazenar no cache: {e}")
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'source': 'database',
            'data': resultado
        })
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 500

@app.route('/produtos', methods=['POST'])
def criar_produto():
    data = request.get_json()
    
    if not data or not data.get('nome') or not data.get('preco'):
        return jsonify({'error': 'Nome e preço são obrigatórios'}), 400
    
    conn = obter_conexao_bd()
    if not conn:
        return jsonify({'error': 'Erro ao conectar ao banco de dados'}), 500
    
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO produtos (nome, preco, estoque) VALUES (%s, %s, %s) RETURNING id, nome, preco, estoque, criado_em",
            (data['nome'], data['preco'], data.get('estoque', 0))
        )
        produto = cursor.fetchone()
        conn.commit()
        
        resultado = {
            'id': produto[0],
            'nome': produto[1],
            'preco': float(produto[2]),
            'estoque': produto[3],
            'criado_em': produto[4].isoformat() if produto[4] else None
        }
        
        try:
            redis_client.delete('produtos:all')
            print("✓ Cache invalidado após criação de produto")
        except Exception as e:
            print(f"Erro ao invalidar cache: {e}")
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'message': 'Produto criado com sucesso',
            'data': resultado
        }), 201
    except Exception as e:
        conn.rollback()
        conn.close()
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def verificar_saude():
    status = {
        'web': 'ok',
        'database': 'unknown',
        'cache': 'unknown'
    }
    
    conn = obter_conexao_bd()
    if conn:
        status['database'] = 'ok'
        conn.close()
    else:
        status['database'] = 'error'
    
    try:
        redis_client.ping()
        status['cache'] = 'ok'
    except:
        status['cache'] = 'error'
    
    return jsonify(status)

if __name__ == '__main__':
    print("Aguardando serviços estarem prontos...")
    import time
    time.sleep(5)
    
    inicializar_bd()
    print("Servidor iniciando na porta 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)

