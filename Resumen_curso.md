# Palabras reservadas
En python, hay palabras que no se pueden usar, porque están contenidas en el propio lenguaje, estas palabras no pueden ser utilizadas para nombrar variables ni identificadores

| False  | await    | else   | import   | pass   |
| ------ | -------- | ------ | -------- | ------ |
| None   | break    | except | in       | raise  |
| True   | class    | finaly | is       | return |
| and    | continue | for    | lambda   | try    |
| as     | def      | from   | nonlocal | while  |
| assert | del      | global | not      | with   |
| async  | elif     | if     | or       | yield  |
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
- Malas variables: 23spam   \#sign    var.12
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

# Bloques condicionales
## if
El `if` es una palabra reservada, la declaración `if` se conforma como un sistema de preguntas que analizan una serie de condiciones dadas, si se cumplen, procede a ejecutar el código que esta dentro de la declaración.
```python
x = 5
if x < 10:
	print('smaller')   # Este bloque se ejecuta porque x es menor que 10
if x > 20:
	print('bigger')    # Este bloque no se ejecuta porque x no es mayor que 20
print('Fin')
```
## Operadores de comparación
Nuevamente, debido a que Python es un lenguaje relativamente viejo, cuando se creo se tenían pocos símbolos de comparación, por lo que se usan los clásicos de comparación matemática pero extrapolados a la matemática discreta del álgebra de Bool, de esta disciplina nacen las expresiones booleanas, responden a preguntas de sí o no proporcionando control de flujo en el programa. Las expresiones booleanas usan operaciones de comparación que evalúan `True`/`False` o `Yes`/`No`.

| Python | Significado       |
| ------ | ----------------- |
| <      | Menor que         |
| <=     | Menor o igual que |
| ==     | Igual que         |
| >=     | Mayor o igual que |
| >      | Mayor que         |
| !=     | No igual que      |
> Recuerda que '=' se usa para asignar

## Las vías de trabajo
Evidentemente, dentro de los bloques condicionales se pueden agregar diversas operaciones e incluso otros bloques de comparación.
```python
x = 5
if x == 5:
	print('Igual que cinco')
if x > 4:
	print('Mayor que cuatro')
if x < 6:
	print('Menor que seis')
if x >= 5:
	print('Mayor o igual que cinco')
if x <= 5:
	print('Menor o igual que cinco')
if x == 5:
	if x > 3:
		if x < 6:
			print('Tres ifs iterados')
		print('Se pueden poner')
		print('Múltiples operaciones')
		print('Dentro del bloque')
		print('Condicional')
```
Algo importante que hay que mencionar es la indentación, en Python, se requiere dejar cierta sangría para indicar al programa que bloque de código pertenece a cada `scope` (ámbito)

## Decisión para 2 caminos
En ocasiones vamos a requerir que nuestro programa utilice la lógica de los `if` para expresar si una condición es verdadera o falsa, esto se puede considerar como una secuencia de rutas o decisiones en las que, si ocurre A, no ocurre B.
Para lograr esto, recurrimos al uso de la palabra reservada `else`, tiene exactamente el mismo comportamiento de indentación que el `if`, pero es su contra parte, por ejemplo:
```python
x = 4

if x > 2:
	print('Bigger')
else:
	print('Smaller')
# En esta situación, 'x' se evalua por el if, se determina que es mayor e imprime Bigger y automáticamente salta a imprimir Done, no tiene que analizar su vía 'else', si x fuese 1, evaluaría el if y automáticamente saltaría al else sin necesidad de considerar otro if.
print('Done')
```

## Decisión multi-caminos
Cuando necesitamos analizar múltiples caminos y no queremos apilar múltiples `if` podemos usar la palabra reservada `elif`, es literalmente un camino secundario para el `if` original que se usa antes de llegar al `else`, este bloque condicional puede ser apilado generando múltiples caminos mutuamente excluyentes entre sí. Al ser mutuamente excluyentes implica que en cuanto el programa encuentre el primer caso coincidente desechará todos los posibles caminos siguientes, así que es responsabilidad del programador verificar que los casos van en una ruta secuencial.
```python
if x < 2:
	print('small')
elif x < 10:
	print('medium')
elif x < 20:
	print('large')
else:
	print('extreme large')
```

