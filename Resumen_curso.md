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

# `Strings` (Cadenas de texto)
Los `strings` son secuencias de caracteres, los cuales están contenidos por `''` o `""`, para los `strings`, la operación `+` realiza una concatenación. Cuando en un `string` hay números, esta secuencia sigue siendo un `string`, si únicamente hay números, este puede ser convertido a un número usando las funciones `int()` o `float()` según las necesidades de cada usuario.
```python
str1 = "Hello"
str2 = 'there'
bob = str1 + str2
print(bob)               # Hellothere
str3 = '123'
str4 = str3 + 1
"""
	Traceback (most recent call last): 
		File "main.py", line 2, in <module> 
			str2 = str1 + 1 
				   ~~~~~^~~ 
	TypeError: can only concatenate str (not "int") to str
"""
x = int(str3) + 1
print(x)                 # 124
```

## Lectura y conversión de `strings`
Python, al momento de recibir un `input`, trata a la información ingresada como un `string`, es tarea del programador formatear la información al formato deseado u operarlo como `string` si ese es el objetivo. Al recibir primordialmente `strings`, nos permite controlar y manejar situaciones que generan error por ingreso de datos incorrectos o inesperados. Si se utiliza el `raw_input` incluso los números serán tratados como `strings` en primera instancia. 
```python
name = input('Enter:')          # Enter:Chuck
print(name)                     # Chuck
apple = input('Enter:')         # Enter:100
x = apple - 10
"""
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    x = apple - 10
        ~~~~~~^~~~
TypeError: unsupported operand type(s) for -: 'str' and 'int'
"""
x = int(apple) - 10
print(x)                        # 90
```

## Uso de los `strings` en estructuras complejas
Si tienes un `string` de longitud `n`, puedes obtener cada carácter individual utilizando índices específicos dentro de corchetes, tratando al `string` como a un `array`. En Python, así como en muchos otros lenguajes, los arreglos empiezan a contar desde cero, por lo que, el elemento en la posición cero será el primera carácter del `string`. Como en cualquier `array`, el valor de los índices asociados a sus respectivas expresiones se puede calcular.
```python
"""
b a n a n a
0 1 2 3 4 5
"""

fruit = 'banana'
letter = fruit[1]
print(letter)               # a
x = 3
w = fruit[x - 1]            # w = fruit[3 - 1] -> fruit[2]
print(w)                    # n
```

### Solicitud de un elemento fuera del tamaño del `string`
Si solicitas una posición para un `string` cuyo valor sea mayor al del propio `string`, Python te marcará un error por desbordamiento.
```python
zot = 'abc'
print(zot[5])
"""
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(zot[5])
          ~~~^^^
IndexError: string index out of range
"""
```

### Obtener la longitud de un `string`
Python trae incorporada la `built-in function` `len()`, esta función nos provee un número entero que indica el tamaño del `string`.
```python
"""
b a n a n a
0 1 2 3 4 5
"""
fruit = 'banana'
print(len(fruit))             # 6

# Es importante remarcar que esta función da el valor absoluto
# Si se quisiera obtener la posición del índice 6, nos daría
# el error cubierto anteriormente, siempre usa el índice 'n - 1'
# cómo máximo para evitar errores
```

### Bucles simples sobre `strings`
Usando un bucle `while` y una iteración sobre una variable, además de la `built-in function` `len`, podemos construir un bucle bastante simple que recorra cada carácter de un `string` e imprima estos individualmente
```python
fruit = 'banana'
index = 0
while index < len(fruit):
	letter = fruit[index]
	print(index, letter)
	index = index + 1
	
"""
0 b
1 a
2 n
3 a
4 n
5 a
"""
```

Ahora bien, si usamos un bucle `for` podemos obtener una solución mucho más corta y elegante, pues la variable de iteración esta controlada enteramente por el bucle `for`.
```python
fruit = 'banana'
for letter in fruit:
	print(letter)
	
"""
b
a
n
a
n
a
"""
```

Dados estos principios, podemos utilizar variables acumuladores para contar apariciones de caracteres mientras usamos un bucle
```python
fruit = 'banana'
count = 0
for letter in fruit:
	if letter == 'a':
		count = count + 1
print(count)                         # 3
```

