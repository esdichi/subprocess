import subprocess

host = "10.255.255.1"  


comando = ["ping", "-n", "1", "-w", "1000", host]

try:
    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True
    )

    salida = resultado.stdout.lower()

    hay_ping = "ttl=" in salida

except Exception:
    hay_ping = False

print(hay_ping)

  


