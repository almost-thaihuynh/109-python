def print_receipt(name, age):
    if age < 12:
        price = 5.00
    elif age < 65:
        price = 12.00
    else:
        price = 8.00

    print(f"Cinema ticket for {name} (age {age}): ${price:.2f}")


if __name__ == "__main__":
    customer_name = input("Enter your name: ")
    customer_age = int(input("Enter your age: "))
    print_receipt(customer_name, customer_age)
