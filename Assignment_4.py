stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    if not 1 <= int(text) <= 10:
        raise ValueError("amount must be from 1 to 10")
    return int(text)

def sell(stock, title, amount):
    title = title.lower().strip()
    number = stock[title]
    if amount > number:
        raise ValueError(f"only {number} left")
    stock[title] -= amount

def handle_line(stock, line):
    if not line.count(":") == 1:
        raise ValueError("use the format 'title: amount'")
    line_list = line.split(":")
    title = line_list[0]
    amount = read_amount(line_list[1])
    sell(stock, title, amount)

    return (title.lower().strip(), amount)

sold = {}
accepted = 0
rejected = 0

answer = input("Enter a sale: ")

while answer != "done":
    try:
        title, amount = handle_line(stock, answer)
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(answer, " -> sold")
    except ValueError as error:
        rejected += 1
        print(answer, " -> ", error)
    except KeyError as error:
        rejected += 1
        print(answer, " -> unknown book", error)
    answer = input("Enter a sale: ").strip().lower()

print(f"Accepted sales: {accepted}")
print(f"Rejected saled: {rejected}")

print("Sold:")
for title, amount in sold.items():
    if amount == 0:
        print("none")
        continue
    print(f"{title}: {amount}")

if sold:
    best_seller = max(sold, key = sold.get)
    print(f"Best seller: {best_seller} ({sold[best_seller]} copies)")

out_of_stock = [title for title, left in stock.items() if left == 0]
if out_of_stock:
    print(f"Out of stock: {", ".join(out_of_stock)}")
else:
    print("Out of stock: none")
