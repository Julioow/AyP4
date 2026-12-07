# Guía rápida: si te piden esto, haz esto

## 1. Te dan un código y preguntan cuánto tarda

Primero mira los ciclos:

| Lo que ves | Qué significa | Respuesta típica |
|---|---|---|
| Una acción, como `lista[0]` | No depende del tamaño | `O(1)` |
| Un ciclo que recorre la lista | Una vuelta por elemento | `O(n)` |
| Un ciclo dentro de otro, ambos recorren n | Por cada elemento se revisan todos | `O(n²)` |
| `i *= 2` o dividir entre 2 | Va duplicando o partiendo a la mitad | `O(log n)` |
| Búsqueda binaria | Cada paso descarta media lista | `O(log n)` |

**Pasos para responder:**
1. Di qué significa cada letra: por ejemplo, n = elementos de bodega y m = pedidos.
2. Cuenta cuántas veces se repite cada ciclo.
3. Si hay uno dentro de otro, multiplica.
4. Si están uno después del otro, suma y conserva el término que más crece.
5. Explica en una frase por qué.

Ejemplos:
- Dos recorridos separados: n+n = 2n → O(n).
- Dos ciclos anidados: n×n → O(n²).
- m búsquedas binarias en una lista de tamaño n: O(m log n).

## 2. Te piden mejorar un código lento

1. Encuentra qué trabajo se repite.
2. Mira si puedes guardar un dato que ya calculaste.
3. Intenta evitar comparar todos los pares.
4. Escribe la nueva solución.
5. Explica por qué hace menos recorridos.

Ejemplo: para hallar la mayor ganancia de compra/venta, no compares todos los días entre sí. Guarda el precio mínimo que has visto y calcula cuánto ganarías vendiendo hoy. Así pasas de O(n²) a O(n).

## 3. Te piden escoger un ordenamiento

Busca estas pistas en el enunciado:

| Si el problema dice… | Escoge… | ¿Por qué? |
|---|---|---|
| Prioridades de 1 a 5 | Counting Sort estable | Hay muy pocos valores posibles |
| Códigos de 12 o 13 dígitos | Radix Sort | Ordena dígito por dígito |
| Datos casi ordenados | Insertion Sort | Aprovecha que casi todo está en su sitio |
| Muchos datos, tiempo predecible y empates conservados | Merge Sort | O(n log n) y estable |
| Garantía O(n log n), estabilidad no importa | Heap Sort | Mantiene ese tiempo incluso en el peor caso |
| Decimales entre 0 y 1 repartidos uniformemente | Bucket Sort | Reparte los valores en grupos |

Después justifica con: algoritmo elegido, pista del enunciado, tiempo, memoria y estabilidad.

## 4. ¿Qué significa estable?

Si dos personas tienen la misma nota, un ordenamiento estable conserva cuál apareció primero. Si el enunciado dice “respetar orden de llegada” o “conservar el orden original en empates”, necesitas estabilidad.

Son estables: Bubble, Insertion, Merge, Counting (si está implementado de forma estable) y Radix (si cada paso es estable).

No son estables en sus versiones normales: Selection, Heap y Quick.

## 5. Si preguntan por memoria (espacio)

Pregúntate: ¿qué cosas nuevas guarda el programa?
- Unas pocas variables: O(1).
- Otra lista que puede crecer con n: O(n).
- Una tabla según el rango k: O(k) o O(n+k).
- Funciones recursivas: cuenta también las llamadas pendientes.

No confundas tiempo con memoria. Un programa puede tardar O(n²) y usar solo O(1) de memoria extra.

## 6. Por qué descartar otros algoritmos

- Bubble / Selection: O(n²), lentos con listas grandes.
- Insertion: excelente si está casi ordenada, pero O(n²) en el peor caso.
- Quick: suele ser rápido, pero puede llegar a O(n²).
- Counting: no conviene si el rango de números es gigantesco.
- Bucket: depende de que los datos queden bien repartidos; si caen en un solo grupo puede ser lento.
- Heap: no conserva el orden de los empates.
- Merge: usa memoria extra O(n), aunque es estable y predecible.

## 7. Frases para escribir en el parcial

**Elección:** “Escogería ___ porque el enunciado indica ___. Este algoritmo sirve porque ___.”

**Tiempo:** “Tarda ___ porque recorre/divide los datos de esta manera: ___.”

**Espacio:** “Usa ___ de memoria extra porque crea ___.”

**Estabilidad:** “Es estable porque conserva el orden original de los elementos que tienen la misma clave.”

**Optimización:** “La versión anterior repetía ___. La nueva guarda ___ y recorre la entrada una vez; por eso mejora de O(n²) a O(n).”
