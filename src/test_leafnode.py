import unittest

from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Link", {"href": "https://google.com", "target": "_blank"})
        self.assertEqual(node.to_html(), '<a href="https://google.com" target="_blank">Link</a>')

    def test_repr(self):
        node = LeafNode("p", "Hello, world!", {"class": "red"})
        self.assertEqual(repr(node), "LeafNode(p, Hello, world!, {'class': 'red'})")
