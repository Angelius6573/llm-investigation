try:
    hours: int = int(input('Ingrese el número de horas: '))
except:
    hours = -1

try:
    rate: float = float(input('Ingrese el ratio por horas: '))
except:
    rate = -1

if hours > 40:
    extra: int = hours - 40
    hours = 40
    r_new: float = rate * 1.5
    pay: float = (hours * rate) + (extra * r_new)
else:
    pay = hours * rate

print(pay)