## Estructura del Try / Except
Como programadores debemos velar porque nuestro código "no explote", el código puede explotar por múltiples razones, un `int` en el espacio de un `float`, un dato faltante en una casilla obligatoria, los programadores han podido llegar a la conclusión de que se puede blindar al programa en ciertos errores predecibles, para eso, se usa el `try/except`, es una estructura que analiza el código original en el `try`, si funciona sin problemas se salta el `except`, pero sino, el `except` deberá tener la estructura necesaria para volver a solicitar la información requerida o relanzar el caso sin terminar la ejecución de forma abrupta.
```python
astr = 'Hello Bob'
try:
	istr = int(astr)
except:
	istr = -1
	# En este caso falla el try porque no se puede convertir a int un string sin números
	
print('First', istr)        # First -1

astr = '123'
try:
	istr = int(astr)
	# En este caso el try si funciona porque el string original son solo caracteres de números que si pueden ser transformados en un entero
except:
	istr = -1
	
print('Second', istr)       # Second 123
```

# Funciones
Las funciones en Python y en general, las funciones en programación sirven porque a los programadores nos da pereza escribir cinco líneas de código y tiempo después escribir esas mismas cinco líneas nuevamente, la idea de las funciones es la capacidad de reutilizar código, de crear una instancia una vez y poder llamarla en otro contexto y que aún así tenga el mismo tipo de comportamiento.
Al momento de declarar una función, el programa almacena este código en memoria, para que en cada momento que es invocada nuevamente el programa "recuerda" el código y reproduce su contenido.
Existen dos tipos generales de funciones, las `built-in functions` y las funciones que nosotros mismos definimos. Las `built-in functions` son funciones como `print()`, `input()`, `type()`, `float()`, `int()`, etc., son funciones que los desarrolladores de Python han diseñado y en cierta medida pueden ser consideradas nuevas palabras reservadas.

## Crear nuestras propias funciones
Para definir una función usamos la palabra reservada `def`, el nombre que le queramos poner, paréntesis y opcionalmente, uno o más parámetros dentro de los paréntesis, para invocarla simplemente debemos escribir el nombre de la función junto a dos paréntesis, si se definieron argumentos deben ser incorporados junto a la función. Dentro de la función debe haber un bloque de indentación. El código de la función esencialmente no se ejecuta hasta que se solicita con su invocación.

### Definiciones y usos
Una vez que la función a sido definida, puede ser invocada todas las veces que sea necesaria, esto se marca en el patrón de guardar y rehusar. 

### Argumentos
Un argumento es un valor que pasa a la función y sirve como un `input` que puede ser llamado dentro de la función.
Usamos argumentos directamente para modificar el comportamiento de la función, dada la generalidad, se pueden ingresar diferentes tipos de argumentos para obtener diferentes resultados.
Los argumentos van dentro de los paréntesis de la función.

```python
def greet(lang):
  if lang == 'es':
    print('Hola')
  elif lang == 'fr':
    print('Bonjour')
  else:
    print('Hello')

greet('en')         # Hello
greet('es')         # Hola
greet('fr')         # Bonjour
```

## Return Values - Retorno de las funciones
En este caso plantearemos funciones que devuelven un valor, para indicar esto se usa la palabra reservada `return`. Se considera que una función es `fruitful` si produce un resultado o retorna un valor, inmediatamente cuando la función llega al retorno finaliza su ejecución y devuelve el flujo al punto de su invocación original con el resultado de la función.
```python
def greet(lang):
  if lang == 'es':
    return "Hola"
  elif lang == 'fr':
    return "Bonjour"
  else:
    return "Hello"

print(greet('en'), 'Bob')         # Hello Bob
print(greet('es'), 'Alice')       # Hola Alice
print(greet('fr'), 'Sam')         # Bonjour Sam
```

## Múltiples parámetros
Se pueden definir funciones con más de un parámetro, esto solo implica poner más argumentos durante la invocación.
```python
def add_two(a, b):
	added = a + b
	return added
	
x = add_two(4, 3):
print(x)                      # 7
```

## Cero retornos
A una función con cero retornos, también conocida como `non-fruitful` se le asigna un tipo de retorno `Void` para indicar que la función no devuelve nada, hace su operación dentro de su ámbito y devuelve el flujo sin alterar la secuencia de pasos previa

