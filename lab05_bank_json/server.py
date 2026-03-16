import socket
import json

class BankServer:
    def __init__(self):
        self.balance = 1000  # начальный баланс
        
    def handle_request(self, request):
        action = request.get("action")
        
        if action == "balance":
            return {"ok": True, "balance": self.balance}
        elif action == "deposit":
            amount = request.get("amount", 0)
            if amount > 0:
                self.balance += amount
                return {"ok": True, "balance": self.balance}
            else:
                return {"ok": False, "error": "Invalid amount"}
        elif action == "withdraw":
            amount = request.get("amount", 0)
            if 0 < amount <= self.balance:
                self.balance -= amount
                return {"ok": True, "balance": self.balance}
            else:
                return {"ok": False, "error": "Insufficient funds"}
        else:
            return {"ok": False, "error": "Unknown action"}

# Создаем экземпляр сервера
bank = BankServer()

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9092))
sock.listen(5)
print("Bank server listening on port 9092")

while True:
    conn, addr = sock.accept()
    print(f"Client connected from {addr}")
    data = conn.recv(1024).decode()
    
    try:
        request = json.loads(data)
        response = bank.handle_request(request)
    except json.JSONDecodeError:
        response = {"ok": False, "error": "Invalid JSON"}
    except Exception as e:
        response = {"ok": False, "error": str(e)}
    
    conn.send(json.dumps(response).encode())
    conn.close()
    print(f"Response sent, balance: {bank.balance}")
