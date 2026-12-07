# Ordenamientos y quizzes resueltos

## Tabla rápida

| Algoritmo | Mejor | Promedio | Peor | Estable |
|---|---:|---:|---:|---|
| Bubble con bandera | O(n) | O(n²) | O(n²) | Sí |
| Insertion | O(n) | O(n²) | O(n²) | Sí |
| Selection | O(n²) | O(n²) | O(n²) | No |
| Merge | O(n log n) | O(n log n) | O(n log n) | Sí |
| Heap | O(n log n) | O(n log n) | O(n log n) | No |
| Quick | O(n log n) | O(n log n) | O(n²) | No |
| Counting | O(n+k) | O(n+k) | O(n+k) | Puede serlo |
| Radix | O(d(n+b)) | O(d(n+b)) | O(d(n+b)) | Sí, si cada paso es estable |
| Bucket | Depende | Esperado cercano a O(n+k) | O(n²) | Depende |

k = tamaño del rango/tabla; d = número de dígitos; b = base (10 si son dígitos decimales).

---

# Quiz de ordenamientos – semestre actual

## Caso 1. CryptoTrack

**Elección: Heap Sort.** Hay miles de transacciones aleatorias, importa que el peor caso sea eficiente y no se exige estabilidad.

- Tiempo: O(n log n), incluso en el peor caso.
- Espacio: la versión recursiva de heapify puede usar O(log n) de pila.
- Estabilidad: no.
- Quick puede llegar a O(n²); Bubble e Insertion también pueden ser O(n²).

## Caso 2. Selección de personal

**Elección esperada: Insertion Sort.** El enunciado dice que los datos pueden venir casi ordenados y se debe conservar el orden de los empates.

- Mejor tiempo: O(n) si ya está ordenada o casi ordenada.
- Peor: O(n²).
- Espacio: O(1).
- Estable: sí, si desplaza usando `>` y no `>=`.
- Matiz: si son muchísimos datos y no vienen realmente casi ordenados, Merge Sort es más seguro (O(n log n), estable).

## Caso 3. Inventario con códigos de 12 dígitos

**Elección: Radix Sort.** Ordena por cada dígito, desde el último hacia el primero.

- Tiempo: O(d(n+b)); aquí d=12 y b=10.
- Espacio: O(n+b).
- Estable si cada paso conserva el orden de los empates.
- Guardar los códigos como texto para no perder ceros iniciales.

## Caso 4. CTR decimal entre 0 y 1

**Elección: Bucket Sort.** Los valores se reparten en grupos y la distribución es más o menos uniforme.

- Tiempo esperado: cercano a O(n).
- Peor: O(n²), si casi todos caen en el mismo grupo.
- Espacio: O(n+k).
- Al calcular el grupo, limita el índice: `min(int(valor*n), n-1)`, porque el valor 1 no debe crear un índice fuera de la lista.

---

# Quiz de ordenamientos – semestre anterior

## Caso 1. Triaje hospitalario

**Elección: Counting Sort estable** (o grupos por prioridad). Hay 80.000 pacientes y solo cinco prioridades posibles (1 a 5). Debe conservarse el orden de llegada entre pacientes con igual prioridad.

- Tiempo: O(n+k), con k=5.
- Espacio: O(n+k).
- Estabilidad: sí, si se construye de forma estable.

Una forma sencilla con grupos:
```python
def ordenar_triaje(pacientes):
    grupos = {1: [], 2: [], 3: [], 4: [], 5: []}
    for paciente in pacientes:
        if not paciente["abandono"]:
            grupos[paciente["prioridad"]].append(paciente)

    resultado = []
    for prioridad in range(1, 6):
        resultado.extend(grupos[prioridad])
    return resultado
```
Al agregar pacientes a cada grupo en el orden de entrada, se conserva el orden entre prioridades iguales.

## Caso 2. Ranking de productos

**Elección: Merge Sort.** Son dos millones de productos, se ordena por rating decimal descendente, el tiempo debe ser predecible y los empates deben conservar su orden original.

- Tiempo: O(n log n) en todos los casos.
- Espacio: O(n).
- Estable: sí. En un empate, al mezclar se toma primero el elemento de la mitad izquierda.

## Caso 3. Códigos EAN-13

**Elección: Radix Sort en base 10.** Son 10 millones de códigos de 13 dígitos.

- d=13 y b=10.
- Tiempo: O(d(n+b)), aproximadamente lineal porque d es fijo.
- Espacio: O(n+b).
- Counting Sort directo no conviene: el rango total de códigos es demasiado grande para crear una tabla de todos los valores.
- Si hay ceros iniciales, tratar los códigos como texto.
