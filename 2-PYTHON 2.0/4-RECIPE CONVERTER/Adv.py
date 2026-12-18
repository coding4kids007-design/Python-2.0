def cups_to_grams(cups, ingredient):
    # Conversion depends on the ingredient
    conversion_rates = {
        "flour": 120,  # 1 cup = 120g for flour
        "sugar": 200,  # 1 cup = 200g for sugar
        "butter": 227  # 1 cup = 227g for butter
    }
    if ingredient in conversion_rates:
        grams = cups * conversion_rates[ingredient]
        return grams
    else:
        return "Conversion rate for this ingredient is not available."

# Convert tablespoons to teaspoons
def tablespoons_to_teaspoons(tablespoons):
    return tablespoons * 3  # 1 tablespoon = 3 teaspoons

# Convert grams to cups
def grams_to_cups(grams, ingredient):
    # Conversion depends on the ingredient
    conversion_rates = {
        "flour": 120,  # 1 cup = 120g for flour
        "sugar": 200,  # 1 cup = 200g for sugar
        "butter": 227  # 1 cup = 227g for butter
    }
    if ingredient in conversion_rates:
        cups = grams / conversion_rates[ingredient]
        return cups
    else:
        return "Conversion rate for this ingredient is not available."

# Main program
def recipe_converter():
    while True:
        print("\nRecipe Converter")
        print("1. Convert cups to grams")
        print("2. Convert tablespoons to teaspoons")
        print("3. Convert grams to cups")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ")
        
        if choice == "1":
            cups = float(input("Enter the number of cups: "))
            ingredient = input("Enter the ingredient (flour, sugar, butter): ").strip().lower()
            result = cups_to_grams(cups, ingredient)
            print("Result: {} grams".format(result))
        
        elif choice == "2":
            tablespoons = float(input("Enter the number of tablespoons: "))
            result = tablespoons_to_teaspoons(tablespoons)
            print("Result: {} teaspoons".format(result))
        
        elif choice == "3":
            grams = float(input("Enter the number of grams: "))
            ingredient = input("Enter the ingredient (flour, sugar, butter): ").strip().lower()
            result = grams_to_cups(grams, ingredient)
            print("Result: {} cups".format(result))
        
        elif choice == "4":
            print("Exiting the Recipe Converter. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

# Run the program
recipe_converter()