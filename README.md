# projeto-redes-de-computadores

Projeto de comunicação cliente-servidor via TCP e UDP, com um servidor de nomes para registro e resolução dos serviços. A aplicação é uma calculadora com as operações ADD, SUB, MUL, DIV, POW, MOD e SQRT.

## Pré-requisitos

Docker e Docker Compose.

## Execução

Na raiz do projeto, execute:

```sh
docker compose up -d --build
```

Para acompanhar os logs:

```sh
docker compose logs
```

Para consultar apenas os resultados dos clientes:

```sh
docker compose logs client-tcp client-udp
```

Para encerrar os containers:

```sh
docker compose down
```

## Medições

Os clientes TCP e UDP salvam os resultados em `results/tcp.json` e `results/udp.json`, respectivamente, além de exibi-los nos logs. Os valores são armazenados em segundos.

- `round_trip`: tempo entre o envio de uma operação e o recebimento da resposta.
- `total_execution`: tempo total da execução do cliente, incluindo a resolução do serviço e o estabelecimento da conexão no caso do TCP, mas sem a gravação do JSON.

Para realizar uma nova medição, encerre os containers com `docker compose down` e execute novamente `docker compose up -d --build`. Aguarde a conclusão dos clientes e salve os arquivos JSON antes de iniciar a próxima execução, pois eles são sobrescritos.