## Segmentación de `strings`
El concepto de segmentación implica tomar un `string` y "partirlo" a partir de un índice inicial hasta un índice final utilizando un `colon operator (:)`. El primer número indica el punto de partida y el segundo indica la posición menos uno donde termina (La posición del segundo número no va incluida). Curiosamente, el segundo número no esta limitado por el tamaño del `string`, pues el recorrido siempre se detendrá en el último carácter del `string`.
```python
# M o n t y   P y t h o  n
# 0 1 2 3 4 5 6 7 8 9 10 11

text = 'Monty Python'
print(text[0:4])           # Mont
print(text[6:7])           # P
print(text[6:20])          # Python
```

La idea de la segmentación puede ser extrapolada para una manipulación más precisa de los arreglos, dentro de los corchetes podemos omitir uno de los dos números o ambos para obtener resultados distintos:
- Izquierda pero no derecha: Empieza a operar desde la posición dada en la izquierda hasta el final del `string`.
- Derecha pero no izquierda: Empieza desde el primer carácter y llega hasta el carácter de una posición anterior al límite dado por el índice de la derecha.
- Sin números: Este es el comportamiento habitual del `string`, comienza desde el primer carácter y termina en el último.
```python
text = 'Monty Python'
print(text[8:])             # thon
print(text[:2])             # Mo
print(text[:])              # Monty Python
```

## Concatenación de `strings`
Cuando aparece el operador `+` siendo aplicado a `strings`nos estamos refiriendo a la concatenación. La concatenación no es más que unir dos o más `strings` en uno solo.
```python
a = 'Hello'
b = a + 'There'
print(b)                 # HelloThere

c = a + ' ' + 'There'
print(c)                 # Hello There
```

## Usando la palabra reservada `in` en operaciones lógicas
La palabra reservada `in` puede ser utilizada para identificar si un `string` esta contenido dentro de otro `string`. Como vimos antes, la expresión `in` provee de un resultado lógico de decisión binaria (`True`/`False`), por lo que, puede ser utilizado en declaraciones `if`.
```python
fruit = 'banana'
'n' in fruit                 # True
'm' in fruit                 # False
'nan' in fruit               # True

if 'a' in fruit:
	print('Found it!')       # Found it!
```

## Comparación de `strings`
En Python se pueden comparar `strings`, tal vez puedas decir que el resultado variará en función de los caracteres de tu computadora y los que usa Python, pero en general, a nivel lexicográfico en ambos casos funcionará, incluyendo los casos de reconocimiento de mayúsculas y minúsculas o el uso de las funciones `max()` o `min()`. En general, podemos decir que las mayúsculas tienen mayor "peso" que las minúsculas y el orden de las letras que puede ser en orden alfabético siendo de mayor a menor "peso", si intentáramos tratarlos como números.
```python
if word == 'banana':
	print('All right, bananas.')
	
if word < 'banana':
	print('Your word:' + word + ', comes before banana.')
elif word > 'banana':
	print('Your word:' + word + ', comes after banana.')
else:
	print('All right, bananas.')
```

## Librería para `strings`
Python tiene un número de funciones para `strings` en su librería para `strings`, estas funciones, de hecho, ya están incorporadas en cada `string`, para invocarlas debemos utilizar el concepto de `clases` y `métodos` que veremos en una lección futura, pero en resumen y básicamente, podemos extender la funcionalidad de los `strings` sin tocar el `string` original retornando un nuevo `string`.
```python
greet = 'Hello Bob'
zap = greet.lower()
print(zap)                    # hello bob
print(greet)                  # Hello Bob
print('Hi There'.lower())     # hi there
```

