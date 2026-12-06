import argparse
import shlex
import json
import os 

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, 'income.json')

def load_data():
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            return json.load(file)
    return []

x = load_data()


def dele_file():
    try:
        os.remove(file_path)
        return "File Deleted"
    except FileNotFoundError:
        return "File does not exist."


def add_inc(name,qty,rate):
    y = {
        'name' : name,
        'qty' : qty,
        'rate' : rate,
        'amount' : qty * rate
    }
    x.append(y)
    with open(file_path, 'w') as file:
        json.dump(x, file, indent=4)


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

sub_parser.add_parser('delete_file')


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
            elif args.command == "delete_file":
                print(dele_file())
            elif args.command == 'exit':
                break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    main()







