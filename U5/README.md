# 🐍 Unidad V · Modularidad en Python

**Fundamentos de Programación · AED-1285 · Tecnológico Nacional de
México**

> Guía de estudio de los ejemplos de la unidad. Cada sección presenta el
> propósito del programa, los conceptos que utiliza y aspectos que
> conviene observar al ejecutarlo. El código fuente se consulta mediante
> el enlace de cada archivo.

[**← Volver al README principal**](../README.md)

## 🎯 Objetivo

Aplicar los principios de modularidad en Python mediante la creación,
importación y utilización de módulos. Comprender el paso de parámetros y
argumentos en funciones, incluyendo argumentos posicionales, argumentos
con nombre, valores predeterminados y cantidades variables de argumentos
mediante `*args` y `**kwargs`. Integrar estos elementos en programas
organizados en varios archivos.

## 📚 Índice de programas

  -----------------------------------------------------------------------
  Ejemplo                 Tema                    Archivo
  ----------------------- ----------------------- -----------------------
  01                      5.1 Declaración de      [`U5E1.py`](U5E1.py)
                          funciones y             
                          organización del código 

  02                      5.1 Creación e          [`U5E2.py`](U5E2.py)
                          importación de módulos  
                          propios                 

  03                      5.1 Uso de módulos de   [`U5E3.py`](U5E3.py)
                          la biblioteca estándar  

  04                      5.2 Paso de argumentos  [`U5E4.py`](U5E4.py)
                          posicionales y con      
                          nombre                  

  05                      5.2 Parámetros con      [`U5E5.py`](U5E5.py)
                          valores predeterminados 

  06                      5.2 Argumentos          [`U5E6.py`](U5E6.py)
                          variables con `*args`   

  07                      5.2 Argumentos          [`U5E7.py`](U5E7.py)
                          variables con           
                          `**kwargs`              

  08                      5.2 Desempaquetado de   [`U5E8.py`](U5E8.py)
                          listas y diccionarios   
                          al llamar funciones     

  09                      5.3 Implementación de   [`U5E9.py`](U5E9.py)
                          un programa modular     
  -----------------------------------------------------------------------

> **Nota:** El índice organiza los nueve archivos de la carpeta U5 de
> acuerdo con la secuencia didáctica de la unidad. Ajusta los títulos de
> cada ejemplo si el contenido de tus archivos utiliza otros nombres o
> aplicaciones.

## ▶️ Cómo ejecutar los programas

1.  Instala Python 3.
2.  Abre una terminal dentro de la carpeta `U5`.
3.  Ejecuta el archivo que quieras revisar. Por ejemplo:
    `python U5E1.py` (en algunos sistemas se utiliza `python3`).
4.  Si el ejemplo utiliza módulos propios, asegúrate de que los archivos
    correspondientes estén en la misma carpeta o en una ruta que Python
    pueda localizar.
5.  Introduce los datos solicitados y observa la salida.
6.  Para estudiar un programa por secciones, revisa los comentarios y
    ejecuta el archivo desde tu editor.

> **Nota:** Los programas tienen un propósito didáctico. Cuando un
> ejemplo utiliza módulos propios, revisa tanto el archivo principal
> como los módulos que importa. La ejecución debe iniciarse desde el
> archivo principal indicado.

------------------------------------------------------------------------

## 01. Organización del código mediante funciones

**Tema:** 5.1 Declaración y uso de módulos · **Archivo:**
[`U5E1.py`](U5E1.py)

### Propósito

Reconocer cómo dividir una solución en funciones con responsabilidades
específicas y cómo organizar las instrucciones para que puedan
reutilizarse.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E1.py)**.

### Conceptos para observar

1.  La palabra reservada `def` permite declarar una función.
2.  Una función agrupa instrucciones que realizan una tarea determinada.
3.  La función debe estar definida antes de que se ejecute una llamada
    que la utilice.
4.  Una llamada ejecuta las instrucciones contenidas en la función.
5.  `return` permite devolver un resultado al punto donde se llamó la
    función.

**Prueba sugerida:** Identificar las funciones del programa y localizar
cada una de las instrucciones donde son llamadas.

**Para reflexionar:** ¿Qué ventajas ofrece separar un programa en
funciones en lugar de escribir todas las instrucciones de manera
consecutiva?

------------------------------------------------------------------------

## 02. Creación e importación de módulos propios

