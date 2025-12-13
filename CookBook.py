class CookBook:
    def __init__(self):
        self.cook_book = {}

    def read_cook_book(self, file_path: str):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                while True:
                    dish_name = file.readline().strip()
                    # Если вместо названия блюда пустота - дошли до конца
                    if not dish_name:
                        break
                    # Считываем в следующей строке количество ингридиентов
                    try:
                        ingredients_count = int(file.readline().strip())
                    except ValueError:
                        break
                    # Собираем рецепт
                    ingredients = []
                    for _ in range(ingredients_count):
                        ingredient_str = file.readline().strip()
                        name, cnt, measure = ingredient_str.split(' | ')
                        ingredients.append({
                            'ingredient_name': name,
                            'quantity': cnt,
                            'measure': measure})
                    # Добавляем рецепт в словарь кулинарной книги
                    self.cook_book[dish_name] = ingredients
                    # Читаем пустую строку после рецепта
                    file.readline()
            file.close()
            return self.cook_book
        except FileNotFoundError:
            return "Файл не найден"

    def __str__(self):
        cb_str = ""
        if self.cook_book:
            for dish, ingredients in self.cook_book.items():
                cb_str += f"Блюдо: {dish}\n"
                for ing in ingredients:
                    cb_str += f"  {ing['ingredient_name']}: {ing['quantity']} {ing['measure']}\n"
                cb_str += "\n"
        else:
            cb_str = "Кулинарная книга пуста :( "

        return cb_str

    def get_shop_list_by_dishes(self, dishes: list, persons_count: int):
        shop_list = {}
        for dish in dishes:
            if self.cook_book[dish]:
                for ingr in self.cook_book[dish]:
                    if ingr['ingredient_name'] in shop_list:
                        shop_list[ingr['ingredient_name']]['quantity'] += int(ingr['quantity']) * persons_count
                    else:
                        shop_list[ingr['ingredient_name']] = {'measure': ingr['measure'],
                                                              'quantity': int(ingr['quantity']) * persons_count}

        return shop_list
