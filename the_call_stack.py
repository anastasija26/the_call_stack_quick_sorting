import time
import random

# 1. Рекурсивная Фибоначчи + анализ стека для n=5
def fibonacci(n):
    """Рекурсивная функция Фибоначчи."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("1. Fibonacci(5) =", fibonacci(5))
# стек: fib(5)=F(4) + F(3) = 3 + 2 = 5
#       15 вызовов(количество рекурсивных вызовов для его вычисления),
#       глубина=5, результат=5

# 2. Максимум "Разделяй и властвуй"
def find_max(arr):
    """Рекурсивный поиск максимума."""
    if len(arr) == 1:
        return arr[0]
    if len(arr) == 2:
        return max(arr[0], arr[1])
    mid = len(arr) // 2
    left_max = find_max(arr[:mid])
    right_max = find_max(arr[mid:])
    return max(left_max, right_max)

print("2. Максимум =", find_max([3, 1, 4, 1, 5, 9, 2, 6]))

# 3. QuickSort + пример
def quicksort(arr):
    """QuickSort с pivot=медиана."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

unsorted = [64, 34, 25, 12, 22, 11, 90]
print("3. QuickSort:", quicksort(unsorted))

# 4. Анализ времени выполнения
def insertion_sort(arr):
    """Сортировка вставками."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

sizes = [10, 100, 1000]
results = {'QuickSort': [], 'Вставками': []}

print("\n4. Бенчмарк (сек):")
for size in sizes:
    test_data = [random.randint(0, 10000) for _ in range(size)]
    
    # QuickSort тест
    data1 = test_data.copy()
    start = time.time()
    quicksort(data1)
    qs_time = time.time() - start
    results['QuickSort'].append(qs_time)
    
    # Insertion Sort тест  
    data2 = test_data.copy()
    start = time.time()
    insertion_sort(data2)
    ins_time = time.time() - start
    results['Вставками'].append(ins_time)
    
    print(f"n={size:5}: QS={qs_time:.4f}с, Ins={ins_time:.4f}с")

print("Итого (секунды):")
print(f"QuickSort: {results['QuickSort']}")
print(f"Вставками: {results['Вставками']}")