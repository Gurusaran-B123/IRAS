import csv

# Files
INPUT_FILE = "stock.csv"
REPORT_FILE = "restock_needed.txt"

def scan_stock():
    restock_list = []

    # Read CSV
    with open(INPUT_FILE, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            item = {
                "name": row['item_name'],
                "current": int(row['current_quantity']),
                "threshold": int(row['reorder_threshold'])
            }

            # Check if restock needed
            if item['current'] < item['threshold']:
                restock_list.append(item)

    generate_report(restock_list)

def generate_report(restock_list):
    if not restock_list:
        print(" All items have sufficient stock!")
        return

    # Write to text file
    with open(REPORT_FILE, mode='w') as file:
        file.write("=== RESTOCK NEEDED REPORT ===\n")
        for item in restock_list:
            line = f"{item['name']} | Current: {item['current']} | Need: {item['threshold']}\n"
            file.write(line)

    print(f"{len(restock_list)} items need restocking! Check {REPORT_FILE}")

if __name__ == "__main__":
    scan_stock()