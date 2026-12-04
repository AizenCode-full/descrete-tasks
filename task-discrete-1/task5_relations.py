A = [1, 2, 3, 4, 5, 6]

# 1. Формируем множество пар отношения R: (a - b) % 3 == 0
R = {(a, b) for a in A for b in A if (a - b) % 3 == 0}

# 2. Проверка свойств
is_reflexive = all((a, a) in R for a in A)
is_symmetric = all((b, a) in R for (a, b) in R)
is_antisymmetric = all(a == b for (a, b) in R if (b, a) in R)
is_transitive = all((a, c) in R for (a, b) in R for (b2, c) in R if b == b2)

print("=== Результаты расчёта (Задача 5: Бинарные отношения) ===")
print(f"1. Пары отношения R ({len(R)} шт.):\n   {sorted(R)}")
print("\n2. Свойства отношения:")
print(f"   Рефлексивность:     {is_reflexive}")
print(f"   Симметричность:     {is_symmetric}")
print(f"   Антисимметричность: {is_antisymmetric}")
print(f"   Транзитивность:     {is_transitive}")

# 3. Классы эквивалентности
if is_reflexive and is_symmetric and is_transitive:
    classes = []
    visited = set()
    for a in A:
        if a not in visited:
            eq_class = sorted([b for b in A if (a, b) in R])
            classes.append(eq_class)
            visited.update(eq_class)
    print(f"\n3. Отношение является эквивалентностью. Фактор-множество A/R: {classes}")

# 4. Матрица отношения и её композиция (булево произведение)
n = len(A)
M = [[1 if (A[i], A[j]) in R else 0 for j in range(n)] for i in range(n)]
M_comp = [[int(any(M[i][k] and M[k][j] for k in range(n))) for j in range(n)] for i in range(n)]

print("\n4. Матрица отношения M (6x6):")
for row in M:
    print("  ", row)
print(f"   Матрица композиции (M * M) совпадает с M? -> {M == M_comp}")
