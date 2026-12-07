# Implementaciones para consultar y adaptar en el parcial.
# Las funciones devuelven una lista nueva y no modifican la original.

def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                intercambio = True
        if not intercambio:
            break
    return arr


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        actual = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > actual:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = actual
    return arr


def selection_sort(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        menor = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[menor]:
                menor = j
        arr[i], arr[menor] = arr[menor], arr[i]
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr.copy()
    mitad = len(arr) // 2
    izquierda = merge_sort(arr[:mitad])
    derecha = merge_sort(arr[mitad:])
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:  # <= ayuda a conservar estabilidad
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def heap_sort(arr):
    arr = arr.copy()
    n = len(arr)

    def heapify(tam, i):
        mayor = i
        izq = 2 * i + 1
        der = 2 * i + 2
        if izq < tam and arr[izq] > arr[mayor]:
            mayor = izq
        if der < tam and arr[der] > arr[mayor]:
            mayor = der
        if mayor != i:
            arr[i], arr[mayor] = arr[mayor], arr[i]
            heapify(tam, mayor)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for fin in range(n - 1, 0, -1):
        arr[0], arr[fin] = arr[fin], arr[0]
        heapify(fin, 0)
    return arr


def quick_sort(arr):
    arr = arr.copy()

    def ordenar(inicio, fin):
        if inicio >= fin:
            return
        pivote = arr[fin]
        i = inicio - 1
        for j in range(inicio, fin):
            if arr[j] <= pivote:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        pos = i + 1
        arr[pos], arr[fin] = arr[fin], arr[pos]
        ordenar(inicio, pos - 1)
        ordenar(pos + 1, fin)

    ordenar(0, len(arr) - 1)
    return arr


def counting_sort(arr):
    if not arr:
        return []
    minimo, maximo = min(arr), max(arr)
    conteo = [0] * (maximo - minimo + 1)
    for numero in arr:
        conteo[numero - minimo] += 1
    resultado = []
    for i, cantidad in enumerate(conteo):
        resultado.extend([i + minimo] * cantidad)
    return resultado


def radix_sort_codigos(codigos):
    """Ordena códigos numéricos de igual longitud como texto, conservando ceros."""
    if not codigos:
        return []
    resultado = codigos.copy()
    largo = len(resultado[0])
    for posicion in range(largo - 1, -1, -1):
        grupos = [[] for _ in range(10)]
        for codigo in resultado:
            grupos[int(codigo[posicion])].append(codigo)
        resultado = [codigo for grupo in grupos for codigo in grupo]
    return resultado


def bucket_sort(valores):
    """Para valores entre 0 y 1, incluyendo el 1."""
    if not valores:
        return []
    n = len(valores)
    grupos = [[] for _ in range(n)]
    for valor in valores:
        indice = min(int(valor * n), n - 1)
        grupos[indice].append(valor)
    resultado = []
    for grupo in grupos:
        grupo.sort()
        resultado.extend(grupo)
    return resultado
