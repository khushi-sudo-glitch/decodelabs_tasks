# Simple Recommendation System in Python


print("🎯 Welcome to the Recommendation System")
print("Type 'exit' anytime to quit.")


# Recommendation Database
recommendations = {
    "movies": [
        "Inception",
        "Interstellar",
        "The Dark Knight",
        "3 Idiots",
        "Avengers: Endgame"
    ],

    "books": [
        "Atomic Habits",
        "The Alchemist",
        "Rich Dad Poor Dad",
        "Harry Potter",
        "The Psychology of Money"
    ],

    "music": [
        "Shape of You",
        "Blinding Lights",
        "Perfect",
        "Levitating",
        "Kesariya"
    ],

    "sports": [
        "Football",
        "Cricket",
        "Badminton",
        "Basketball",
        "Tennis"
    ],

    "programming": [
        "Python",
        "Java",
        "C++",
        "JavaScript",
        "SQL"
    ],

    "food": [
        "Pizza",
        "Burger",
        "Pasta",
        "Biryani",
        "Momos"
    ]
}

while True:

    print("\nAvailable Categories:")
    print("Movies | Books | Music | Sports | Programming | Food")

    choice = input("\nEnter your interest: ").lower().strip()

    if choice == "exit":
        print("\nThank you for using the Recommendation System!")
        print("Have a great day! 😊")
        break

    elif choice in recommendations:

        print(f"\nRecommended {choice.title()}:\n")

        for i, item in enumerate(recommendations[choice], start=1):
            print(f"{i}. {item}")

    else:
        print("\n❌ Sorry! Category not found.")
        print("Please choose one from the available categories.")