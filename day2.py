def count_words(filename):
    cnt = {}
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            new_text = file.read()
            new_text = new_text.lower()
            new_text = new_text.split()
            for i in new_text:
                new_text1 = i.strip('?.!,:…')
                if i in cnt:
                    cnt[new_text1] += 1
                else:
                    cnt[new_text1] = 1
            return cnt
    except FileNotFoundError:
        print('Файл с таким именем не найден!. Проверьте имя')
        return {}
    

example = count_words(input('Введите название файла:'))
print("Всего слов в файле: ", example)

