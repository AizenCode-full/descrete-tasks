import math
from itertools import combinations
import matplotlib.pyplot as plt


switches = [f"Switch_{i}" for i in range(1, 9)]   
routers = [f"Router_{i}" for i in range(1, 6)]    
all_devices = switches + routers                  


ans_1 = math.comb(len(all_devices), 4)


ans_2 = math.comb(len(switches), 2) * math.comb(len(routers), 2)


only_switches = math.comb(len(switches), 4)
ans_3 = ans_1 - only_switches


roles_count = math.factorial(4)
ans_4 = ans_2 * roles_count

print("=== Результаты расчёта по комбинаторике ===")
print(f"1. Всего способов выбрать 4 устройства: {ans_1}")
print(f"2. Ровно 2 коммутатора и 2 маршрутизатора: {ans_2}")
print(f"3. Хотя бы один маршрутизатор: {ans_3}")
print(f"4. Назначений 4 ролей для набора из п.2: {ans_4}")


valid_sets = [
    comb for comb in combinations(all_devices, 4)
    if sum(1 for d in comb if d.startswith("Router")) >= 1
]
print(f"\n[Проверка перебором itertools]: найдено {len(valid_sets)} наборов с >=1 маршрутизатором.")


categories = [
    'Все сочетания\nC(13, 4)',
    'Хотя бы 1\nмаршрутизатор',
    '2 коммутатора +\n2 маршрутизатора',
    'Только коммутаторы\nC(8, 4)'
]
values = [ans_1, ans_3, ans_2, only_switches]
colors = ['#457b9d', '#2a9d8f', '#e9c46a', '#e76f51']

plt.figure(figsize=(8, 5))
bars = plt.bar(categories, values, color=colors, edgecolor='#1d3557', width=0.55)
plt.title('Сравнение количества способов выбора 4 сетевых устройств', fontsize=12, fontweight='bold')
plt.ylabel('Количество комбинаций', fontsize=10)
plt.ylim(0, max(values) + 100)
plt.grid(axis='y', linestyle='--', alpha=0.5)


for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, height + 15, f'{height}',
             ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.show()
