from datetime import date
import income


expenses_lst = []


def add_expenses(cate:str, des:str, amnt:int) -> None:

    expenses = {
        'date' : date.today().strftime('%d-%m-%y'),
        'category' : cate,
        'description' : des,
        'amount' : amnt
    }

    expenses_lst.append(expenses)


def show_expenses():
    print(expenses_lst)




def show_savedinc():
    inc = total_amnt()
    print(inc)



def total_amnt():
    a = income.calc_inc()
    total = 0
    for exp in expenses_lst:
        total += exp['amount']

    total = a - total

    return total




add_expenses('food','lunch',150)
add_expenses('sport','badminton',300)
add_expenses('vehcile-repair','bike',500)
add_expenses('health','medicine',400)
add_expenses('cia','amnt',15000)

#print(income.calc_inc())
#show_expenses()
#show_savedinc()
