
class CategoryTree:
    def __init__(self):
        # Category values (simulated product/category totals)
        self.values = {
            "Electronics": 10,
            "Computers": 20,
            "Mobiles": 30,
            "Laptops": 40,
            "Desktops": 50,
            "Gaming Laptop": 60,
        }

        # Category hierarchy
        self.children = {
            "Electronics": ["Computers", "Mobiles"],
            "Computers": ["Laptops", "Desktops"],
            "Mobiles": [],
            "Laptops": ["Gaming Laptop"],
            "Desktops": [],
            "Gaming Laptop": [],
        }

        self.parent = {}
        self.depth = {}
        self.size = {}
        self.heavy = {}
        self.head = {}
        self.position = {}

        self.base_values = []
        self.prefix = []

        self.build("Electronics")

    def build(self, root):
        # Step 1: Calculate parent, depth, subtree size,
        # and the heavy child of every category.
        def dfs(node, parent=None):
            self.parent[node] = parent

            if parent is None:
                self.depth[node] = 0
            else:
                self.depth[node] = self.depth[parent] + 1

            self.size[node] = 1
            self.heavy[node] = None

            largest_child_size = 0

            for child in self.children[node]:
                dfs(child, node)

                self.size[node] += self.size[child]

                if self.size[child] > largest_child_size:
                    largest_child_size = self.size[child]
                    self.heavy[node] = child

        dfs(root)

        # Step 2: Decompose the tree into heavy chains.
        # Each node receives a chain head and position.
        def decompose(node, chain_head):
            self.head[node] = chain_head

            self.position[node] = len(self.base_values)
            self.base_values.append(self.values[node])

            heavy_child = self.heavy[node]

            # Continue along the heavy child first.
            if heavy_child is not None:
                decompose(heavy_child, chain_head)

            # Start a new chain for every light child.
            for child in self.children[node]:
                if child != heavy_child:
                    decompose(child, child)

        decompose(root, root)

        # Step 3: Build prefix sums over HLD positions.
        self.prefix = [0]

        for value in self.base_values:
            self.prefix.append(self.prefix[-1] + value)

    def range_sum(self, left, right):
        # Return sum of values in inclusive range [left, right].
        return self.prefix[right + 1] - self.prefix[left]

    def path_sum(self, u, v):
        # Calculate the sum of values on the path from u to v.
        result = 0

        # Move the deeper chain upward until both nodes
        # belong to the same heavy chain.
        while self.head[u] != self.head[v]:

            if self.depth[self.head[u]] < self.depth[self.head[v]]:
                u, v = v, u

            chain_head = self.head[u]

            result += self.range_sum(
                self.position[chain_head],
                self.position[u]
            )

            u = self.parent[chain_head]

        # Both nodes now belong to the same chain.
        # Make u the shallower node.
        if self.depth[u] > self.depth[v]:
            u, v = v, u

        result += self.range_sum(
            self.position[u],
            self.position[v]
        )

        return result

    def naive_path_sum(self, u, v):
        # Simple method used to verify HLD results.

        # Find all ancestors of u.
        ancestors = set()
        current = u

        while current is not None:
            ancestors.add(current)
            current = self.parent[current]

        # Find the lowest common ancestor of u and v.
        current = v

        while current not in ancestors:
            current = self.parent[current]

        lca = current
        result = 0

        # Add values from u up to the LCA.
        current = u

        while current != lca:
            result += self.values[current]
            current = self.parent[current]

        # Add the LCA value.
        result += self.values[lca]

        # Add values from v up to the LCA,
        # excluding the LCA because it was already added.
        current = v

        while current != lca:
            result += self.values[current]
            current = self.parent[current]

        return result

    def can_move_category(self, category, new_parent):
        # Check whether a category can be moved
        # under the proposed new parent.

        if category not in self.values:
            return False

        if new_parent not in self.values:
            return False

        # The root category cannot be moved.
        if self.parent[category] is None:
            return False

        # A category cannot become its own parent.
        if category == new_parent:
            return False

        # Walk upward from the proposed new parent.
        # If we reach the category being moved,
        # the move would create a cycle.
        current = new_parent

        while current is not None:
            if current == category:
                return False

            current = self.parent[current]

        return True


if __name__ == "__main__":
    tree = CategoryTree()

    print("=" * 50)
    print("SESSION 11: CATEGORY TREE HLD")
    print("=" * 50)

    # Test path queries using HLD and naive methods.
    test_pairs = [
        ("Gaming Laptop", "Mobiles"),
        ("Laptops", "Computers"),
        ("Electronics", "Desktops"),
        ("Mobiles", "Mobiles"),
        ("Gaming Laptop", "Electronics"),
    ]

    all_correct = True

    for start, end in test_pairs:
        hld_result = tree.path_sum(start, end)
        naive_result = tree.naive_path_sum(start, end)

        correct = hld_result == naive_result
        all_correct = all_correct and correct

        print()
        print(f"Path: {start} -> {end}")
        print(f"HLD result: {hld_result}")
        print(f"Naive result: {naive_result}")
        print(f"Correctness: {correct}")

    print()
    print("-" * 50)
    print(f"All test cases passed: {all_correct}")

    # Test category move validation.
    print()
    print("=" * 50)
    print("SESSION 11: CATEGORY MOVE VALIDATION")
    print("=" * 50)

    move_tests = [
        ("Computers", "Gaming Laptop", False),
        ("Mobiles", "Desktops", True),
        ("Electronics", "Computers", False),
    ]

    all_moves_correct = True

    for category, new_parent, expected in move_tests:
        observed = tree.can_move_category(category, new_parent)
        correct = observed == expected
        all_moves_correct = all_moves_correct and correct

        print(
            f"Move {category} under {new_parent} | "
            f"Expected: {expected} | "
            f"Observed: {observed} | "
            f"Correct: {correct}"
        )

    print()
    print("-" * 50)
    print(f"All move tests passed: {all_moves_correct}")
