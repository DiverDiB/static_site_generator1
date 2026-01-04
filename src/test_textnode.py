import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_neq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a different text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
    def test_no_url(self):
        node = TextNode("This is a text node", TextType.LINK)
        node2 = TextNode("This is a text node", TextType.LINK, url="http://example.com")
        self.assertNotEqual(node, node2)
    def test_repr(self):
        node = TextNode("Sample", TextType.CODE, url="http://example.com")
        expected_repr = "TextNode(Sample, code, http://example.com)"
        self.assertEqual(repr(node), expected_repr)

if __name__ == '__main__':
    unittest.main()