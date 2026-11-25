
print("=" * 65)
print("SESSION 30: SEARCH SORTING AND RANKING")
print("=" * 65)


# --------------------------------------------------
# 1. PRODUCT DATA
# --------------------------------------------------

products = [
    {
        "id": "P101",
        "name": "Wireless Bluetooth Headphones",
        "category": "Audio",
        "price": 2500,
        "rating": 4.5,
    },
    {
        "id": "P102",
        "name": "Wired Headphones",
        "category": "Audio",
        "price": 800,
        "rating": 4.0,
    },
    {
        "id": "P103",
        "name": "Bluetooth Speaker",
        "category": "Audio",
        "price": 1800,
        "rating": 4.2,
    },
    {
        "id": "P104",
        "name": "Gaming Mouse",
        "category": "Electronics",
        "price": 1200,
        "rating": 4.3,
    },
    {
        "id": "P105",
        "name": "Laptop Backpack",
        "category": "Bags",
        "price": 1500,
        "rating": 3.9,
    },
    {
        "id": "P106",
        "name": "Smart Watch",
        "category": "Wearables",
        "price": 3500,
        "rating": 4.6,
    },
    {
        "id": "P107",
        "name": "USB Headset",
        "category": "Audio",
        "price": 1000,
        "rating": 3.8,
    },
    {
        "id": "P108",
        "name": "Wireless Earbuds",
        "category": "Audio",
        "price": 2200,
        "rating": 4.4,
    },
]


# --------------------------------------------------
# 2. SORTING FUNCTION
# --------------------------------------------------

def sort_products(results, sort_by="price_low"):
    if sort_by == "price_low":
        return sorted(results, key=lambda p: p["price"])

    elif sort_by == "price_high":
        return sorted(
            results,
            key=lambda p: p["price"],
            reverse=True,
        )

    elif sort_by == "rating":
        return sorted(
            results,
            key=lambda p: p["rating"],
            reverse=True,
        )

    elif sort_by == "name":
        return sorted(
            results,
            key=lambda p: p["name"].lower(),
        )

    else:
        raise ValueError("Invalid sorting option")


# --------------------------------------------------
# 3. DISPLAY RESULTS
# --------------------------------------------------

def display_results(results):
    for product in results:
        print(
            f"{product['id']} | "
            f"{product['name']} | "
            f"Rs. {product['price']} | "
            f"Rating: {product['rating']}"
        )


# --------------------------------------------------
# 4. DEMONSTRATE SORTING
# --------------------------------------------------

print("\nSort by Price: Low to High")
print("-" * 65)

display_results(sort_products(products, "price_low"))


print("\nSort by Price: High to Low")
print("-" * 65)

display_results(sort_products(products, "price_high"))


print("\nSort by Rating: Highest First")
print("-" * 65)

display_results(sort_products(products, "rating"))


print("\nSort by Product Name")
print("-" * 65)

display_results(sort_products(products, "name"))


# --------------------------------------------------
# 5. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Price low to high",
        [p["price"] for p in sort_products(products, "price_low")]
        == sorted(p["price"] for p in products),
    ),
    (
        "Price high to low",
        [p["price"] for p in sort_products(products, "price_high")]
        == sorted(
            [p["price"] for p in products],
            reverse=True,
        ),
    ),
    (
        "Rating highest first",
        [p["rating"] for p in sort_products(products, "rating")]
        == sorted(
            [p["rating"] for p in products],
            reverse=True,
        ),
    ),
    (
        "Name alphabetical order",
        [p["name"] for p in sort_products(products, "name")]
        == sorted(p["name"] for p in products),
    ),
    (
        "Sorting preserves product count",
        len(sort_products(products, "price_low")) == len(products),
    ),
    (
        "Sorting preserves original data",
        products[0]["id"] == "P101",
    ),
    (
        "Empty list sorting",
        sort_products([], "price_low") == [],
    ),
    (
        "Invalid sorting option raises error",
        False,
    ),
]

# Check invalid sorting option separately
try:
    sort_products(products, "invalid")
except ValueError:
    tests[-1] = (
        "Invalid sorting option raises error",
        True,
    )

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 30 completed successfully.")