**Tema:** 5.1 Declaración y uso de módulos · **Archivo:**
[`U5E2.py`](U5E2.py)

### Propósito

Comprender que un módulo de Python es un archivo `.py` que puede
contener funciones, variables y otras instrucciones reutilizables desde
diferentes programas.

### Código fuente

Consulta o abre el programa principal desde el siguiente enlace:
**[Abrir archivo Python](U5E2.py)**.

### Conceptos para observar

1.  Un módulo propio se crea guardando código Python en un archivo con
    extensión `.py`.
2.  `import` permite incorporar un módulo.
3.  El operador punto (`.`) permite acceder a las funciones y variables
    definidas en el módulo.
4.  `from ... import ...` permite importar elementos específicos.
5.  `as` permite asignar un alias al módulo o al elemento importado.
6.  Los módulos propios deben encontrarse en una ubicación que Python
    pueda localizar.

**Prueba sugerida:** Modificar la llamada a una función del módulo y
probar las diferentes formas de importación que se presenten en el
código.

**Para reflexionar:** ¿Qué beneficios tiene guardar las funciones de
operaciones matemáticas en un módulo independiente?

------------------------------------------------------------------------

## 03. Uso de módulos de la biblioteca estándar

**Tema:** 5.1 Declaración y uso de módulos · **Archivo:**
[`U5E3.py`](U5E3.py)

### Propósito

Identificar módulos que forman parte de la biblioteca estándar de Python
y utilizar sus funciones para resolver tareas sin tener que programarlas
desde cero.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E3.py)**.

### Conceptos para observar

1.  `math` proporciona constantes y operaciones matemáticas.
2.  `random` permite generar valores aleatorios y seleccionar elementos.
3.  `datetime` proporciona herramientas para trabajar con fechas y
    horas.
4.  `import` permite acceder a las funcionalidades de estos módulos.
5.  Cada módulo ofrece funciones y atributos específicos que pueden
    consultarse en la documentación de Python.

**Prueba sugerida:** Cambiar los valores utilizados por el programa y
observar cómo se modifican los resultados.

**Para reflexionar:** ¿Por qué conviene utilizar un módulo de la
biblioteca estándar cuando ya proporciona una función que resuelve una
tarea?

------------------------------------------------------------------------

## 04. Argumentos posicionales y argumentos con nombre

**Tema:** 5.2 Paso de parámetros o argumentos · **Archivo:**
[`U5E4.py`](U5E4.py)

### Propósito

Distinguir entre parámetros y argumentos, así como reconocer las dos
formas habituales de proporcionar valores al llamar una función.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E4.py)**.

### Conceptos para observar

1.  Los parámetros aparecen en la definición de la función.
2.  Los argumentos son los valores que se envían al llamar la función.
3.  Los argumentos posicionales se asignan de acuerdo con el orden de
    los parámetros.
4.  Los argumentos con nombre utilizan la forma `parametro=valor`.
5.  Al utilizar argumentos con nombre, es posible indicar los valores en
    un orden diferente.

**Prueba sugerida:** Llamar a una misma función primero con argumentos
posicionales y después con argumentos con nombre.

**Para reflexionar:** ¿Qué puede ocurrir si se cambia el orden de los
argumentos posicionales al llamar una función?

------------------------------------------------------------------------

## 05. Parámetros con valores predeterminados

**Tema:** 5.2 Paso de parámetros o argumentos · **Archivo:**
[`U5E5.py`](U5E5.py)

### Propósito

Utilizar valores predeterminados para que una función pueda ejecutarse
aunque no se proporcione un argumento para cada uno de sus parámetros.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E5.py)**.

### Conceptos para observar

1.  Un parámetro puede recibir un valor predeterminado en la definición
    de la función.
2.  Si al llamar la función se omite ese argumento, Python utiliza el
    valor predeterminado.
3.  Si se proporciona un argumento, este sustituye al valor
    predeterminado para esa llamada.
4.  Los parámetros con valores predeterminados deben colocarse después
    de los parámetros obligatorios.
5.  Una misma función puede ofrecer comportamientos distintos según los
    argumentos recibidos.

**Prueba sugerida:** Ejecutar la función omitiendo el argumento opcional
y después proporcionar diferentes valores para ese argumento.

**Para reflexionar:** ¿En qué situaciones resulta conveniente establecer
un valor predeterminado para un parámetro?

------------------------------------------------------------------------

## 06. Argumentos variables con `*args`

