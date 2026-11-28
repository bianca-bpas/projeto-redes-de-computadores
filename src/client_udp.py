import json
import socket
import time
from pathlib import Path

inicio_total = time.perf_counter()
medicoes = []
res = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
res.bind(("172.20.0.6",10004))
msg_res = "res server-udp.com"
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

udp = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
udp.bind(("172.20.0.6",10004))

for comando in ("ADD 7 8", "MOD 40 7", "SQRT 9"):
    inicio_operacao = time.perf_counter()
    udp.sendto(comando.encode("utf-8"),addr)
    data, _ = udp.recvfrom(1024)
    resp = data.decode("utf-8")
    tempo_operacao = time.perf_counter() - inicio_operacao
    print(resp)
    medicao = {
        "protocol": "udp",
        "measurement": "round_trip",
        "operation": comando.split()[0],
        "elapsed_seconds": tempo_operacao,
    }
    medicoes.append(medicao)
    print(json.dumps(medicao))

udp.close()
medicao_total = {
    "protocol": "udp",
    "measurement": "total_execution",
    "elapsed_seconds": time.perf_counter() - inicio_total,
}
medicoes.append(medicao_total)
print(json.dumps(medicao_total))

Path("/results").mkdir(parents=True, exist_ok=True)
with open("/results/udp.json", "w", encoding="utf-8") as arquivo:
    json.dump({"protocol": "udp", "results": medicoes}, arquivo, indent=2)
