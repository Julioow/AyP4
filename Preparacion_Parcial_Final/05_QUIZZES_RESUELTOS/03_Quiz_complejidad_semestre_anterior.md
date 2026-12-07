# Quiz de complejidad — semestre anterior

## 1. Acceso a extremos de una lista
Acceder a una posición conocida, como `lista[0]` o `lista[-1]`, cuesta **O(1)**. No hay que recorrer todos los elementos.

## 2. Bucle que duplica i
Si empieza en 1 y multiplica i por 2 en cada vuelta, el número de iteraciones es **O(log n)**: 1, 2, 4, 8, 16...

## 3. Dos ciclos anidados
Si cada ciclo puede recorrer n elementos, el total es n·n: **O(n²)**.

## 4. Diccionario de frecuencias
Recorrer n elementos y actualizar un diccionario cuesta **O(n) promedio**. Si todos los elementos son diferentes, el diccionario puede almacenar n claves: espacio **O(n)**.

## 5. Recurrencia T(n)=2T(n-1)+O(1)
Cada llamada produce dos llamadas del tamaño anterior. El árbol de llamadas crece exponencialmente: **O(2^n)**.

## 6. Eliminar duplicados usando not in sobre una lista
- Mejor caso: si todos los elementos son iguales, después del primero cada elemento ya se encuentra al principio de la lista resultado; puede ser O(n).
- Peor caso: si todos son distintos, cada comprobación recorre una lista que va creciendo. La suma 1+2+...+(n-1) produce **O(n²)**.
- Con un conjunto auxiliar, el tiempo esperado puede bajar a O(n), con espacio O(n).

## 7. Bubble Sort con bandera
Con una bandera que detecta si hubo intercambios, si la lista ya está ordenada termina tras una pasada: mejor caso **O(n)**. Peor caso **O(n²)**.

Sin bandera de terminación anticipada, incluso una lista ordenada realiza las pasadas previstas: **O(n²)**.

## 8. Frecuencia lenta y frecuencia con diccionario
- Buscar cuántas veces aparece cada valor recorriendo la lista para cada elemento: O(n²).
- Construir un diccionario en un solo recorrido: O(n) promedio.

**Idea principal:** reemplazar búsquedas repetidas en listas por consultas promedio O(1) en un diccionario o conjunto, cuando sea apropiado.
