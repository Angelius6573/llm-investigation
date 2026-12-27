try:
    hours: int = int(input('Ingrese el número de horas: '))
except:
    hours = -1

try:
    rate: float = float(input('Ingrese el ratio por horas: '))
except:
    rate = -1

def computepay(horas, tarifa) -> float:
    if horas > 40:
        horas_extra: int = horas - 40
        tarifa_extra: float = tarifa * 1.5
        horas = 40

        pay: float = (horas * tarifa) + (horas_extra * tarifa_extra)
        return pay
    else:
        pay = horas * tarifa
        return pay

print("Pay", computepay(hours, rate))
