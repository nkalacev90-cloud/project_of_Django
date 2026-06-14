def find_index_by_name(array, target_name):
    for index, sublist in enumerate(array):
        if target_name in sublist:
            return index
    return -1  # Возвращаем -1, если элемент не найден

# Пример использования
airports = [['Хамад'], ['Сент-Экзюпери'], ['Марракеш-Менара', 'ty'],
             ["О'Хара"], ['Дасин', 'Гейдар Алиев'], ['Инчхон', 'Марракеш-Менара']]

print(find_index_by_name(airports, 'Хамад'))  # 0
print(find_index_by_name(airports, 'Марракеш-Менара'))  # 2 (первое вхождение)
print(find_index_by_name(airports, 'Инчхон'))  # 5
print(find_index_by_name(airports, 'Неизвестный'))  # -1
print(find_index_by_name(airports, 'ty'))
