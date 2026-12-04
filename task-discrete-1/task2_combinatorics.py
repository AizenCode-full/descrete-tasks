import math
from itertools import combinations

switches = [f"Switch_{i}" for i in range(1, 9)]   # 8 коммутаторов
routers = [f"Router_{i}" for i in range(1, 6)]    # 5 маршрутизаторов
all_devices = switches + routers                  # 13 устройств

ans_1 = math.comb(len(all_devices), 4)
ans_2 = math.comb(len(switches), 2) * math.comb(len(routers), 2)
ans_3 = ans_1 - math.comb(len(switches), 4)
ans_4 = ans_2 * math.factorial(4)

print("=== Результаты расчёта (Задача 2: Комбинаторика) ===")
print(f"1. Всего способов выбрать 4 устройства: {ans_1}")
print(f"2. Ровно 2 коммутатора и 2 маршрутизатора: {ans_2}")
print(f"3. Хотя бы один маршрутизатор: {ans_3}")
print(f"4. Назначений 4 ролей для набора из п.2: {ans_4}")

# Прямая проверка перебором через itertools
valid_sets = [
    c for c in combinations(all_devices, 4)
    if sum(1 for item in c if item.startswith("Router")) >= 1
]
print(f"[Проверка itertools]: найдено {len(valid_sets)} наборов с >=1 маршрутизатором.")
