from CookBook import CookBook

cb = CookBook()
cb.read_cook_book('Data/recipes.txt')

print("Кулинарная книга:")
print(cb.cook_book)

shop_list = cb.get_shop_list_by_dishes(['Омлет', 'Запеченный картофель'], 2)

print("Список покупок:")
print(shop_list)
