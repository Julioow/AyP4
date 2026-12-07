# Cómo analizar la complejidad desde cero

## 1. ¿Qué significa O grande?
O grande describe cómo crece el trabajo de un algoritmo cuando aumenta la cantidad de datos. No es el tiempo exacto en segundos; sirve para comparar el crecimiento.

Usaremos **n** para representar la cantidad de elementos. Si hay 100 registros, n=100.

## 2. Qué debes hacer en un ejercicio
1. Identifica qué representa n.
2. Mira qué instrucciones se repiten.
3. Cuenta cuántas veces puede repetirse cada parte.
4. Si hay partes una después de otra, suma sus costos.
5. Si hay ciclos anidados, multiplica sus repeticiones.
6. Conserva el término que más crece.
7. Escribe la complejidad y una justificación corta.

## 3. Tabla de reconocimiento

| Lo que ves | Complejidad típica | Por qué |
|---|---:|---|
| Acceso a una posición de lista | O(1) | Una operación directa |
| Recorrer una lista una vez | O(n) | Se visita cada elemento |
| Dos recorridos separados | O(n) | O(n)+O(n)=O(2n), se simplifica |
| Dos ciclos anidados de tamaño n | O(n²) | Por cada elemento se recorre otra vez |
| Tres ciclos anidados de tamaño n | O(n³) | n·n·n |
| Ir duplicando o dividiendo por 2 | O(log n) | Se reduce el problema por mitades |
| Ordenamiento eficiente por comparación | O(n log n) | Divide y combina, o estructura equivalente |
| Comparar cada elemento con todos | O(n²) | Hay aproximadamente n·n comparaciones |

## 4. Reglas para simplificar
- O(3n) se escribe O(n): se ignora la constante.
- O(n+10) se escribe O(n): para tamaños grandes domina n.
- O(n²+n) se escribe O(n²): domina n².
- O(n log n+n) se escribe O(n log n).
- No se suman ni multiplican a ciegas: primero entiende si los ciclos están uno después de otro o dentro de otro.

## 5. Ejemplos explicados

### Un ciclo
```python
for x in datos:
    print(x)
```
Si hay n datos, se ejecuta n veces. Resultado: **O(n)**.

### Dos ciclos uno después del otro
```python
for x in datos:
    print(x)

for y in datos:
    print(y)
```
El primero cuesta n y el segundo n: n+n=2n. Resultado: **O(n)**, no O(n²), porque no están anidados.

### Dos ciclos anidados
```python
for x in datos:
    for y in datos:
        print(x, y)
```
Por cada uno de los n valores de afuera, se recorren n valores adentro. n por n: **O(n²)**.

### Bucle que duplica
```python
i = 1
while i < n:
    i *= 2
```
Los valores son 1, 2, 4, 8, 16... No aumenta de uno en uno: duplica. La cantidad de duplicaciones necesarias para alcanzar n es log₂(n). Resultado: **O(log n)**.

### Bucle que reduce a la mitad
```python
while n > 1:
    n //= 2
```
También es **O(log n)**.

## 6. Ojo con las operaciones de listas
- `lista[i]`: O(1).
- `len(lista)`: O(1) en Python.
- `x in lista`: O(n) en el peor caso.
- `diccionario[x]` o `x in diccionario`: O(1) promedio.
- Ordenar con un algoritmo eficiente: O(n log n).

## 7. Mejor, promedio y peor caso
- **Mejor caso:** la situación más favorable.
- **Promedio:** lo que suele pasar con entradas variadas.
- **Peor caso:** la situación que más trabajo exige.

Si el enunciado pregunta por el peor caso, no respondas con el mejor caso aunque exista.
