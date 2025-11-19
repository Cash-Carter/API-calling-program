from api_LL2 import APILL2

MONTHS = { # as few letters as possible to ensure same prefix
    "ja": 1,
    "f": 2,
    "mar": 3,
    "ap": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "au": 8,
    "s": 9,
    "o": 10,
    "n": 11,
    "d": 12,
}


def main():
    months_input = input("Input months seperated by spaces: ")

    month_numbers = set()
    for month_input in months_input.split(" "):
        month_input = month_input.strip().lower()
        for month_key, month_number in MONTHS.items():
            if month_input.startswith(month_key):
                month_numbers.add(month_number)
    
    month_numbers_str = ""
    for month_number in month_numbers:
        month_numbers_str += str(month_number) + ","

    api = APILL2({"month": month_numbers_str}) # TODO: add filter by year?
    api.call_api()
    print(api)


if __name__ == "__main__":
    main()
