def parse_recipes(file_path):
    cook_book = {}

    with open(file_path, 'r', encoding='utf-8') as file:
        lines = [line.rstrip('\n') for line in file.readlines()]

    i = 0
    while i < len(lines):
        if not lines[i]:
            i += 1
            continue

        dish_name = lines[i].strip()
        i += 1

        if i >= len(lines):
            break
        num_ingredients = int(lines[i])
        i += 1

        ingredients = []
        for _ in range(num_ingredients):
            if i >= len(lines):
                break
            ingredient_line = lines[i]
            i += 1

            parts = ingredient_line.split('|')
            if len(parts) >= 3:
                ingredient_name = parts[0].strip()
                quantity = int(parts[1].strip())
                measure = parts[2].strip()

                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': quantity,
                    'measure': measure
                })

        cook_book[dish_name] = ingredients

    return cook_book

cook_book = parse_recipes('SortList.txt')

print(cook_book)


def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                ingredient_name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']

                if ingredient_name in shop_list:
                    shop_list[ingredient_name]['quantity'] += quantity
                else:
                    shop_list[ingredient_name] = {
                        'measure': measure,
                        'quantity': quantity
                    }
        else:
            print(f"Предупреждение: блюдо '{dish}' не найдено в кулинарной книге")

    return shop_list

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 3)

print(result)