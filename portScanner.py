import socket

ip = input("Ingrese la dirección IP  a escannear: ")

for puerto in range (1,65535):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    resultado = sock.connect_ex((ip, puerto))

    if resultado == 0:
        print("Puerto avierto: " + str(puerto))
        sock.close()
    else:
        print("Escaneo cerrado: " + str(puerto))

