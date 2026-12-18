# TODO Напишите функцию find_common_participants
def find_common_participants(a, b, c=","):
    group_a= set(a.split(c))
    group_b= set(b.split(c))
    common_participants = group_a.intersection(group_b)
    common_sorted = sorted(common_participants)
    return common_sorted


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"
common = find_common_participants(participants_first_group, participants_second_group, "|")
# # TODO Провеьте работу функции с разделителем отличным от запятой
print(f"Общие участники '{common}'")
