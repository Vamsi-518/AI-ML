documents = [
    {
        "title": "Python Basics",
        "category": "Programming",
        "year": 2024
    },
    {
        "title": "Machine Learning",
        "category": "AI",
        "year": 2025
    },
    {
        "title": "Deep Learning",
        "category": "AI",
        "year": 2026
    },
    {
        "title": "Web Development",
        "category": "Programming",
        "year": 2023
    }
]
category = input("Enter category: ").strip()
year = int(input("Enter minimum year: "))
print("\nFiltered Documents:")
for document in documents:
    if (
        document["category"].lower() == category.lower()
        and document["year"] >= year
    ):
        print(document)