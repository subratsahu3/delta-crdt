import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from delta_crdt.core import CompactORSet


class TestCompactORSet(unittest.TestCase):
    def test_add_and_read(self):
        s = CompactORSet("node-A")
        s.add("item_1")
        s.add("item_2")
        self.assertEqual(s.read(), {"item_1", "item_2"})

    def test_remove(self):
        s = CompactORSet("node-A")
        s.add("item_1")
        s.remove("item_1")
        self.assertEqual(s.read(), set())

    def test_concurrent_merge_convergence(self):
        node_a = CompactORSet("node-A")
        node_b = CompactORSet("node-B")

        # Node A adds alpha, beta
        node_a.add("alpha")
        node_a.add("beta")

        # Node B adds beta, gamma
        node_b.add("beta")
        node_b.add("gamma")

        # Merge bidirectional
        node_a.merge(node_b)
        node_b.merge(node_a)

        self.assertEqual(node_a.read(), {"alpha", "beta", "gamma"})
        self.assertEqual(node_b.read(), {"alpha", "beta", "gamma"})

    def test_add_wins_semantics(self):
        node_a = CompactORSet("node-A")
        node_b = CompactORSet("node-B")

        node_a.add("target")
        node_b.merge(node_a)

        # Node B deletes target
        node_b.remove("target")

        # Simultaneously, Node A adds target again (different tag)
        node_a.add("target")

        # Merge
        node_a.merge(node_b)
        # Add-wins: because Node A added it after seeing original, new tag survives
        self.assertIn("target", node_a.read())

    def test_tombstone_compaction(self):
        s = CompactORSet("node-A")
        s.add("obsolete")
        s.remove("obsolete")
        self.assertEqual(len(s.add_set), 1)
        self.assertEqual(len(s.remove_set), 1)

        pruned = s.compact_tombstones()
        self.assertEqual(pruned, 1)
        self.assertEqual(len(s.add_set), 0)
        self.assertEqual(len(s.remove_set), 0)


if __name__ == "__main__":
    unittest.main()
