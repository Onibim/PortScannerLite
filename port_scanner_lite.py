# PortScannerLite
# סקריפט בפייתון לסריקת פורטים בסיסית

import socket

# קלט מהמשתמש
host = input("הכנס כתובת IP או hostname: ")
start_port = int(input("פורט התחלתי: "))
end_port = int(input("פורט סופי: "))

print(f"סריקת פורטים ב-{host} מטווח {start_port}-{end_port}...")

open_ports = []

for port in range(start_port, end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    if result == 0:
        open_ports.append(port)
    sock.close()

if open_ports:
    print("פורטים פתוחים:")
    for port in open_ports:
        print(f"פורט {port} פתוח")
else:
    print("לא נמצאו פורטים פתוחים בטווח שנבחר.")
