import psycopg2
import os
import time
from datetime import datetime

HOST_BANCO = os.environ.get('DB_HOST', 'db')
NOME_BANCO = os.environ.get('DB_NAME', 'desafio2db')
USUARIO_BANCO = os.environ.get('DB_USER', 'root')
SENHA_BANCO = os.environ.get('DB_PASSWORD', 'root')
PORTA_BANCO = os.environ.get('DB_PORT', '5432')

def conectar_ao_banco():
    try:
        conn = psycopg2.connect(
            host=HOST_BANCO,
            database=NOME_BANCO,
            user=USUARIO_BANCO,
            password=SENHA_BANCO,
            port=PORTA_BANCO
        )
        return conn
    except psycopg2.Error as e:
        print(f"Erro ao conectar ao banco: {e}")
        return None

def ler_usuarios():
    conn = conectar_ao_banco()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, email, criado_em FROM usuarios ORDER BY id")
        usuarios = cursor.fetchall()
        
        print(f"\n{'='*60}")
        print(f"LEITURA DE DADOS - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}")
        print(f"Total de usuários: {len(usuarios)}\n")
        
        for usuario in usuarios:
            print(f"ID: {usuario[0]}")
            print(f"Nome: {usuario[1]}")
            print(f"Email: {usuario[2]}")
            print(f"Criado em: {usuario[3]}")
            print("-" * 60)
        
        cursor.close()
        conn.close()
    except psycopg2.Error as e:
        print(f"Erro ao ler dados: {e}")
        if conn:
            conn.close()

def ler_logs():
    conn = conectar_ao_banco()
    if conn is None:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT operacao, timestamp, detalhes FROM log_operacoes ORDER BY timestamp DESC LIMIT 5")
        logs = cursor.fetchall()
        
        print(f"\nÚltimas 5 operações:")
        for log in logs:
            print(f"  [{log[1]}] {log[0]}: {log[2]}")
        
        cursor.close()
        conn.close()
    except psycopg2.Error as e:
        print(f"Erro ao ler logs: {e}")
        if conn:
            conn.close()

if __name__ == '__main__':
    print("Aguardando conexão com o banco de dados...")
    time.sleep(2)
    
    for i in range(10):
        conn = conectar_ao_banco()
        if conn:
            conn.close()
            print("Conexão estabelecida!\n")
            break
        print(f"Tentativa {i+1}/10...")
        time.sleep(2)
    else:
        print("Não foi possível conectar ao banco de dados.")
        exit(1)
    
    ler_usuarios()
    ler_logs()
    print(f"\n{'='*60}\n")

