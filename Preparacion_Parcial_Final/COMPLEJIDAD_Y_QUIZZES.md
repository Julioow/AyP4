# Complejidad algorítmica y quizzes resueltos

## Ideas básicas

- n representa la cantidad de elementos.
- O(1): hace una cantidad fija de acciones.
- O(n): recorre los datos una vez.
- O(n²): normalmente tiene dos ciclos completos, uno dentro del otro.
- O(log n): en cada paso reduce el problema a la mitad o duplica un contador.
- O(n log n): aparece en ordenamientos eficientes como Merge y Heap.

### Trucos que suelen aparecer
- `x in una_lista`: puede revisar uno por uno → O(n).
- `x in un_diccionario` o `set`: normalmente O(1) promedio.
- m búsquedas binarias en una lista ordenada de tamaño n → O(m log n).
- Tres búsquedas del máximo son 3n → O(n), no O(n²).
- Diccionario de frecuencias: un recorrido → O(n) promedio y O(n) de memoria.
- Lista de resultados con `if x not in resultado`: peor caso O(n²) si todos son distintos.

---

# Quiz de complejidad – semestre actual

## 1. resumen_ventas(ventas)

**Respuesta correcta: O(n).**

Calcula el total recorriendo la lista, vuelve a recorrerla para contar las ventas superiores al promedio y busca los tres máximos. Aunque hace varios recorridos, la búsqueda del máximo se repite solo tres veces: 3n sigue siendo O(n). No hay un ciclo completo dentro de otro.

## 2. verificar_inventario(codigos_bodega, codigos_pedido)

**Respuesta correcta: O(m log n).**

- n = cantidad de códigos de la bodega.
- m = cantidad de códigos del pedido.
- Se recorre cada pedido: m veces.
- Para cada uno se hace búsqueda binaria en la bodega: log n.
- Total: m por log n.

## 3. clientes_nuevos(pedidos_hoy, clientes_antiguos)

**Respuesta correcta: O(n*m).**

Se recorren n pedidos. En cada pedido se busca la cédula dentro de una lista de m clientes antiguos; esa búsqueda puede revisar toda la lista.

## 4. Mejorar mayor_ganancia_lento(precios)

La versión lenta compara muchas parejas de días: O(n²). La versión rápida guarda el precio menor visto y calcula la posible ganancia al pasar por cada precio:

```python
def mayor_ganancia(precios):
    if len(precios) < 2:
        return 0

    menor = precios[0]
    mejor = 0

    for precio in precios[1:]:
        ganancia = precio - menor
        if ganancia > mejor:
            mejor = ganancia
        if precio < menor:
            menor = precio

    return mejor
```

- Tiempo: O(n), un recorrido.
- Memoria extra: O(1), dos variables.
- Resultados de prueba: [7,1,5,3,6,4] → 5; [9,7,4,2] → 0; [1,2,3,4,5] → 4; [5] → 0; [] → 0; [3,3,3] → 0; [2,10,1,9] → 8.
- Si duplican los datos: O(n²) hace aproximadamente cuatro veces más trabajo; O(n) aproximadamente el doble.

---

# Quiz de complejidad – semestre anterior

## 1. func_a(lista)

Accede al primer y último elemento y los suma. **O(1)**: son dos accesos, sin importar el tamaño.

## 2. func_b(n)

Empieza en 1 y multiplica i por 2 cada vuelta. **O(log n)**: los valores son 1, 2, 4, 8, 16…

## 3. func_c(lista)

Dos ciclos anidados que recorren la lista. **O(n²)**.

## 4. func_d(lista)

Cuenta elementos con un diccionario en un recorrido. **Tiempo O(n) promedio; espacio O(n)**.

## 5. func_e(n)

T(n) = 2T(n-1) + O(1). Cada llamada genera dos llamadas más. **O(2^n)**.

## 6. eliminar_duplicados(lista)

- Mejor caso, todos repetidos: O(n), porque se agrega uno y los siguientes encuentran ese mismo elemento.
- Peor caso, todos distintos: O(n²), porque cada búsqueda en la lista resultado puede revisar cada vez más elementos.

## 7. Bubble Sort con bandera

La bandera permite parar si no hubo intercambios:
- Mejor caso, lista ordenada: O(n).
- Peor caso, lista al revés: O(n²).
Sin bandera, incluso la lista ordenada puede requerir O(n²) comparaciones.

## 8. mas_frecuente_lento

La versión lenta vuelve a contar para cada elemento: O(n²). Con diccionario se cuenta en un recorrido: O(n) promedio.

```python
def mas_frecuente(lista):
    if not lista:
        return None
    conteos = {}
    mas_repetido = None
    mayor_cantidad = 0

    for elemento in lista:
        conteos[elemento] = conteos.get(elemento, 0) + 1
        if conteos[elemento] > mayor_cantidad:
            mayor_cantidad = conteos[elemento]
            mas_repetido = elemento

    return mas_repetido
```

Con `>` se conserva el primero que alcanzó la frecuencia máxima en caso de empate.
