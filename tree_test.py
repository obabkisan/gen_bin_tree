import unittest

from tree import gen_bin_tree, left_branch, right_branch


class TestCustomBinaryTree(unittest.TestCase):

    def test_root_exists(self):
        """"проверка наличия ключа в словаре"""
        tree = gen_bin_tree(height=1, root=10)
        self.assertIn("10", tree)

    def test_leaf_structure(self):
        """проверка нулевой высоты и пустого списка потомков"""
        tree = gen_bin_tree(height=0, root=5)
        self.assertEqual(tree, {"5": []})

    def test_custom_one(self):
        """свои функции для ветвей"""

        def l(root): return root + 1

        def r(root): return root ** 2

        tree = gen_bin_tree(height=1, root=5, l_b=l, r_b=r)
        expected = {"5": [{"6": []}, {"25": []}]}
        self.assertEqual(tree, expected)

    def test_custom_two(self):
        """свои функции для ветвей"""

        def l(root): return root + 1

        def r(root): return root ** 2

        tree = gen_bin_tree(height=2, root=5, l_b=l, r_b=r)
        expected = {
            "5": [
                {"6": [{"7": []}, {"36": []}]},
                {"25": [{"26": []}, {"625": []}]}
            ]
        }
        self.assertEqual(tree, expected)


if __name__ == "__main__":
    unittest.main()
