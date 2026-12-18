import json
from math import ceil

def parse_line(line):
    line = line.strip('\n').split(',')
    if len(line) != 2:
        raise ValueError('expected 2 values')

    name = line[0].strip()
    pages = line[1].strip()

    if not pages.isdigit():
        raise ValueError('pages must be a whole number')
    pages = int(pages)

    if not 1 < pages < 300:
        raise ValueError('pages must be from 1 to 300')

    return (name, pages)

def packs_needed(pages):

    return ceil(pages / 100)

def load_totals(filename):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

totals = load_totals('totals.json')

lines = []
found = True

try:
    with open("today.csv", 'r') as file:
        header = file.readline()

        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_pages = 0
    errors = []

    for line_num, line in enumerate(lines, start=1):
        if not line.strip():
            continue

        try:
            customer, pages = parse_line(line)
            totals[customer] = totals.get(customer, 0) + pages
            today_pages += pages
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f'errors: {line_num}: {error}')

    with open("errors.txt", "w") as file:
        for err in errors:
            file.write(err + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent = 2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_pages} pages\n")

    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Pages today: {today_pages}")
    print(f"Paper packs needed: {packs_needed(today_pages)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, pages in totals.items():
            print(f"{name}: {pages}")

        top_customer = max(totals, key=totals.get())
        print(f"Top customer: {top_customer}")
