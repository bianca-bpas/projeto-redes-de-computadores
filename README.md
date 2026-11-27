# projeto-redes-de-computadores

comandos:

#subir os containers recriando as imagens(precisa de --build caso o código tenha mudado)
docker compose up -d --build

#ver os prints de debug
docker compose logs

docker compose down

Os clientes TCP e UDP salvam as medições em `results/tcp.json` e
`results/udp.json`, respectivamente, além de exibi-las nos logs. A pasta `results/` é criada junto com o projeto, e os arquivos são gerados ao executaros clientes com sucesso. Os arquivos
contêm o tempo de ida e volta de cada operação (`round_trip`) e o tempo total de execução do cliente (`total_execution`), em segundos. Para consultar:

```sh
docker compose logs client-tcp client-udp
```