# Quiz de ordenamientos — semestre anterior

## 1. Triaje con prioridades de 1 a 5 y estabilidad
**Elección: Counting Sort estable** o una organización por buckets de prioridad que conserve el orden de llegada.

- El rango de claves es pequeño: k=5.
- Tiempo: O(n+k).
- Espacio auxiliar: O(n+k) en la versión estable habitual.
- Estabilidad: necesaria para que pacientes con igual prioridad mantengan el orden de llegada.

Para Counting Sort estable:
1. Cuenta cuántos elementos hay de cada prioridad.
2. Convierte los conteos en posiciones acumuladas.
3. Recorre la entrada de derecha a izquierda y coloca cada elemento en la salida.
4. Disminuye la posición acumulada usada.

## 2. Ranking de productos: dos millones, rating decimal, estabilidad y predictibilidad
**Elección: Merge Sort.**

- Tiempo O(n log n) en todos los casos.
- Es estable en la implementación que, al empatar, toma primero el elemento de la mitad izquierda (`<= `).
- Espacio auxiliar O(n).
- Adecuado cuando se necesita rendimiento predecible y estabilidad.

Quick Sort no es estable en su versión común y su peor caso es O(n²). Heap Sort ofrece garantía O(n log n), pero no estabilidad.

## 3. Códigos EAN-13, diez millones de registros
**Elección: Radix Sort LSD base 10**, si todos los códigos tienen longitud fija de 13 dígitos.

- n = 10.000.000.
- d = 13.
- b = 10.
- Tiempo: O(d(n+b)).
- Cada pasada debe ser estable.
- Counting Sort directo por el valor completo no es adecuado: el rango posible es enorme y la estructura de conteo sería demasiado grande.

**Importante:** los códigos son identificadores, no cantidades para operar. Si hay ceros iniciales, deben conservarse como cadenas de 13 caracteres.

## Tabla final
| Problema | Respuesta | Razón |
|---|---|---|
| Prioridades 1–5, mantener llegada | Counting estable | Rango pequeño + estabilidad |
| Millones de ratings, estabilidad y garantía | Merge Sort | O(n log n) garantizado y estable |
| EAN-13 de longitud fija | Radix LSD | Procesa dígitos, pasadas estables |
