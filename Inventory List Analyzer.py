# bill_splitter_<your_name>.py

def main():
    print("Welcome to Inventory List Analyzer!\n")
    
    item_dict = {}          
    item_records = []       
    categories = set()      
    
    quantities = []         
    item_names = []         
    
    while True:
        name = input("Enter item name: ")
        category = input("Enter category: ").strip().lower()
        quantity = int(input("Enter quantity: "))
        
        item_dict[name] = quantity
        item_records.append((name, category, quantity))
        categories.add(category)
        quantities.append(quantity)
        item_names.append(name)
        
        more = input("\nDo you want to add more items? (y/n): ").strip().lower()
        if more != 'y':
            print()
            break
        print()
        
    print("========== INVENTORY SUMMARY ==========\n")
    
    total_items = len(item_names)
    if total_items > 1:
        items_str = ", ".join(item_names[:-1]) + f", and {item_names[-1]}"
    else:
        items_str = item_names[0]
        
    print(f"Total Different Items: {total_items}")
    print(f"Explanation: You entered {total_items} different items: {items_str}.\n")
    
    total_qty = sum(quantities)
    qty_str = " + ".join(map(str, quantities))
    print(f"Total Quantity in Stock: {total_qty}")
    print(f"Explanation: Sum of all quantities: {qty_str} = {total_qty}\n")
    
    avg_qty = total_qty / total_items
    print(f"Average Quantity per Item: {avg_qty:g}")
    print(f"Explanation: Average = {total_qty} total / {total_items} items\n")
    
    max_q = max(quantities)
    min_q = min(quantities)
    
    most_stocked = [n for n, q in item_dict.items() if q == max_q][0]
    least_stocked = [n for n, q in item_dict.items() if q == min_q][0]
    
    print(f"Most Stocked Item: {most_stocked} ({max_q} units)")
    print(f"Explanation: {most_stocked} has the highest quantity among all items.\n")
    
    print(f"Least Stocked Item: {least_stocked} ({min_q} units)")
    print(f"Explanation: {least_stocked} has the lowest quantity.\n")
    
    print("-" * 55 + "\n")
    
    print(f"Unique Categories in Inventory: {categories}")
    print("Explanation: Categories are taken from user input and converted to lowercase.")
    print("No duplicates are shown here.\n")
    
    print("-" * 55 + "\n")
    
    print("📦 Items Sorted by Quantity (High to Low):\n")
    sorted_items = sorted(item_records, key=lambda x: x[2], reverse=True)
    for i, (name, cat, qty) in enumerate(sorted_items, 1):
        print(f"{i}. {name} - {qty} units")
    print("\nExplanation: Items are sorted using the quantity field from highest to lowest.\n")
    
    print("-" * 55 + "\n")
    
    print("📁 Categories in Alphabetical Order:\n")
    sorted_categories = sorted(categories)
    for i, cat in enumerate(sorted_categories, 1):
        print(f"{i}. {cat}")
    print("\nExplanation: The set of unique categories was sorted alphabetically for display.\n")
    
    print("========== END OF REPORT ==========")

if __name__ == "__main__":
    main()