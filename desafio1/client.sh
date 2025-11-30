SERVER_HOST=${SERVER_HOST:-server}
SERVER_PORT=${SERVER_PORT:-8080}
INTERVAL=${INTERVAL:-5}

echo "=== Cliente iniciado ==="
echo "Fazendo requisições para http://${SERVER_HOST}:${SERVER_PORT}"
echo "Intervalo: ${INTERVAL} segundos"
echo ""

#!/bin/bash

while true
do
    echo "[ $(date '+%Y-%m-%d %H:%M:%S') ] Enviando requisição..."

    resposta=$(curl -s -i http://$SERVER_HOST:$SERVER_PORT/)
    codigo=$(echo "$resposta" | head -n 1 | awk '{print $2}')
    corpo=$(echo "$resposta" | sed '1,/^\r$/d')

    [ "$codigo" = "200" ] \
        && echo "OK (HTTP $codigo)" && echo "$corpo" \
        || echo "Erro (HTTP $codigo)"

    echo "-----------------------------"
    sleep $INTERVAL
done