## Todos los métodos asociados a los `strings`
 Usando la `built-in function dir()` podemos identificar rápidamente que métodos están dedicados a cada tipo de dato.
 ```python
c_texto = 'hello'
entero = 12
p_flotante = 2.4

print(dir(c_texto))
"""
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']
"""
print(dir(entero))
"""
['__abs__', '__add__', '__and__', '__bool__', '__ceil__', '__class__', '__delattr__', '__dir__', '__divmod__', '__doc__', '__eq__', '__float__', '__floor__', '__floordiv__', '__format__', '__ge__', '__getattribute__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__index__', '__init__', '__init_subclass__', '__int__', '__invert__', '__le__', '__lshift__', '__lt__', '__mod__', '__mul__', '__ne__', '__neg__', '__new__', '__or__', '__pos__', '__pow__', '__radd__', '__rand__', '__rdivmod__', '__reduce__', '__reduce_ex__', '__repr__', '__rfloordiv__', '__rlshift__', '__rmod__', '__rmul__', '__ror__', '__round__', '__rpow__', '__rrshift__', '__rshift__', '__rsub__', '__rtruediv__', '__rxor__', '__setattr__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__truediv__', '__trunc__', '__xor__', 'as_integer_ratio', 'bit_count', 'bit_length', 'conjugate', 'denominator', 'from_bytes', 'imag', 'is_integer', 'numerator', 'real', 'to_bytes']
"""
print(dir(p_flotante))
"""
['__abs__', '__add__', '__bool__', '__ceil__', '__class__', '__delattr__', '__dir__', '__divmod__', '__doc__', '__eq__', '__float__', '__floor__', '__floordiv__', '__format__', '__ge__', '__getattribute__', '__getformat__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__int__', '__le__', '__lt__', '__mod__', '__mul__', '__ne__', '__neg__', '__new__', '__pos__', '__pow__', '__radd__', '__rdivmod__', '__reduce__', '__reduce_ex__', '__repr__', '__rfloordiv__', '__rmod__', '__rmul__', '__round__', '__rpow__', '__rsub__', '__rtruediv__', '__setattr__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__truediv__', '__trunc__', 'as_integer_ratio', 'conjugate', 'fromhex', 'hex', 'imag', 'is_integer', 'real']
Shell command
"""
 ```

Python dispone de muchísima documentación, prácticamente cada una de las funciones mostradas tiene un porque y formas de uso explicados.

#### Función `find()` para buscar en un `string`
Normalmente usamos `find` para buscar un `sub-string` dentro de otro `string`. Lo que hace `find` es buscar la primera coincidencia, en caso de no encontrar una devuelve `-1`.
```python
# b a n a n a
# 0 1 2 3 4 5

fruit = 'banana'
pos = fruit.find('na')
print(pos)                     # 2

aa = fruit.find('z')
print(aa)                      # -1
```

#### Pasando todo a mayúsculas o minúsculas
Para lograr esto sin afectar el `string` original se usan las funciones `built-in` "`upper()`" y "`lower()`"
```python
greet = 'Hello Bob'

nnn = greet.upper()            # HELLO BOB
print(nnn)

www = greet.lower()            # hello bob
print(www)

print(greet)                   # Hello Bob
```

#### Buscar y reemplazar en un `string`
La función `replace()`es muy útil, nos permite identificar todas las instancias presentes de un `sub-string` dentro de un `string` y reemplazar ese `sub-string` por uno distinto.
```python
greet = 'Hello Bob'
nstr = greet.replace('Bob', 'Alice')
print(nstr)                                     # Hello Alice
nstr = greet.replace('o', 'X')
print(nstr)                                     # HellX BXb
```

#### Retirar espacios en blanco no necesarios
A veces, escribimos un espacio en blanco y generalmente pensamos que no pasa nada, pero si nuestro programa es sensible a cada carácter, puede ser problemático que se nos cuelen espacios en blanco de más, así que, podemos usar una de las 3 siguientes funciones según la situación:
- `lstrip()`: Retira todos los espacios en blanco a la izquierda del primer carácter distinto al espacio en blanco
- `rstrip()`: Retira todos los espacios en blanco a la derecha del último carácter distinto al espacio en blanco
- `strip()`: Retira todos los espacios en blanco a la izquierda y a la derecha de los primeros y últimos caracteres distintos de espacios en blanco
```python
greet = '   Hello Bob      '
greet.lstrip()                    # 'Hello Bob      '
greet.rstrip()                    # '   Hello Bob'
greet.strip()                     # 'Hello Bob'
```

#### Prefijos
Le podemos preguntar a Python si un `string` comienza con un `substring` específico, lo cual nos devolverá un `booleano` (`True`/`False`).
```python
line = 'Please have a nice day'
line.startswith('Please')           # True
line.startswith('p')                # False
```

### Lectura y extracción de datos
Con las operaciones sobre `strings` que hemos analizado, si se le pidiera extraer el dominio de una dirección de correo electrónico que esta en el encabezado de un correo electrónico, ¿Cómo lo haría?
Dado "From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008" obtenga "uct.ac.za"
```python
data = "From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008"
fpos = data.find("@")            # Se encuentra el índice previo a la primera parte del dominio
spos = data.find(" ", fpos)      # Desde el índice del comienzo del dominio menos uno busca un espacio en blanco, obteniendo el índice máximo al que llega el dominio

host = data[fpos + 1 : spos]     # Aquí, tomando los dos índices previos, se hace una concatenación por izquierda y derecha
print(host)                             # uct.ac.za 
```