**Tema:** 5.2 Paso de parámetros o argumentos · **Archivo:**
[`U5E6.py`](U5E6.py)

### Propósito

Recibir una cantidad variable de argumentos posicionales y procesarlos
dentro de una función. El ejemplo de promedios permite trabajar con
diferentes cantidades de calificaciones.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E6.py)**.

### Conceptos para observar

1.  El asterisco en `*args` permite recibir una cantidad variable de
    argumentos posicionales.
2.  Dentro de la función, los argumentos recibidos se agrupan en una
    tupla.
3.  La tupla puede recorrerse mediante un ciclo `for`.
4.  `sum()` permite sumar los valores y `len()` permite conocer cuántos
    elementos se recibieron.
5.  Es importante validar que se haya recibido al menos un argumento
    antes de dividir entre la cantidad de elementos.
6.  Al llamar una función, el operador `*` también permite desempaquetar
    una lista o tupla y enviar sus elementos como argumentos
    individuales.

**Prueba sugerida:** Calcular promedios enviando dos, tres y cinco
calificaciones. Después, almacenar las calificaciones en una lista y
llamar a la función utilizando `*` para desempaquetarla.

**Para reflexionar:** ¿Qué ventaja tiene `*args` cuando no conocemos de
antemano cuántos valores recibirá una función?

------------------------------------------------------------------------

## 07. Argumentos variables con `**kwargs`

**Tema:** 5.2 Paso de parámetros o argumentos · **Archivo:**
[`U5E7.py`](U5E7.py)

### Propósito

Recibir una cantidad variable de argumentos con nombre y utilizarlos
para almacenar información flexible, por ejemplo, los datos de un alumno
o de un producto.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E7.py)**.

### Conceptos para observar

1.  Los dos asteriscos en `**kwargs` permiten recibir una cantidad
    variable de argumentos con nombre.
2.  Dentro de la función, los argumentos se agrupan en un diccionario.
3.  El nombre de cada argumento se convierte en una clave y el valor
    proporcionado se almacena como su valor asociado.
4.  `items()` permite recorrer simultáneamente las claves y los valores.
5.  Al llamar una función, `**` también permite desempaquetar un
    diccionario y enviar sus pares como argumentos con nombre.

**Prueba sugerida:** Llamar a la función enviando diferentes cantidades
de datos. Después, crear un diccionario y utilizar `**` para enviarlo
como argumentos.

**Para reflexionar:** ¿Qué diferencia existe entre recibir varios
argumentos posicionales con `*args` y recibir argumentos con nombre
mediante `**kwargs`?

------------------------------------------------------------------------

## 08. Desempaquetado de colecciones al llamar funciones

**Tema:** 5.2 Paso de parámetros o argumentos · **Archivo:**
[`U5E8.py`](U5E8.py)

### Propósito

Aplicar el desempaquetado de listas, tuplas y diccionarios al realizar
llamadas a funciones. Reconocer cómo una colección puede proporcionar
los argumentos necesarios para una función.

### Código fuente

Consulta o abre el programa completo desde el siguiente enlace: **[Abrir
archivo Python](U5E8.py)**.

### Conceptos para observar

1.  `*coleccion` desempaqueta los elementos de una lista o tupla como
    argumentos posicionales.
2.  `**diccionario` desempaqueta los pares clave-valor como argumentos
    con nombre.
3.  La cantidad y el tipo de argumentos enviados deben ser compatibles
    con la definición de la función.
4.  El desempaquetado facilita reutilizar datos que ya se encuentran
    almacenados en estructuras de datos.
5.  `*args` y `**kwargs` también pueden utilizarse en la definición de
    una función para recibir argumentos variables.

**Prueba sugerida:** Crear una lista de calificaciones y enviarla a una
función con `*`. Después, crear un diccionario con datos de un alumno y
enviarlo con `**`.

**Para reflexionar:** ¿Cuál es la diferencia entre enviar una lista como
un solo argumento y desempaquetar sus elementos mediante `*`?

------------------------------------------------------------------------

## 09. Implementación de un programa modular

**Tema:** 5.3 Implementación · **Archivo:** [`U5E9.py`](U5E9.py)

### Propósito

Integrar la declaración y utilización de módulos con el paso de
argumentos para construir una aplicación organizada en varios archivos.
Cada módulo debe asumir una responsabilidad específica y el programa
principal debe coordinar su funcionamiento.

### Código fuente

