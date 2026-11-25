
"""
Session 8: Persistent Catalogue Snapshots
Smart Marketplace Search - AEDS Project

Concept:
Persistent Segment Tree using Path Copying

Features:
1. Build original catalogue
2. Create persistent versions
3. Update product prices
4. Query historical versions
5. Compare memory usage
"""


class Node:
    def __init__(self, total, left=None, right=None):
        self.total = total
        self.left = left
        self.right = right


class PersistentSegmentTree:

    def __init__(self, prices):
        self.n = len(prices)
        self.node_count = 0

        # Build the original catalogue
        root = self.build(prices, 0, self.n - 1)

        # Store catalogue versions
        self.versions = [root]

    def create_node(self, total, left=None, right=None):
        self.node_count += 1
        return Node(total, left, right)

    def build(self, prices, start, end):

        # Base case: one product
        if start == end:
            return self.create_node(prices[start])

        mid = (start + end) // 2

        left = self.build(prices, start, mid)
        right = self.build(prices, mid + 1, end)

        total = left.total + right.total

        return self.create_node(total, left, right)

    def update(self, node, start, end, index, value):

        # Create a new leaf for the updated price
        if start == end:
            return self.create_node(value)

        mid = (start + end) // 2

        # Copy only the path containing the changed price
        if index <= mid:

            new_left = self.update(
                node.left,
                start,
                mid,
                index,
                value
            )

            # Reuse unchanged right subtree
            new_right = node.right

        else:

            # Reuse unchanged left subtree
            new_left = node.left

            new_right = self.update(
                node.right,
                mid + 1,
                end,
                index,
                value
            )

        total = new_left.total + new_right.total

        # Create a new parent node
        return self.create_node(
            total,
            new_left,
            new_right
        )

    def create_version(self, old_version, index, value):

        # Get the root of the selected old version
        old_root = self.versions[old_version]

        # Create a new root using path copying
        new_root = self.update(
            old_root,
            0,
            self.n - 1,
            index,
            value
        )

        # Store the new catalogue version
        self.versions.append(new_root)

        return len(self.versions) - 1

    def range_sum(self, node, start, end, left, right):

        # No overlap
        if right < start or end < left:
            return 0

        # Complete overlap
        if left <= start and end <= right:
            return node.total

        mid = (start + end) // 2

        left_sum = self.range_sum(
            node.left,
            start,
            mid,
            left,
            right
        )

        right_sum = self.range_sum(
            node.right,
            mid + 1,
            end,
            left,
            right
        )

        return left_sum + right_sum

    def query(self, version, left, right):

        # Select the required historical version
        root = self.versions[version]

        return self.range_sum(
            root,
            0,
            self.n - 1,
            left,
            right
        )


# -----------------------------------
# Main Program
# -----------------------------------

# Original catalogue prices
prices = [
    50, 70, 90, 100, 120,
    80, 140, 200, 60, 40
]

tree = PersistentSegmentTree(prices)

print("SMART MARKETPLACE")
print("PERSISTENT CATALOGUE SNAPSHOTS")
print("=" * 40)


# -----------------------------------
# Version V0: Original Catalogue
# -----------------------------------

print("\nVersion V0: Original Catalogue")

print("Total price:",
      tree.query(0, 0, 9))


# -----------------------------------
# Version V1: Day 4 Update
# -----------------------------------

# Product at index 2: 90 -> 120
v1 = tree.create_version(0, 2, 120)

print("\nVersion V1: Day 4 Update")

print("Updated price: 90 -> 120")

print("Total price:",
      tree.query(v1, 0, 9))


# -----------------------------------
# Version V2: Day 5 Update
# -----------------------------------

# Product at index 7: 200 -> 180
v2 = tree.create_version(v1, 7, 180)

print("\nVersion V2: Day 5 Update")

print("Updated price: 200 -> 180")

print("Total price:",
      tree.query(v2, 0, 9))


# -----------------------------------
# Historical Version Queries
# -----------------------------------

print("\nHISTORICAL VERSION QUERIES")
print("-" * 40)

print("V0 original:",
      tree.query(0, 0, 9))

print("V1 Day 4:",
      tree.query(1, 0, 9))

print("V2 Day 5:",
      tree.query(2, 0, 9))


# -----------------------------------
# Memory Analysis
# -----------------------------------

print("\nMEMORY ANALYSIS")
print("-" * 40)

# Number of nodes in the original tree
original_nodes = 2 * len(prices) - 1

# Nodes created after the original tree
new_nodes = tree.node_count - original_nodes

# Total nodes stored by path copying
persistent_nodes = tree.node_count

# Number of nodes if each version had
# its own complete segment tree
nodes_per_version = 2 * len(prices) - 1

number_of_versions = len(tree.versions)

full_snapshot_nodes = (
    nodes_per_version * number_of_versions
)

# Memory savings
nodes_saved = (
    full_snapshot_nodes - persistent_nodes
)

print("Original nodes:",
      original_nodes)

print("New nodes created:",
      new_nodes)

print("Total nodes:",
      persistent_nodes)

print("\nFull snapshot copying nodes:",
      full_snapshot_nodes)

print("Nodes saved:",
      nodes_saved)

print("Path copying nodes:",
      persistent_nodes)


# -----------------------------------
# Complexity Analysis
# -----------------------------------

print("\nCOMPLEXITY ANALYSIS")
print("-" * 40)

print("Build time complexity: O(n)")
print("Update time complexity: O(log n)")
print("Range query complexity: O(log n)")
print("Initial space complexity: O(n)")
print("Additional space per update: O(log n)")