## Formato de los `strings`
A partir de Python 3.5.1, todos los `strings` son `unicode`

Para notar la diferencia, hay que ver como se veía en Python 2.7.10
```python
x = '你好'
type(x)               # <type 'str'>

x = u'你好'
type(x)               # <type 'unicode'>
```

Como funciona actualmente:
```python
x = '你好'
type(x)               # <type 'str'>

x = u'你好'
type(x)               # <class 'str'>
```

# Archivos
## Lectura de archivos
Un archivo se puede definir como un conjunto de líneas de texto y saltos de línea.

En Python, antes de leer el contenido de un archivo necesitamos abrirlo, para eso necesitamos saber donde esta alojado y para que lo vamos a usar.

Para abrir el archivo se puede usar la `built-in function 'open()'`, esta función retorna un `file handle`, la cual es una variable que puede utilizarse para hacer operaciones sobre archivos. Es similar al '`Archivo -> Abrir`' de los editores de texto como `Word` o `LibreOffice`.

### Usar `open()`
La función `open` recibe dos parámetros, el nombre (ruta) del archivo y el modo de apertura, esta retorna un gestor ('`handle`') que permite manipular al archivo. El nombre del archivo es un `string`. El modo de apertura es opcional, pero puedes incluir '`r`' si deseas leer el archivo y '`w`' si deseas escribir en él.
```python
handle = open('input.txt', 'r')
```

### ¿Qué es un `handle`?
El `handle` puede ser tomada como una interfaz entre el archivo y el programa, el `handle` no es el archivo en sí, pero permite conectar ambas cosas manteniendo un nivel de información mínimo, además de darle el formato necesario al texto leído para ser operado correctamente, normalmente se utiliza el formato `UTF-8`.
```python
fhand = open('input.txt', 'r')
print(fhand)
# <_io.TextIOWrapper name='input.txt' mode='r' enconding='UTF-8'>
```

### ¿Qué ocurre cuando el archivo solicitado, no existe?
Un error, ¿Qué esperabas?
```python
fhand = open('stuff.txt')
print(fhand)
"""
Traceback (most recent call last):
  File "main.py", line 1, in <module>
    fhand = open('stuff.txt')
            ^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 44] No such file or directory: 'stuff.txt'
"""
```

## El carácter de nueva línea `\n`
Cuando finalizamos un línea y hacemos el comúnmente llamado `"Enter"`, lo que estamos haciendo en realidad es colocar un salto de línea que se representa, aunque no puedas verlo con una barra invertida y una n (`\n`), esa es la forma de representarlo en un `string`, y aunque pueda parecerlo, el carácter de nueva línea es un solo carácter, no dos.
```python
stuff = 'Hello\nWorld!'
stuff                             # Hello\nWorld!
print(stuff)
# Hello
# World!
stuff = 'X\nY'
print(stuff)
# X
# Y
len(stuff)                        # 3
```

#### Procesamiento de archivos
Aunque puedas ver el siguiente texto totalmente bien al final:
> Estimado estudiante
> 
> ¡Es agradable para mi saludarle!
> Espero que tenga un buen aprendizaje
> 
> Nos vemos pronto

En realidad, hay un carácter que esta presente al final de todas las líneas, el `\n`:
> Estimado estudiante\n
> \n
> ¡Es agradable para mi saludarle!\n
> Espero que tenga un buen aprendizaje\n
> \n
> Nos vemos pronto\n

Es importante tomar en consideración este carácter si estamos haciendo un lector ultra preciso de archivos.

## Del `handle` a una secuencia
El archivo abierto en Python puede ser tratado como una secuencia de `strings` donde cada línea del archivo es un `string` de la secuencia. Podemos usar un bucle `for` para iterar sobre esa secuencia.
```python
xfile = open('input.txt')
for cheese in xfile:
	print(cheese)
	# Donde 'cheese' es cada línea secuencial del archivo
```

### Contar líneas en un archivo
Supongamos que abres un archivo en modo de solo lectura, esto implica literalmente que no puedes modificar el contenido del archivo, pero si puedes usar la información presente en este, por lo que, podemos usar un bucle `for` para leer línea a línea y contarlas.
```python
fhand = open('input.txt')
count = 0
for line in fhand:
	count = count + 1
print('Line Count:', count)
```
```bash
>> python open.py
Line Count: 11234
```

