archivo_n: str = input("Ingrese el nombre de su archivo: ")

try:
    archivo_r = open(archivo_n)
except:
    print("El archivo que solicito no existe.")
    quit()

suma_t: float = 0
count: int = 0
for linea in archivo_r:
    if linea.startswith('X-DSPAM-Confidence:'):
        fpos = linea.find(': ')
        lpos = linea.find('\n', fpos)
        num = linea[fpos + 1: lpos]
        num = num.strip()
        num_f: float = float(num)
        suma_t = suma_t + num_f
        count = count + 1

promedio = suma_t / count

print('Average spam confidence:', promedio)
