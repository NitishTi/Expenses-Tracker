import argparse
import shlex

ji = 1500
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

    udhari = (i["amount"] for i in x if i["name"] != "c/s")

    return sum(udhari)



def calc_inc():
    amnt = 0
    
    amnt = (i["amount"] for i in x if i["name"] == "c/s")

    return sum(amnt)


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


def main():
    while True:
        try:
            user_input = input('> ')
            args = parser.parse_args(shlex.split(user_input))
            if args.command == 'add':
                add_inc(args.name, args.qty, args.rate)
            elif args.command == 'show':
                print(show_inc())
            elif args.command == 'calculate':
                print('Total Cash Sales: ', calc_inc())
            elif args.command == 'udhari':
                print('Total Udhari Sales: ', udhari())
            elif args.command == 'exit':
                break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    main()







