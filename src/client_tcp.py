import json
import socket
import time
from pathlib import Path

inicio_total = time.perf_counter()
medicoes = []
res = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
res.bind(("172.20.0.5",10003))
msg_res = "res server-tcp.com"
res.sendto(msg_res.encode('utf-8'),("172.20.0.2",10000))
data, _ = res.recvfrom(1024)

resp = data.decode('utf-8')
res.close()

if resp == "NOT FOUND":
    print("Servico nao encontrado")
    raise SystemExit(1)
if resp == "INVALID INPUT":
    print(resp)
    raise SystemExit(1)

resp = resp.split()
addr = (resp[0],int(resp[1]))

print(addr)

tcp = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
tcp.bind(("172.20.0.5",10003))
tcp.connect(addr)

with tcp:
    buffer = ""
    respostas = 0
    for comando in ("ADD 7 8", "MOD 40 7", "SQRT 9"):
        inicio_operacao = time.perf_counter()
        tcp.sendall((comando + "\n").encode("utf-8"))

        while "\n" not in buffer:
            data = tcp.recv(1024)
            if not data:
                print("Conexao encerrada antes de receber todas as respostas")
                break
            buffer += data.decode("utf-8")
        if "\n" not in buffer:
            break
        resposta, buffer = buffer.split("\n", 1)
        tempo_operacao = time.perf_counter() - inicio_operacao
        print(resposta)
        respostas += 1
        medicao = {
            "protocol": "tcp",
            "measurement": "round_trip",
            "operation": comando.split()[0],
            "elapsed_seconds": tempo_operacao,
        }
        medicoes.append(medicao)
        print(json.dumps(medicao))

if respostas != 3:
    print(f"Respostas incompletas: recebidas {respostas} de 3")
    raise SystemExit(1)

medicao_total = {
    "protocol": "tcp",
    "measurement": "total_execution",
    "elapsed_seconds": time.perf_counter() - inicio_total,
}
medicoes.append(medicao_total)
print(json.dumps(medicao_total))

Path("/results").mkdir(parents=True, exist_ok=True)
with open("/results/tcp.json", "w", encoding="utf-8") as arquivo:
    json.dump({"protocol": "tcp", "results": medicoes}, arquivo, indent=2)
