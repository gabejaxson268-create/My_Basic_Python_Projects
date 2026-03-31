print("""----MINI STORE SALES REPORT----""")

grand_total_of_items = 0
while True:
    proceed = input("Would you like to proceed with the program? (yes/no): ")
    if proceed != "no":
        product_name = input("Enter product name: ")
        quantity_sold = float(input("Enter quantity sold: "))
        unit_price = float(input("Enter unit price: "))
        vat = 0.12
        total = quantity_sold * unit_price
        taxed_amount = total * vat
        sales_total = total + taxed_amount
        grand_total_of_items += sales_total
        print(f"Amount before tax: {total:.2f}")
        print(f"Taxed Amount (12%): {taxed_amount:.2f}")
        print(f"Total with Tax: {sales_total:.2f}")
    else:
        print("Thank you for using the program")
        print("Grand Total: ", grand_total_of_items)
        break




