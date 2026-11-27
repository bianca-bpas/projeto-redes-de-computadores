import socket
import threading
import ipaddress
from pathlib import Path

mapping = {}

s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.bind(("172.20.0.2", 10000))
print("Server DNS ativo")
Path("/tmp/ready").touch()

def app(data,addr):
    try:
        msg = data.decode('utf-8')
    except UnicodeDecodeError:
        s.sendto("INVALID INPUT".encode('utf-8'),addr)
        return

    op = msg.split()
    if not op:
        s.sendto("INVALID INPUT".encode('utf-8'),addr)
        return

    if op[0] == "reg" and len(op) == 4:
        name, ip, port = op[1:]
        try:
            ipaddress.IPv4Address(ip)
            port = int(port)
            if not 1 <= port <= 65535:
                raise ValueError
        except ValueError:
            s.sendto("INVALID INPUT".encode('utf-8'),addr)
            return

        mapping[name] = (ip,port)
        resp = "OK"
        s.sendto(resp.encode('utf-8'),addr)
        print(mapping)
    elif op[0] == "res" and len(op) == 2:
        name = op[1]
        if name not in mapping:
            resp = "NOT FOUND"
        else:
            ip, port = mapping[name]
            resp = f"{ip} {port}"
        s.sendto(resp.encode('utf-8'),addr)
    else:
        s.sendto("INVALID INPUT".encode('utf-8'),addr)

while True:
    data, addr = s.recvfrom(1024)
    thread = threading.Thread(target=app,args=(data,addr))
    thread.start()
