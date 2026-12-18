"""Consulta ambos protocolos sin iniciar sesión."""
import socket, sys, json
host = sys.argv[1] if len(sys.argv)>1 else '127.0.0.1'
with socket.create_connection((host,25565),5) as s:
    packet = b'\x00\xff\xff\xff\xff\x0f\x09localhost\x63\xdd\x01'
    s.sendall(bytes([len(packet)])+packet+b'\x01\x00')
    stream = s.makefile('rb')
    def varint():
        value = 0
        for shift in range(0,35,7):
            byte = stream.read(1)[0]
            value |= (byte & 127)<<shift
            if byte < 128:
                return value
        raise ValueError('VarInt inválido')
    varint()
    assert varint()==0
    print('Java',json.loads(stream.read(varint()))['version'])

from http.client import HTTPConnection
conn = HTTPConnection(host, 19132, timeout=5)
try:
    conn.request("GET", "/v1/join")
    response = conn.getresponse()
    if response.status != 200:
        raise RuntimeError(f"Bedrock respondió HTTP {response.status}")
    info = json.load(response)
    print("Bedrock, señalización TCP activa", info["version"], info["name"])
finally:
    conn.close()
