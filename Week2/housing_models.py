class Property:
    def __init__(self, prop_id, address, price_bill_vnd, sqm):
        self.prop_id = prop_id
        self.address = address
        self.price_bill_vnd = price_bill_vnd
        self.sqm = sqm

        if prop_id > 0 and price_bill_vnd > 0 and sqm > 0:
            print(f"--- System: ID {prop_id} at {address} successfully constructed ---.")
        else:
            print(f"--- Error: Invalid data for ID {prop_id} at {address}. Values must be positive. ---.")

    def display_metrics(self):
        price = float(self.price_bill_vnd)
        sqm = float(self.sqm)
        result = price / sqm
        print(f"ID: {self.prop_id} | Listing: {self.address} | Price: {result:.4f} Billion VND / sqm")

    def is_affordable(self, budget):
        if float(self.price_bill_vnd) <= budget:
            print(f"With {budget}B, this Property (ID: {self.prop_id}) is AFFORDABLE!")
            return True
        else:
            print(f"With {budget}B, this Property (ID: {self.prop_id}) is UNAFFORDABLE!")
            return False

    def update_price(self, new_price):
        self.price_bill_vnd = new_price
        print(f"--- System: ID {self.prop_id} price updated to {new_price}B VND ---.")

    def is_larger_than(self, other_prop):
        if self.sqm > other_prop.sqm:
            return True

P1 = Property(101, "12A Cau Giay St", 4.5, 65)
P2 = Property(102, "Unknown Alley", -1.0, 0)
P1.display_metrics()
P1.is_affordable(5.0)


mock_database = []

P3 = Property(103, "88 Tay Ho Rd", 12.0, 120)
P4 = Property(104, "5 Nguyen Trai", 3.2, 50)
P5 = Property(101, "12A Cau Giay St", 4.5, 65)

mock_database.append(P3)
mock_database.append(P4)
mock_database.append(P5)

for property in mock_database:
    property.display_metrics()


for property in mock_database:
    new_price = property.price_bill_vnd * 110 / 100
    property.update_price(new_price)

P3.display_metrics()


result = P3.is_larger_than(P4)
print(f"Is Is ID 103 larger than ID 104? {result}")


obj = mock_database[0]

print("\n", type(obj), "\n")

print(dir(obj), "\n")

print(obj.__dict__)