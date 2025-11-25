#!/bin/bash

SERVER_HOST=${SERVER_HOST:-server}
SERVER_PORT=${SERVER_PORT:-8080}
INTERVAL=${INTERVAL:-5}

echo "=== Cliente iniciado ==="
echo "Fazendo requisições para http://${SERVER_HOST}:${SERVER_PORT}"
echo "Intervalo: ${INTERVAL} segundos"
echo ""

while true; do
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Fazendo requisição..."
    
    response=$(curl -s -w "\nHTTP_CODE:%{http_code}" http://${SERVER_HOST}:${SERVER_PORT}/)
    http_code=$(echo "$response" | grep "HTTP_CODE" | cut -d: -f2)
    body=$(echo "$response" | sed '/HTTP_CODE/d')
    
    if [ "$http_code" = "200" ]; then
        echo "✓ Resposta recebida (HTTP $http_code):"
        echo "$body"
    else
        echo "✗ Erro: HTTP $http_code"
    fi
    
    echo "---"
    sleep ${INTERVAL}
done

