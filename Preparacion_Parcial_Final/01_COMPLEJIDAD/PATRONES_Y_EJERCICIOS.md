# Patrones de complejidad y cómo reconocerlos

## A. Buscar un elemento
```python
for x in lista:
    if x == buscado:
        return True
return False
```
En el peor caso se revisan todos los elementos: **O(n)**. Si se encuentra al principio puede terminar antes.

## B. Buscar dentro de otro ciclo
```python
for pedido in pedidos:          # m pedidos
    if pedido not in inventario: # n elementos
        ...
```
Cada búsqueda en una lista puede revisar n elementos. Se hacen m búsquedas: **O(m·n)**.

Si en lugar de una lista se usa un conjunto o diccionario, la consulta suele ser O(1) promedio. Entonces construir la estructura cuesta O(n) y consultar m veces O(m): total **O(n+m)** promedio.

## C. Diccionario para contar frecuencias
```python
frecuencias = {}
for valor in datos:
    if valor not in frecuencias:
        frecuencias[valor] = 0
    frecuencias[valor] += 1
```
Se recorre n veces. Cada acceso al diccionario cuesta O(1) promedio. Tiempo: **O(n)**. Espacio: hasta **O(n)** si todos los valores son distintos.

## D. Comparación de todos contra todos
```python
for i in range(n):
    for j in range(n):
        comparar(datos[i], datos[j])
```
Tiempo: **O(n²)**.

## E. Encontrar mínimo o máximo
```python
menor = datos[0]
for x in datos:
    if x < menor:
        menor = x
```
Un recorrido: **O(n)**. Solo guarda una variable adicional: espacio auxiliar **O(1)**.

## F. Mantener el mínimo mientras se calcula una ganancia
Si para cada día se vuelve a recorrer toda la historia para buscar el precio mínimo anterior, se puede llegar a O(n²). Mejor:
1. Guarda el menor precio visto hasta el momento.
2. En cada día calcula la ganancia con ese mínimo.
3. Actualiza la mejor ganancia.
4. Actualiza el mínimo si el precio actual es menor.
Así se recorre una vez: **O(n)** tiempo y **O(1)** espacio adicional.

## G. Tres recorridos fijos
Si se recorre la lista tres veces, sin importar n:
`O(n)+O(n)+O(n)=O(3n)=O(n)`.
Que el código tenga tres ciclos no significa automáticamente O(n³). Solo sería O(n³) si estuvieran anidados de forma que cada uno dependiera del anterior.

## H. Recursión
Para analizar una función recursiva:
1. Cuenta cuántas llamadas hace.
2. Mira cuánto cambia el problema en cada llamada.
3. Identifica cuántas llamadas quedan activas al mismo tiempo.
4. Separa tiempo de espacio: la pila de llamadas también ocupa memoria.

## Ejercicios de reconocimiento

| Código o situación | Respuesta |
|---|---|
| `lista[0]` | O(1) |
| Un `for` sobre n elementos | O(n) |
| Dos `for` separados | O(n) |
| Dos `for` anidados | O(n²) |
| `while i < n: i *= 2` | O(log n) |
| n búsquedas en una lista de tamaño m | O(nm) |
| Contar con diccionario | O(n) promedio |
| Ordenar con Merge Sort | O(n log n) |

## Caso tipo: tres máximos
Si el código hace tres recorridos completos para encontrar el mayor, segundo mayor y tercer mayor, el costo es O(n)+O(n)+O(n)=O(3n)=**O(n)**. La cantidad de recorridos es fija; no crece con n.
