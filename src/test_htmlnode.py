import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        html_props = {
            "href": "https://google.com",
            "target": "_blank",
        }
        html_node = HTMLNode(props=html_props)
        html_props_to_html = html_node.props_to_html()
        self.assertEqual(
            ' href="https://google.com" target="_blank"', html_props_to_html
        )

    def test_props_to_html_empty(self):
        html_node = HTMLNode(props={})
        self.assertEqual("", html_node.props_to_html())

    def test_props_to_html_none(self):
        html_node = HTMLNode()
        self.assertEqual("", html_node.props_to_html())

    def test_repr(self):
        html_node = HTMLNode("a", "lorem ipsum", None, {"href": "https://google.com"})
        self.assertEqual(
            "HTMLNode(a, lorem ipsum, None, {'href': 'https://google.com'})",
            repr(html_node),
        )


if __name__ == "__main__":
    unittest.main()
