
import math


print("=" * 65)
print("SESSION 28: SEARCH RESULT PAGINATION")
print("=" * 65)


# --------------------------------------------------
# 1. SAMPLE PRODUCT CATALOG
# --------------------------------------------------

products = [
    {"id": f"P{i:03d}", "name": f"Product {i}"}
    for i in range(1, 24)
]

print(f"\nTotal products: {len(products)}")


# --------------------------------------------------
# 2. PAGINATION FUNCTION
# --------------------------------------------------

def paginate_results(results, page, page_size):
    if page < 1:
        raise ValueError("Page number must be at least 1")

    if page_size < 1:
        raise ValueError("Page size must be at least 1")

    start_index = (page - 1) * page_size
    end_index = start_index + page_size

    return results[start_index:end_index]


# --------------------------------------------------
# 3. PAGE INFORMATION
# --------------------------------------------------

def get_page_info(total_items, page_size):
    total_pages = math.ceil(total_items / page_size)

    return {
        "total_items": total_items,
        "page_size": page_size,
        "total_pages": total_pages,
    }


# --------------------------------------------------
# 4. DISPLAY PAGINATED RESULTS
# --------------------------------------------------

page_size = 5

page_info = get_page_info(len(products), page_size)

print("\nPagination Information")
print("-" * 65)

print(f"Total items: {page_info['total_items']}")
print(f"Page size: {page_info['page_size']}")
print(f"Total pages: {page_info['total_pages']}")


for page_number in range(1, page_info["total_pages"] + 1):
    page_results = paginate_results(
        products,
        page_number,
        page_size,
    )

    print(f"\nPage {page_number}")
    print("-" * 65)

    for product in page_results:
        print(f"{product['id']} | {product['name']}")


# --------------------------------------------------
# 5. FIXTURE TESTS
# --------------------------------------------------

print("\nFixture Tests")
print("-" * 65)

tests = [
    (
        "Page 1 contains 5 products",
        len(paginate_results(products, 1, 5)) == 5,
    ),
    (
        "Page 2 contains 5 products",
        len(paginate_results(products, 2, 5)) == 5,
    ),
    (
        "Last page contains 3 products",
        len(paginate_results(products, 5, 5)) == 3,
    ),
    (
        "Page 1 starts with P001",
        paginate_results(products, 1, 5)[0]["id"] == "P001",
    ),
    (
        "Page 2 starts with P006",
        paginate_results(products, 2, 5)[0]["id"] == "P006",
    ),
    (
        "Page 5 ends with P023",
        paginate_results(products, 5, 5)[-1]["id"] == "P023",
    ),
    (
        "Page count is 5",
        get_page_info(23, 5)["total_pages"] == 5,
    ),
    (
        "Empty results return empty page",
        paginate_results([], 1, 5) == [],
    ),
]

passed = 0

for test_name, success in tests:
    print(f"{test_name}: {success}")

    if success:
        passed += 1

print(f"\nTests passed: {passed}/{len(tests)}")

assert passed == len(tests)

print("\nSession 28 completed successfully.")
