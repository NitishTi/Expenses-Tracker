import argparse
import shlex
x = []
def add_inc(name,qty,rate):
    y = {
        'name' : name,
        'qty' : qty,
        'rate' : rate,
        'amount' : qty * rate
    }
    x.append(y)

def show_inc():
    n = input('enter n:' )
    if n == 'c/s':
        cash_sales = filter(lambda a: a['name'] == 'c/s', x)
        return('Cash Sales: ', list(cash_sales))
    else:
        udhari = filter(lambda a: a['name'] != 'c/s', x)
        return('Udhari Sales: ', list(udhari))

def udhari():
    udhari = 0

    udhari = sum(map(lambda i : i['qty'] * i['rate'], filter(lambda i : i['name'] != 'c/s',x)))

    return udhari



def calc_inc():
    amnt = 0
    
    amnt = sum(map(lambda i : i['qty'] * i['rate'], filter(lambda i : i['name'] == 'c/s',x)))


    return amnt


parser = argparse.ArgumentParser(description='Adding Income')

sub_parser = parser.add_subparsers(dest='command', required=True) 

parser_add = sub_parser.add_parser('add')
parser_add.add_argument('name',help='name')
parser_add.add_argument('qty',type=int,help='num')
parser_add.add_argument('rate',type=int,help='rat')

sub_parser.add_parser('show')

sub_parser.add_parser('calculate')

sub_parser.add_parser('udhari')

sub_parser.add_parser('exit')




while True:
    

    command = input('enter command: ')

    args = parser.parse_args(shlex.split(command))

    if args.command == 'add':
        add_inc(args.name, args.qty, args.rate)
    elif args.command == 'show':
        if x != []:
            print(show_inc())
        else:
            print('Please Add something')
    elif args.command == 'calculate':
        print(calc_inc())
    elif args.command == 'udhari':
        print(udhari())
    elif args.command == 'exit':
        break
    else:
        print('Invalid Command')







