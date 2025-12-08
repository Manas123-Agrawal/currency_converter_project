import requests
import logging

logging.basicConfig(
    filename="currency_converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class CurrencyConverter:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = f"https://v6.exchangerate-api.com/v6/39ee4fcf8d6d54397336cac0/latest/"

    def convert(self, from_currency, to_currency, amount):
        try:
            url = self.base_url + from_currency.upper()
            response = requests.get(url)

            response.raise_for_status()

            data = response.json()

            if data.get("result") != "success":
                raise Exception(data.get("error-type", "Unknown API error"))

            rate = data["conversion_rates"][to_currency.upper()]
            converted_amount = float(amount) * rate

            logging.info(
                f"Converted {amount} {from_currency} → {converted_amount:.2f} {to_currency}"
            )

            return converted_amount

        except KeyError:
            logging.error("Invalid currency code used.")
            raise ValueError("Invalid currency code. Please check ISO currency codes.")

        except requests.exceptions.RequestException as e:
            logging.error(f"Network/API error: {str(e)}")
            raise ConnectionError("Failed to connect to API.")

        except Exception as e:
            logging.error(f"General error: {str(e)}")
            raise RuntimeError(str(e))


if __name__ == "__main__":
    print("\n===== Currency Converter Tool =====\n")

    API_KEY = "39ee4fcf8d6d54397336cac0"

    converter = CurrencyConverter(API_KEY)

    try:
        from_curr = input("Enter From Currency (e.g., USD): ")
        to_curr = input("Enter To Currency (e.g., INR): ")
        amount = float(input("Enter Amount: "))

        result = converter.convert(from_curr, to_curr, amount)

        print(f"\n✔ {amount:.2f} {from_curr.upper()} = {result:.2f} {to_curr.upper()}\n")

    except ValueError as ve:
        print("Error:", ve)

    except ConnectionError as ce:
        print("Error:", ce)

    except RuntimeError as re:
        print("Error:", re)

    except Exception:
        print("Unexpected Error Occurred!")