
# 7-m
class Bankcarsd:
    bank_name = "Anor Bank"
    currency = "UZS"

    def __init__(self, owner, balance, card_number, password):
        self.owner = owner
        self.balance = balance
        self.card_number = card_number
        self.password = password

    def show_card(self):
        print(f"Owner: {self.owner}")
        print(f"Blance: {self.bank_name}")
        print(f"Crad_number: {self.card_number}")
        print(f"Password: {self.password}")

    def add_balnce(self, amount):
        self.balance += amount

b1 = Bankcarsd("Bunyod", "1000", "1234 5678 91011 1214", "4321")
b1.show_card()

b1.add_balnce("1000")
b1.show_card()
