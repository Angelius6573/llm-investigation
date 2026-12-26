# Palabras reservadas
En python, hay palabras que no se pueden usar, porque están contenidas en el propio lenguaje, estas palabras no pueden ser utilizadas para nombrar variables ni identificadores
- False     - await       - else        - import        - pass
- None      - break       - except      - in            - raise
- True      - class       - finally     - is            - return
- and       - continue    - for         - lambda        - try
- as        - def         - from        - nonlocal      - while
- assert    - del         - global      - not           - with
- async     - elif        - if          - or            - yield

# Constantes
Ciertos valores son llamados "constantes" porque su valor no cambia con respecto al tiempo, pueden ser números, letras o cadenas de texto
- Los números son lo que esperas
- Y las cadenas de texto usan (') o (") para ser identificados

# Variables
Una variable es un 'alias' o nombre alojado en memoria que los programadores usan para almacenar información y para posteriormente modificarlo, el programador puede elegir el nombre de la variable siempre y cuando no sea una palabra reservada, así como puede cambiar u ordenar el cambio del valor de las variables.

## Reglas para nombrar variables
- Se pueden empezar con letras o guiones bajos (_).
- Pueden incluir letras, números y guiones bajos.
- Es case sensitive, es decir, las letras minúsculas y las letras mayúsculas se consideran distintas por lo que "Valor != valor".

Casos de variables:
- Buenas variables: spam    eggs     spam23     _speed
- Malas variables: 23spam   #sign    var.12
- Diferentes entre si: spam     Spam     SPAM

## Asignación de variables
Para asignar un valor a una variable utilizamos el símbolo igual (=).
La "assignment statements" (sentencia de asignación) consiste en una expresión de tres partes, en la parte izquierda va la variable a la que queremos asignar el valor, en el centro el símbolo igual y en la derecha el valor a asignar.
```python
x = 3.9 * x * (1 - x)
```

# Expresiones
## Expresiones númericas
Dado a que python es un lenguaje ya bastante viejo, en aquel entonces cuando se creo no teníamos en el teclado todos eso símbolos "fancy" de la jerga matemática, por lo que, como base, se tienen las operaciones matemáticas básicas
- Suma: +
- Resta: -
- Multiplicación: *
- División: /
- Potencia: **
- Módulo: %
```python
xx = 2
xx = xx + 2
print(xx)      # 4

yy = 440 * 12
print(yy)      # 5280

zz = yy / 1000
print(zz)      # 5.28

jj = 23
kk = jj % 5    # 23 / 5 = 4 -> Resto 3
print(kk)      # 3

print(4 ** 3)  # 64
```

## Orden de precendencia
Cuando nosotros solicitamos que python realice una operación, este sabe como debe realizarse esta operación, a esto se le llama "orden de precendencia". Hay operaciones que deben hacerse antes que otras, nosotros establecemos la jerarquía de operaciones y se la derivamos a python.
### Reglas de precendencia
De la regla con más precendencia a la regla con menos precendencia:
- Paréntesis
- Potencia
- Multiplicación, división y módulo
- Suma y resta
- De izquierda a derecha
Si hacemos `x = 1 + 2 ** 3 / 4 * 5` y lo imprimimos obtendremos un valor de `11.0`, esto se debe a que primero se realiza el `2 ** 3`, `8`, luego la división `8 / 4`, `2`, luego la Multiplicación `2 * 5`, `10` y finalmente se realiza la suma `1 + 10` para dar un valor de `11`.

## Tipos de datos
En Python, las variables, literales y constantes tienen un tipo de valor asignado, Python puede determinar la diferencia entre un número entero y una cadena de texto, así como sabe diferenciar que operación se ha solicitado en función del tipo de dato, si se recibe un `+` para enteros, se hace una suma, pero si era para una cadena de texto realiza una concatenación.
```python
ddd = 1 + 4
print(ddd)        # 5

eee = 'Hello ' + 'there'
print(eee)        # Hello there
```
Python sabe en todo momento que "tipo" es todo, hay que establecer que ciertas operaciones están prohíbidas, por ejemplo, no puedes sumarle 1 a una cadena de texto. Si tienes dudas de que tipo de dato tiene alguna parte del código se puede usar la función nativa `type()`.
```python
eee = 'Hello ' + 'there'
eee = eee + 1
"""
  Traceback (most recent call last):
  File "main.py", line 2, in <module>
    eee = eee + 1
          ~~~~^~~
  TypeError: can only concatenate str (not "int") to str
"""
type(eee)         # <class'str'>
type('hello')     # <class'str'>
type(1)           # <class'int'>
```

### Tipos de números
Los números se dividen en dos grandes grupos, los "enteros" y los "números de punto flotante", los primeros sirven para representar a los números naturales (ℕ) y los números de punto flotante almacenan números decimales, útiles para los números fraccionarios e irracionales. Existen otros tipos de números, pero esencialmente son variaciones de estos dos.

Además, puedes convertir estos tipos de números entre sí usando las funciones `int()` y `float()` para números de punto flotante y enteros respectivamente. También esta la conversión implícita donde sí, por ejemplo se suma un `float` con un `int`, la suma resultante será un número de tipo `float`.

```python
print(float(99) + 100)        # 199.0
i = 42
type(i)                       # <class 'int'>
f = float(i)
print(f)                      # 42.0
type(f)                       # <class 'float'>
```

## División entera en python 3
La división entera en python 3 siempre produce números de punto flotante.
```python
print(10 / 2)                 # 5.0
```
En python 2 la división entera siempre devolvía números enteros, aunque tuviera que truncar el resultado, en la versión 3 se dispone de un comportamiento más cercano a una calculadora convencional, no obstante, existe la verdadera división entera, vista como dos barras diagonales (`//`) que dispone del mismo comportamiento de truncamiento visto en Python 2.

## Conversión de strings (cadenas de texto) a números
En Python puedes usar las funciones `int()` y `float()` para convertir `strings` en números siempre y cuando, el `string` este compuesto únicamente por caracteres de tipo número, de lo contrario obtendrás un error.
```python
sval = '123'
type(sval)          # <class 'str'>
print(sval + 1)
"""
  traceback (most recent call last):
  file "main.py", line 3, in <module>
    print(sval + 1)
          ~~~~~^~~
  typeerror: can only concatenate str (not "int") to str
"""
ival = int(sval)
type(ival)          # <class 'int'>
print(ival + 1)     # 124

nsv = 'hello bob'
niv = int(nsv)
"""
  Traceback (most recent call last):
  File "main.py", line 2, in <module>
    niv = int(nsv)
          ^^^^^^^^
  ValueError: invalid literal for int() with base 10: 'hello bob'
"""
```

# Entrada estándar
En Python, como en muchos otros lenguajes podemos solicitarle al programa que haga una pausa y espere al usuario para el ingreso de información, para esto se usa la "built-in function" `input()`, esta función, por defecto devuelve un `string`
```python
name = input('Who are you? ')
print('Welcome', name)
```
Usando las funciones `int()` o `float()` se puede convertir el `string` ingresado por `input()` en información aprovechable en función de lo que se requiera, o usar el `string` directamente, dependerá del propósito del programa.

# Comentarios en Python
En Python, así como en la mayoría de lenguajes, existen los 'comentarios', estos son fragmentos de texto que el programa ignora al momento de la ejecución y sirve principalmente para proporcionar contexto con respecto a que se esta programando.

En Python, se usan los `#` para los comentarios de una línea y un segmento de 6 comillas dobles para comentarios multilínea `""" {comentario de varias líneas} """`.