Consulta o abre el programa principal desde el siguiente enlace:
**[Abrir archivo Python](U5E9.py)**.

### Conceptos para observar

1.  Identificar qué tareas debe realizar el programa y dividirlas en
    funciones.
2.  Agrupar las funciones relacionadas en módulos independientes.
3.  Importar los módulos necesarios desde el programa principal.
4.  Enviar los datos requeridos mediante argumentos.
5.  Recuperar los resultados devueltos por las funciones.
6.  Mantener una responsabilidad clara para cada archivo.
7.  Ejecutar la aplicación desde el archivo principal y comprobar la
    interacción entre los módulos.

**Prueba sugerida:** Seguir el recorrido de los datos desde que se
capturan en el programa principal hasta que son procesados por las
funciones de los módulos y se presentan los resultados.

**Para reflexionar:** ¿Qué ventajas ofrece separar un sistema en módulos
en lugar de concentrar todas sus instrucciones en un solo archivo?

------------------------------------------------------------------------

## 🧩 Conceptos que se practican

  -----------------------------------------------------------------------
  Tema                                Elementos clave
  ----------------------------------- -----------------------------------
  Declaración y uso de módulos        `def`, `import`, `from ... import`,
                                      `as`, módulos propios y biblioteca
                                      estándar

  Parámetros y argumentos             Parámetros, argumentos posicionales
                                      y argumentos con nombre

  Valores predeterminados             `parametro=valor`, argumentos
                                      opcionales

  Argumentos variables                `*args`, `**kwargs`, tuplas y
                                      diccionarios

  Desempaquetado                      `*lista`, `*tupla`, `**diccionario`

  Implementación                      Organización de archivos,
                                      responsabilidades, importación e
                                      integración
  -----------------------------------------------------------------------

## 🧪 Retos de práctica

-   **Módulos:** crea un módulo `matematicas.py` con funciones para
    calcular el cuadrado, el cubo y determinar si un número es par o
    impar. Utilízalo desde otro archivo.
-   **Argumentos predeterminados:** desarrolla una función para calcular
    el total de una compra que permita aplicar un descuento opcional. Si
    no se proporciona descuento, el cliente debe pagar el precio
    completo.
-   **`*args`:** crea una función que reciba una cantidad variable de
    calificaciones y calcule el promedio. Debe contemplar el caso en el
    que no se reciben calificaciones.
-   **`**kwargs`:** desarrolla una función que permita registrar un
    producto mediante datos variables, como nombre, precio, categoría,
    marca y existencias.
-   **Desempaquetado:** almacena datos en una lista y en un diccionario;
    utiliza `*` y `**` para enviarlos a las funciones correspondientes.
-   **Integración:** organiza un pequeño sistema de ventas en módulos
    independientes. El programa principal debe solicitar los datos,
    calcular el importe y mostrar un comprobante.

## 📌 Observaciones de programación

-   Un **módulo** es un archivo de Python que puede contener funciones,
    variables, clases e instrucciones.
-   `import` permite incorporar un módulo para utilizar sus elementos.
-   Una función debe estar definida antes de que se ejecute una llamada
    que la utilice.
-   Los **parámetros** se declaran en la definición de una función; los
    **argumentos** son los valores que se proporcionan al llamarla.
-   Los argumentos posicionales se asignan de acuerdo con el orden de
    los parámetros.
-   Los argumentos con nombre se identifican mediante la forma
    `nombre=valor`.
-   Los valores predeterminados permiten omitir determinados argumentos
    al llamar una función.
-   `*args` recibe argumentos posicionales variables y los agrupa en una
    tupla.
-   `**kwargs` recibe argumentos con nombre variables y los agrupa en un
    diccionario.
-   Al llamar una función, `*` permite desempaquetar listas o tuplas;
    `**` permite desempaquetar diccionarios.
-   Los parámetros obligatorios deben declararse antes de los parámetros
    con valores predeterminados.
-   La modularidad facilita la reutilización, organización, lectura y
    mantenimiento del código.
-   Los módulos propios que se importan deben encontrarse en una
    ubicación que Python pueda localizar.
-   La ejecución de una aplicación modular normalmente comienza desde su
    archivo principal.

------------------------------------------------------------------------

**Material de apoyo para la asignatura Fundamentos de Programación
(AED-1285).**

[**⬆ Volver al inicio**](#-unidad-v--modularidad-en-python) · [**🏠
Repositorio principal**](../README.md)
