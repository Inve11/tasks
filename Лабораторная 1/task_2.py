# TODO Найдите количество книг, которое можно разместить на дискете
disk = 1.44
lists_in_book = 100
strings_on_list = 50
simbols_in_string = 25
bite_in_simbol = 4
bites_for_book = lists_in_book * strings_on_list * simbols_in_string * bite_in_simbol
quantity_of_books = disk * 1024 * 1024 // bites_for_book
print("Количество книг, помещающихся на дискету:", int(quantity_of_books))