# Bucles e iteraciones
## Bucle `while`
El bucle más sencillo de entender en el caso de Python es el `while` traducido al español como "mientras", es una estructura de control que realiza iteraciones mientras una condición sea verdadera, esto en realidad puede ser peligroso, porque puede generar los llamados bucles infinitos, son segmentos de código que iteran múltiples veces porque no existe una condición de salida para los bucles `while`

Ejemplo de código `while` saludable:
```python
n = 5
while n > 0:
	print(n)            # 5\n 4\n 3\n 2\n 1\n
	n = n - 1
print('Blastoff')       # Blastoff
print(n)                # 0
```
Ejemplo de código `while` con bucle infinito
```python
n = 5
while n > 0:
	print('Lather')
	print('Rinse')      # No tiene una condición de salida
print('Dry off')
```
Ejemplo de código donde el `while` nunca se ejecuta
```python
n = 0
while n > 0:            # Dado a que no es '>=', nunca se entra en el bucle
	print('Lather')
	print('Rinse')
print('Dry off')
```

### ¿Cómo romper los bucles `while`?
Para finalizar la ejecución de los bucles `while` en ciertas condiciones predefinidas, podemos utilizar la palabra reservada `break` que finaliza la iteración y mueve el flujo de trabajo al siguiente bloque de código.
Dado el siguiente ejemplo, el bucle puede iterar indefinidamente gracias a la palabra reservada `True` que siempre es verdadero, hasta que el usuario ingrese 'done':
```python
while True:
	line = input('> ')
	if line == 'done':
		break
	else:
		print(line)
print('Done!')
```

### ¿Cómo reiniciar el bucle `while`?
Si lo que queremos lograr es el efecto contrario y no queremos romper el ciclo, sino continuar la operación dentro del bucle, podemos usar la palabra reservada `continue`, esto le permite al código empezar desde la primera línea del segmento `while`, sin tener que romper el flujo de trabajo, un ejemplo de uso sería:
```python
while True:
	line = raw_input('> ')
	if line[0] == '#':
		continue
	if line == 'done':
		break
	else:
		print(line)
print('Done!')
```
> Si usuario escribe '# Ignora esto', al reconocer el '#' automáticamente cierra el flujo y regresa al punto de solicitud de información por el `raw_input` que es la primera línea del flujo de trabajo del `while`

### Bucles indefinidos
Los bucles indefinidos son llamados así porque continúan hasta que una condición lógica se vuelve falsa, en la mayoría de bucles es fácil identificar si tienen final, pero hay momentos en los que no.

## Bucles definidos
Comúnmente nos encontramos con una serie o lista de items o filas de un archivos, todos efectivamente con una marca finita de casos, por lo que, podemos escribir un bucle con Python para que corra en cada uno de los casos hasta el último usando el constructo y palabra reservada `for`, este bucle es llamado 'definido' porque tiene definido un número exacto de veces para ejecutar.
Un bucle `for` simple:
```python
for i in [5, 4, 3, 2, 1]:
	print(i)
print('Blastoff')
```
En este caso, '`i`' actúa como una variable desechable que se actualiza con el valor de cada posición del arreglo asignado por la palabra reservada '`in`' que efectivamente actúa como un asignador uno a uno.

Un bucle `for` no funciona únicamente con números, también funciona con `strings`:
```python
friends = ['Bob', 'Alice', 'Sam']
for friend in friends:
	print("Happy New Year", friend)
print("Done!")
```

Lo que podemos notar es que el asignador asignar de forma secuencial los datos, dando una forma ordenada, el código del bloque `for` se ejecuta para cada elemento del asignador y todos los elementos son evaluados uno a uno siguiendo la secuencia.

### Los operadores `is` e `is not` en bucles `for`
Estos operadores se utilizan en operaciones lógicas, implican "is the same as", es decir, "si algo es igual a otra cosa, haz esto", es similar a la operación de comparación, pero es más fuerte y específica
```python
smallest = None
print('Before')
for value in [3, 41, 12, 9, 74, 15]:
	if smallest is None:
		smallest = value
	elif value < smallest:
		smallest = value
	print(smallest, value)

print('After', smallest)
```