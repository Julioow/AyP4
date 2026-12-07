# Cómo elegir un ordenamiento según el enunciado

No existe un algoritmo que sea el mejor para todos los casos. Lee las condiciones y decide.

## 1. Árbol de decisión rápido

1. **¿Los valores son enteros y están en un rango pequeño conocido?**  
   Considera Counting Sort. Ejemplo: prioridades de 1 a 5.
2. **¿Son números o códigos con cantidad fija de dígitos?**  
   Considera Radix Sort. Cada pasada debe ser estable.
3. **¿Son valores decimales distribuidos en un intervalo conocido, como [0,1]?**  
   Considera Bucket Sort.
4. **¿Se necesita estabilidad y buen rendimiento O(n log n) garantizado?**  
   Merge Sort.
5. **¿Se exige O(n log n) en el peor caso y se puede modificar el arreglo?**  
   Heap Sort.
6. **¿La lista está casi ordenada y es pequeña, o se necesita estabilidad con pocos elementos?**  
   Insertion Sort.
7. **¿El problema es sencillo y no exige rendimiento alto?**  
   Bubble o Selection pueden servir, pero normalmente son O(n²).

## 2. Tabla para comparar

| Algoritmo | Mejor | Promedio | Peor | Estable | Espacio auxiliar típico |
|---|---:|---:|---:|---|---:|
| Bubble con bandera | O(n) | O(n²) | O(n²) | Sí | O(1) |
| Selection | O(n²) | O(n²) | O(n²) | No, versión común | O(1) |
| Insertion | O(n) | O(n²) | O(n²) | Sí | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | Sí | O(n) |
| Quick | O(n log n) | O(n log n) | O(n²) | No, versión común | Pila O(log n) promedio; O(n) peor |
| Heap | O(n log n) | O(n log n) | O(n log n) | No | O(1) iterativo; pila si recursivo |
| Counting | O(n+k) | O(n+k) | O(n+k) | Sí, implementación acumulada estable | O(n+k) |
| Radix | O(d(n+b)) | O(d(n+b)) | O(d(n+b)) | Sí, si cada pasada lo es | O(n+b) |
| Bucket | Esperado O(n+k) | Depende distribución | O(n²) | Depende de cómo se ordenen los buckets | O(n+k) |

Aquí k representa el rango o número de buckets, d la cantidad de dígitos y b la base.

## 3. Estabilidad: qué significa
Un algoritmo es estable si dos elementos que tienen la misma clave conservan entre sí el orden en que aparecían originalmente.

Ejemplo: Ana tiene nota 4.0 y Luis tiene nota 4.0. Si Ana estaba antes de Luis, un ordenamiento estable los deja en ese mismo orden relativo.

La estabilidad importa cuando se ordena por una clave y se quiere conservar un orden anterior en caso de empate.

## 4. Casos que suelen aparecer en preguntas

### Prioridades de 1 a 5
Counting Sort es buena opción porque el rango es pequeño. Si se exige conservar el orden de llegada en empates, usa la versión estable con conteos acumulados y salida hacia atrás.

### Muchos registros y se exige estabilidad
Merge Sort: O(n log n) garantizado y estable. Cuesta O(n) memoria adicional.

### Códigos de longitud fija
Radix Sort: procesa dígito por dígito. Para que el resultado final sea correcto, cada pasada debe ser estable. Si los códigos pueden comenzar por cero, guárdalos como cadenas.

### Decimales entre 0 y 1
Bucket Sort: distribuye los valores en cubetas y ordena cada cubeta. Funciona bien cuando los datos están razonablemente distribuidos. Si todos caen en la misma cubeta, el peor caso puede ser O(n²).

### Datos casi ordenados
Insertion Sort puede acercarse a O(n), porque mueve pocos elementos.

## 5. Justificación completa
Al responder, menciona:
- algoritmo elegido;
- condición del enunciado que lo hace adecuado;
- complejidad temporal relevante (normalmente peor caso si piden garantía);
- espacio auxiliar;
- estabilidad si importa;
- por qué una alternativa no cumple o es menos conveniente.
