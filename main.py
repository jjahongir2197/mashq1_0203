class Client:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

class Order:
    def __init__(self, product, price):
        self.product = product
        self.price = price

class CRM:
    def __init__(self):
        self.clients = []

    def add_client(self, name, phone):
        self.clients.append(Client(name, phone))

    def find_client(self, name):
        for c in self.clients:
            if c.name == name:
                return c
        return None

    def add_order(self, name, product, price):
        c = self.find_client(name)
        if c:
            c.add_order(Order(product, price))

    def show_clients(self):
        for c in self.clients:
            print(f"{c.name} | {c.phone} | Buyurtmalar: {len(c.orders)}")

def run():
    crm = CRM()
    while True:
        print("\n1. Mijoz qo‘shish\n2. Buyurtma qo‘shish\n3. Mijozlar\n4. Chiqish")
        c = input("Tanlang: ")
        if c == "1":
            crm.add_client(input("Ism: "), input("Telefon: "))
        elif c == "2":
            crm.add_order(input("Ism: "), input("Mahsulot: "), int(input("Narx: ")))
        elif c == "3":
            crm.show_clients()
        else:
            break

run()
