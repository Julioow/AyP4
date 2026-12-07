# Errores frecuentes que pueden costar puntos

1. **Decir O(n²) porque hay dos ciclos.** Comprueba si están anidados. Dos ciclos separados pueden ser O(n).
2. **Olvidar el tamaño de la segunda estructura.** Si hay m pedidos y n elementos de inventario, escribe O(mn), no inventes que ambos tamaños son iguales.
3. **Confundir tiempo y espacio.** Un algoritmo puede tardar O(n log n) y usar O(n) memoria.
4. **Decir que todo ordenamiento rápido es estable.** La estabilidad depende de la implementación.
5. **Decir que Counting Sort sirve para cualquier número.** Es conveniente cuando el rango de claves es pequeño.
6. **Olvidar estabilidad en Radix Sort.** Cada pasada debe ser estable.
7. **No manejar el valor 1 en Bucket Sort [0,1].** El índice calculado puede quedar fuera del arreglo; limita el índice al último bucket.
8. **Convertir códigos con ceros iniciales a enteros.** Se pierden los ceros. Para identificadores, usa cadenas si el enunciado lo permite.
9. **Usar el mejor caso cuando piden garantía.** Lee si piden mejor, promedio o peor caso.
10. **Modificar más código del necesario.** Si el profesor da una implementación, conserva su estructura y cambia solo lo requerido.
11. **No explicar la elección.** El nombre del algoritmo sin justificarlo suele ser insuficiente.
12. **Ignorar restricciones de memoria o estabilidad.** Son condiciones del problema, no detalles opcionales.
