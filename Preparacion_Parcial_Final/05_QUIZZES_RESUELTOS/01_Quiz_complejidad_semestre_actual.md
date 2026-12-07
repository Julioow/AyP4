# Quiz de complejidad — semestre actual

## 1. resumen_ventas(ventas)
**Respuesta: O(n).**

Aunque el código encuentra tres máximos mediante tres recorridos, el número de recorridos es fijo. Cada recorrido cuesta O(n), entonces O(n)+O(n)+O(n)=O(3n), que se simplifica a **O(n)**. No es O(n²), porque los tres recorridos no están anidados.

## 2. verificar_inventario(codigos_bodega, codigos_pedido)
**Respuesta: O(m·n)** si se busca cada código del pedido dentro de una lista de bodega.

- m: cantidad de códigos pedidos.
- n: cantidad de códigos en bodega.
- Una búsqueda lineal puede costar O(n).
- Se repite para m pedidos.
- Total: O(mn).

**Mejora:** convertir los códigos de bodega en un conjunto o diccionario. Construirlo cuesta O(n) promedio y consultar los m pedidos O(m) promedio. Total esperado: **O(n+m)**.

## 3. clientes_nuevos
**Respuesta: O(n·m)** cuando por cada pedido se revisa una lista de clientes antiguos usando búsqueda lineal. Si n es el número de pedidos y m el tamaño de la lista de clientes antiguos, el costo es n búsquedas de hasta m elementos.

**Mejora:** guardar los clientes antiguos en un conjunto. La pertenencia pasa a O(1) promedio y el proceso queda O(n+m) promedio, contando la construcción del conjunto.

## 4. Optimizar la mayor ganancia
Una solución que para cada día vuelve a buscar el precio mínimo anterior puede hacer O(n²).

**Solución lineal:** mantener el precio mínimo visto y la mejor ganancia:
```python
def mayor_ganancia(precios):
    if len(precios) < 2:
        return 0
    minimo = precios[0]
    mejor = 0
    for precio in precios[1:]:
        ganancia = precio - minimo
        if ganancia > mejor:
            mejor = ganancia
        if precio < minimo:
            minimo = precio
    return mejor
```
Tiempo: **O(n)** porque hace un recorrido. Espacio adicional: **O(1)** porque solo conserva dos variables.

## 5. Casos de prueba recomendados
- Lista vacía o con un solo precio.
- Precios siempre descendentes: ganancia máxima 0 si no se permite vender con pérdida.
- Precios ascendentes: comprar al inicio y vender al final.
- Mínimo intermedio seguido de un precio mayor.
- Valores repetidos.

**Cómo justificar:** explica cuántas veces se recorre la lista y qué estructuras adicionales se guardan.
