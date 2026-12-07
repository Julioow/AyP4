# Plantillas para responder en el parcial

## 1. Elegir un algoritmo
"Elijo **[algoritmo]** porque el enunciado indica que **[condición importante]**. Este algoritmo cumple esa condición porque **[explicación sencilla]**."

## 2. Complejidad temporal
"El algoritmo recorre **[cantidad]** elementos **[número de veces]**. Por eso su tiempo es **[O(...)]**."

Ejemplo: "Por cada uno de los n pedidos se busca en una lista de n productos. Cada búsqueda puede recorrer n elementos, por eso el tiempo es O(n²)."

## 3. Complejidad espacial
"Utiliza **[O(1)/O(n)/...]** espacio adicional porque **[variables, lista, diccionario o pila]** puede guardar **[cantidad]** información."

## 4. Estabilidad
"Es estable porque cuando dos elementos tienen la misma clave, conserva el orden relativo en el que aparecieron originalmente."

O: "No es estable en esta implementación porque puede intercambiar elementos iguales y cambiar su orden relativo."

## 5. Descartar otra opción
"No elijo **[alternativa]** porque **[razón relacionada con el enunciado]**. Aunque puede ordenar, no cumple tan bien la condición de **[estabilidad/rango/garantía/memoria]**."

## 6. Proponer una optimización
"La versión inicial repite **[búsqueda/recorrido]** dentro de otro ciclo, lo que produce **[complejidad inicial]**. Para mejorarla, guardo **[dato útil]** mientras recorro la lista una sola vez. Así el tiempo baja a **[complejidad nueva]**."

## 7. Responder código TODO
1. No cambies todo el algoritmo si solo falta completar una parte.
2. Identifica qué debe producir el bloque.
3. Respeta nombres de variables y estructura del profesor.
4. Completa la condición o actualización necesaria.
5. Prueba con lista vacía, un elemento, repetidos y un caso normal.
6. Explica en una frase qué hace tu cambio.

## Ejemplo de justificación breve
"Uso Insertion Sort porque los datos están casi ordenados y se necesita estabilidad. En ese caso puede trabajar cerca de O(n), aunque su peor caso es O(n²). Usa O(1) espacio adicional."
