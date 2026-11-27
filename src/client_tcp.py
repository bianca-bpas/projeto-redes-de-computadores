import socket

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

tcp.sendall(("ADD 7 8\n").encode("utf-8"))
tcp.sendall(("MOD 40 7\n").encode("utf-8"))
tcp.sendall(("SQRT 9\n").encode("utf-8"))

with tcp:
    buffer = ""
    respostas = 0
    while respostas < 3:
        data = tcp.recv(1024)
        if not data:
            print("Conexao encerrada antes de receber todas as respostas")
            break
        payload = data.decode('utf-8')
        buffer += payload
        while "\n" in buffer:
            msg, buffer = buffer.split("\n",1)
            print(msg)
            respostas += 1