## Del `handle` a un solo `string`
Cuando leemos el archivo en Python, podemos leerlo todo "de golpe" usando la función `read()`, esta función toma todas las líneas del archivo y las agrupa en un solo `string` sobre el cual se le pueden realizar las operaciones de `string` que ya abarcamos.
```python
fhand = open('input.txt')
inp = fhand.read()
print(len(inp))                     # 94626
print(len(inp[:20]))                # From stephen.marquar
```

### Buscar una secuencia dentro de un archivo
Para esto podemos usar un condicional `if` dentro de un bucle `for` en el que se imprima algo solo si las líneas contienen un criterio concreto.
```python
fhand = open('input.txt')
for line in fhand:
	if line.startswith('From:'):
		print(line)
```
Si te mantienes atento quizá hayas notado el problema con el código anterior...
```bash
>> python open.py
From: stephen.marquard@uct.ac.za

From: louis@media.berkeley.edu

From: zqian@uct.ac.za.edu

From: rjlowe@iupui.edu
```
Como mencionamos antes, en los archivos, aunque no los veamos, existe el carácter `newline`, por lo que, al leer un línea e imprimirla, la computadora imprime un primer salto de línea, además, al finalizar el proceso de `print` también se agrega un nuevo salto de línea, por lo que, se genera ese efecto de interlineado.

Para solucionar este problema, podemos utilizar la función `rstrip()` de la librería de `string`, que recordemos que es la función que quita los espacios en blanco del extremo derecho, pues, el salto de línea se considera como un espacio en blanco. 
```python
fhand = open('input.txt')
for line in fhand:
	line = line.rstrip()
	if line.startswith('From:'):
		print(line)
```
```bash
>> python open.py
From: stephen.marquard@uct.ac.za
From: louis@media.berkeley.edu
From: zqian@uct.ac.za.edu
From: rjlowe@iupui.edu
```

### Reforzar la condición de búsqueda 
Podemos usar `continue` para volver al comienzo del bucle en caso de no hallar la condición de salida.
```python
fhand = open('input.txt')
for line in fhand:
	line = line.rstrip()
	if not line.startswith('From:'):
		continue
	print(line)
```

### Usar el `in` para seleccionar líneas específicas
Podemos buscar `strings` específicos usando `in` sobre una línea con criterios de selección.
```python
fhand = open('input.txt')
for line in fhand:
	line = line.rstrip()
	if not '@uct.ac.za' in line:
		continue
	print(line)
```
Con esto pasamos de un análisis para una sola palabra y pasamos a una secuencia mucho más especifica:
```bash
From: stephen.marquard@uct.ac.za
From: zqian@uct.ac.za.edu
```

## Solicitar el nombre del archivo directamente al usuario
Utilizando la función `input`, podemos asignar a una variable de tipo `string` el nombre (o ruta) de un archivo el cual queremos leer, tratando a esta variable como el parámetro de la función `open` asignada a un `handle`
```python
fname = input('Enter the file name: ')
fhand = open(fname)
count = 0
for line in fhand:
	if line.startswith('Subject:'):
		count = count + 1
print('There were', count, 'subject lines in', fname)
```
```bash
>> python op_in.py
Enter the file name: input.txt
There were 1797 subject lines in input.txt
>> python op_in.py
Enter the file name: input-short.txt
There were 27 subject lines in input-short.txt
```

## ¿Qué ocurre si se carga un nombre de archivo incorrecto?
Pues evidentemente un error, pero concretamente puede surgir desde 2 ramas, la primera, es intentar cargar un archivo que no existe y la segunda es colocar mal el nombre, para evitar que el programa se cuelgue o devuelva un `Traceback` podemos recurrir a la estructura `try-except`, normalmente le volveríamos a solicitar al usuario que ingrese el archivo, pero en este caso le anunciaremos que el nombre del archivo esta mal y cerraremos el programa con la función `quit()` que sirve precisamente para terminar el programa ordenadamente sin errores.
```python
fname = input('Enter the file name: ')
try:
	hand = open(fname)
except:
	print('File cannot be opened:', fname)
	quit()
	
count = 0
for line in fhand:
	if line.startswith('Subject:'):
		count = count + 1
print('There were', count, 'subject lines in', fname)
```
```bash
>> python inp_try_exc.py
Enter the file name: input.txt
There were 1797 subject lines in input.txt
>> python inp_try_exc.py
Enter the file name: badam_boom.txt
File cannot be opened: badam_boom.txt
```

