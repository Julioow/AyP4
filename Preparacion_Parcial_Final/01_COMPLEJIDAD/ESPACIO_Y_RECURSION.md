# Complejidad espacial y recursión

## 1. ¿Qué es el espacio?
Es la memoria adicional que necesita el algoritmo mientras trabaja. No confundas espacio con tiempo:
- Tiempo: cuántas operaciones hace.
- Espacio: cuánta memoria adicional utiliza.

## 2. Tabla rápida

| Situación | Espacio adicional típico |
|---|---:|
| Unas pocas variables | O(1) |
| Una lista nueva de n elementos | O(n) |
| Un diccionario que puede guardar n claves | O(n) |
| Una matriz n por n | O(n²) |
| Recursión con n llamadas pendientes | O(n) de pila |
| Recursión con log n niveles | O(log n) de pila |

## 3. Ejemplos

### Espacio constante
```python
suma = 0
mayor = datos[0]
for x in datos:
    suma += x
    if x > mayor:
        mayor = x
```
Solo mantiene dos variables sin importar el tamaño de la lista: **O(1)** espacio adicional.

### Crear una lista nueva
```python
resultado = []
for x in datos:
    resultado.append(x * 2)
```
Si hay n datos, resultado puede guardar n elementos: **O(n)** espacio adicional.

### Crear una tabla de frecuencias
Un diccionario puede guardar hasta n claves distintas: **O(n)** espacio.

## 4. La pila de llamadas
Cuando una función se llama a sí misma, cada llamada queda esperando a que termine la siguiente. Esas llamadas pendientes ocupan memoria.

```python
def contar(n):
    if n == 0:
        return
    contar(n - 1)
```
Con n llamadas activas, el espacio de pila es O(n).

Una recursión que divide el tamaño por dos suele tener O(log n) niveles de llamadas, si solo mantiene una rama activa.

## 5. Merge Sort
Merge Sort crea listas auxiliares para mezclar las mitades: espacio auxiliar O(n). Además tiene niveles de recursión O(log n); el espacio total auxiliar sigue siendo O(n), porque O(n) domina O(log n).

## 6. Heap Sort
El arreglo se reorganiza dentro del mismo arreglo, por lo que el espacio auxiliar puede ser O(1) si la implementación de heapify es iterativa. Si heapify es recursiva, la pila puede ocupar O(log n).

## 7. Cómo responder
"El algoritmo utiliza O(n) espacio adicional porque crea una estructura que puede almacenar hasta n elementos". O bien: "Utiliza O(1) espacio adicional porque solo conserva una cantidad fija de variables".

Aclara si estás contando la memoria de entrada o solo la memoria adicional. Normalmente se pregunta por espacio auxiliar.
