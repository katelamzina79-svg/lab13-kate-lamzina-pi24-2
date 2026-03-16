import socket, pickle

sock = socket.socket()
sock.connect(('localhost', 9090))
data = {"name": "alice", "n": 42, "scores": [100, 95, 88]}
print("Sending:", data)
sock.send(pickle.dumps(data))
response = pickle.loads(sock.recv(4096))
print("Echo received:", response)
sock.close()
