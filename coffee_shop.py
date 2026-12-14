"""CSC-154 Campus Coffee Shop Ordering System."""
from decimal import Decimal, InvalidOperation

menu = {
    1: ('Coffee', Decimal('2.50')),
    2: ('Latte', Decimal('4.00')),
    3: ('Cappuccino', Decimal('3.75')),
    4: ('Tea', Decimal('2.00')),
    5: ('Hot Chocolate', Decimal('3.00')),
}
orders = []
next_order_id = 1
next_drink_id = 6


def show_menu():
    print('\n--- Drink Menu ---')
    if not menu:
        print('No drinks available.')
    for number, (name, price) in menu.items():
        print(f'{number}. {name} - ${price:.2f}')


def place_order():
    global next_order_id
    if not menu:
        print('No drinks available. Please try again later.')
        return
    while True:
        show_menu()
        choice = input('Select a drink (0 to cancel): ').strip()
        if choice == '0':
            print('Order canceled.')
            return
        try:
            number = int(choice)
        except ValueError:
            number = -1
        if number in menu:
            break
        print('Invalid selection, please try again.')
    while True:
        name = input('Enter your name (0 to cancel): ').strip()
        if name == '0':
            print('Order canceled.')
            return
        if name:
            break
        print('Name cannot be blank.')
    drink, price = menu[number]
    print(f'Order details: {name}, {drink}, ${price:.2f}')
    while True:
        confirm = input('Confirm order? (y/n): ').strip().lower()
        if confirm == 'n':
            print('Order canceled.')
            return
        if confirm == 'y':
            break
        print('Please enter y or n.')
    orders.append({'id': next_order_id, 'name': name, 'drink': drink,
                   'price': price, 'status': 'Pending'})
    print(f'Order #{next_order_id} confirmed: {name}, {drink}, ${price:.2f}')
    next_order_id += 1


def show_pending():
    pending = [order for order in orders if order['status'] == 'Pending']
    print('\n--- Pending Orders ---')
    if not pending:
        print('No pending orders.')
    for order in pending:
        print(f"#{order['id']} | {order['name']} | {order['drink']} | Pending")
    return pending


def complete_order():
    pending = show_pending()
    if not pending:
        return
    while True:
        choice = input('Enter pending order number (0 to cancel): ').strip()
        if choice == '0':
            return
        try:
            number = int(choice)
        except ValueError:
            number = -1
        for order in pending:
            if order['id'] == number:
                order['status'] = 'Done'
                print(f'Order #{number} marked Done.')
                return
        print('Invalid pending order number, please try again.')


def add_drink():
    global next_drink_id
    name = input('New drink name (0 to cancel): ').strip()
    if name == '0':
        return
    if not name or any(name.casefold() == item[0].casefold() for item in menu.values()):
        print('Drink name must be nonblank and unique.')
        return
    while True:
        raw = input('Price (0 to cancel): ').strip()
        if raw == '0':
            return
        try:
            price = Decimal(raw)
            if not price.is_finite() or price <= 0 or price > Decimal('999.99'):
                raise ValueError
            price = price.quantize(Decimal('0.01'))
            if price <= 0:
                raise ValueError
        except (InvalidOperation, ValueError):
            print('Invalid price. Enter a positive amount up to $999.99.')
            continue
        break
    menu[next_drink_id] = (name, price)
    next_drink_id += 1
    print(f'{name} added to menu at ${price:.2f}.')


def remove_drink():
    show_menu()
    if not menu:
        return
    choice = input('Drink number to remove (0 to cancel): ').strip()
    if choice == '0':
        return
    try:
        number = int(choice)
    except ValueError:
        number = -1
    if number not in menu:
        print('Invalid drink number.')
        return
    name, _ = menu.pop(number)
    print(f'{name} removed from menu.')


def role_menu(title, actions):
    while True:
        print(f'\n--- {title} ---')
        for number, (label, _) in actions.items():
            print(f'{number}. {label}')
        print('0. Back to main menu')
        choice = input('Choose an option: ').strip()
        if choice == '0':
            return
        if choice in actions:
            actions[choice][1]()
        else:
            print('Invalid selection, please try again.')


def main():
    while True:
        print('\n=== Campus Coffee Shop ===')
        print('1. Customer\n2. Barista\n3. Manager\n0. Exit')
        choice = input('Choose a role: ').strip()
        if choice == '1':
            role_menu('Customer', {'1': ('View drink menu', show_menu),
                                   '2': ('Place an order', place_order)})
        elif choice == '2':
            role_menu('Barista', {'1': ('View pending orders', show_pending),
                                  '2': ('Complete an order', complete_order)})
        elif choice == '3':
            role_menu('Manager', {'1': ('View drink menu', show_menu),
                                  '2': ('Add a drink', add_drink),
                                  '3': ('Remove a drink', remove_drink)})
        elif choice == '0':
            print('Thank you for using the Campus Coffee Shop system.')
            return
        else:
            print('Invalid selection, please try again.')


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nProgram closed.')
