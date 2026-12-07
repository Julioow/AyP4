# Quiz de ordenamientos — semestre actual

## 1. CryptoTrack: ordenar muchos registros con garantía de tiempo
**Elección: Heap Sort**, cuando el enunciado exige O(n log n) en el peor caso y poco espacio auxiliar.

- Tiempo: O(n log n) en mejor, promedio y peor caso.
- Estabilidad: no es estable en su implementación común.
- Espacio: O(1) auxiliar si heapify es iterativo. Si el código del profesor usa heapify recursivo, la pila puede ocupar O(log n).
- Idea: construir un heap máximo; el mayor queda en la raíz. Se intercambia con el último elemento de la zona activa y se restaura el heap.

**Por qué no Quick Sort:** su peor caso puede ser O(n²).  
**Por qué no Merge Sort:** es estable, pero normalmente necesita O(n) espacio auxiliar.

## 2. Selección de personal: datos casi ordenados y estabilidad requerida
**Elección: Insertion Sort.**

- Es estable si se desplazan elementos solo cuando son estrictamente mayores (`>`).
- En datos casi ordenados puede acercarse a O(n).
- Peor caso O(n²).
- Espacio auxiliar O(1).

No uses `>=` en el desplazamiento si quieres conservar el orden relativo de elementos iguales: podrías moverlos uno delante del otro.

## 3. Inventario con códigos de 12 dígitos
**Elección: Radix Sort**, si los códigos tienen longitud fija y se ordenan como números no negativos o cadenas de dígitos.

- Procesa los dígitos desde el menos significativo al más significativo (LSD).
- Cada pasada debe ser estable.
- Tiempo: O(d(n+b)), donde d es el número de dígitos y b la base (10 para decimal).
- Para 12 dígitos, d=12.
- Si los códigos pueden empezar por cero, guárdalos como cadenas para no perder esos ceros; adapta la comparación por posición.

## 4. CTR con decimales en [0,1]
**Elección: Bucket Sort.**

- Distribuye valores en buckets según su intervalo.
- Ordena cada bucket y concatena.
- Con distribución razonable, el tiempo esperado puede acercarse a O(n).
- Peor caso O(n²) si muchos valores terminan en el mismo bucket.
- Hay que manejar el valor exacto 1 para que no intente acceder a un índice fuera del arreglo.

## Resumen de respuestas
| Situación | Algoritmo | Clave |
|---|---|---|
| Garantía O(n log n), poca memoria | Heap Sort | Peor caso garantizado |
| Casi ordenado y estable | Insertion Sort | Mejor caso O(n) |
| Códigos de longitud fija | Radix Sort | Pasadas estables |
| Decimales [0,1] | Bucket Sort | Distribución en cubetas |
