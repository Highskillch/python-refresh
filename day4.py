class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def info(self):
        answer = str(f'Книга: {self.title}, атвор {self.author}.')
        return(answer)























class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            raise ValueError('Недостаточно средств')

    def get_balance(self):
        answer2 = (f'Ваш баланс: {self.balance}')
        return(answer2)
                   
account1 = BankAccount('Вадя')
account1.deposit(100)
account1.withdraw(500)
print(account1.get_balance())
        




'book1 = Book(Моя борьба (Дзюдо), Вадя Бакин)'
'book2 = Book(Его борьба (Не дзюдо), Взадя Собакин'

'print(book1.info())'
'print(book2.info())'
