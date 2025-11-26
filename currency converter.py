# Simple Currency Converter (No API needed)

# Exchange rates relative to USD
exchange_rates = {
    'USD': 1.0,
    'EUR': 0.92,
    'GBP': 0.81,
    'INR': 83.5,
    'JPY': 146.2
}

def convert_currency(amount, from_currency, to_currency):
    if from_currency not in exchange_rates or to_currency not in exchange_rates:
        print("Currency not supported.")
        return None

    # Convert from source currency to USD
    amount_in_usd = amount / exchange_rates[from_currency]

    # Convert from USD to target currency
    converted_amount = amount_in_usd * exchange_rates[to_currency]
    return converted_amount

def main():
    print("===== Simple Currency Converter =====")
    print("Supported currencies: USD, EUR, GBP, INR, JPY")

    while True:
        try:
            amount = float(input("\nEnter amount: "))
        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

        from_currency = input("From currency (USD, EUR, GBP, INR, JPY): ").upper()
        to_currency = input("To currency (USD, EUR, GBP, INR, JPY): ").upper()

        result = convert_currency(amount, from_currency, to_currency)
        if result is not None:
            print(f"{amount} {from_currency} = {result:.2f} {to_currency}")

        cont = input("\nDo you want to convert another amount? (yes/no): ").lower()
        if cont != 'yes':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
