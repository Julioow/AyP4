"""Implementaciones de referencia para estudiar y adaptar al código del profesor.
Los nombres y firmas pueden cambiar según el enunciado.
"""

def bubble_sort(a):
    n = len(a)
    for i in range(n):
        cambio = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                cambio = True
        if not cambio:
            break
    return a


def selection_sort(a):
    n = len(a)
    for i in range(n):
        menor = i
        for j in range(i + 1, n):
            if a[j] < a[menor]:
                menor = j
        a[i], a[menor] = a[menor], a[i]
    return a


def insertion_sort(a):
    for i in range(1, len(a)):
        actual = a[i]
        j = i - 1
        while j >= 0 and a[j] > actual:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = actual
    return a


def merge_sort(a):
    if len(a) <= 1:
        return a
    medio = len(a) // 2
    izquierda = merge_sort(a[:medio])
    derecha = merge_sort(a[medio:])
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        # <= conserva estabilidad cuando las claves empatan
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def heapify(a, n, i):
    mayor = i
    izq = 2 * i + 1
    der = 2 * i + 2
    if izq < n and a[izq] > a[mayor]:
        mayor = izq
    if der < n and a[der] > a[mayor]:
        mayor = der
    if mayor != i:
        a[i], a[mayor] = a[mayor], a[i]
        heapify(a, n, mayor)


def heap_sort(a):
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)
    for fin in range(n - 1, 0, -1):
        a[0], a[fin] = a[fin], a[0]
        heapify(a, fin, 0)
    return a


def counting_sort(a, maximo=None):
    """Para enteros no negativos. Versión estable."""
    if not a:
        return a
    if maximo is None:
        maximo = max(a)
    conteo = [0] * (maximo + 1)
    for x in a:
        conteo[x] += 1
    for i in range(1, len(conteo)):
        conteo[i] += conteo[i - 1]
    salida = [0] * len(a)
    for x in reversed(a):
        conteo[x] -= 1
        salida[conteo[x]] = x
    return salida


def counting_sort_por_digito(a, exp, base=10):
    """Una pasada estable de Radix LSD para enteros no negativos."""
    conteo = [0] * base
    salida = [0] * len(a)
    for x in a:
        digito = (x // exp) % base
        conteo[digito] += 1
    for i in range(1, base):
        conteo[i] += conteo[i - 1]
    for x in reversed(a):
        digito = (x // exp) % base
        conteo[digito] -= 1
        salida[conteo[digito]] = x
    return salida


def radix_sort(a, base=10):
    if not a:
        return a
    if min(a) < 0:
        raise ValueError("Esta versión trabaja con enteros no negativos")
    exp = 1
    maximo = max(a)
    while maximo // exp > 0:
        a = counting_sort_por_digito(a, exp, base)
        exp *= base
    return a


def bucket_sort(valores, cantidad_buckets=None):
    """Versión para números en [0, 1]. Devuelve una nueva lista."""
    n = len(valores)
    if n == 0:
        return []
    if any(x < 0 or x > 1 for x in valores):
        raise ValueError("Todos los valores deben estar entre 0 y 1")
    if cantidad_buckets is None:
        cantidad_buckets = n
    buckets = [[] for _ in range(cantidad_buckets)]
    for x in valores:
        indice = min(int(x * cantidad_buckets), cantidad_buckets - 1)
        buckets[indice].append(x)
    resultado = []
    for bucket in buckets:
        bucket.sort()
        resultado.extend(bucket)
    return resultado


if __name__ == "__main__":
    ejemplo = [7, 3, 5, 3, 9, 1]
    print("Bubble:", bubble_sort(ejemplo.copy()))
    print("Selection:", selection_sort(ejemplo.copy()))
    print("Insertion:", insertion_sort(ejemplo.copy()))
    print("Merge:", merge_sort(ejemplo.copy()))
    print("Heap:", heap_sort(ejemplo.copy()))
    print("Counting:", counting_sort(ejemplo.copy()))
    print("Radix:", radix_sort(ejemplo.copy()))
    print("Bucket:", bucket_sort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94]))
