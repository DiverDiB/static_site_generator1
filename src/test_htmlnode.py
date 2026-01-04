import unittest
from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode

class TestHTMLNode(unittest.TestCase):

    def test_htmlnode_creation(self):
        node = HTMLNode(tag="div", value="Content", props={"class": "container"})
        self.assertEqual(node.tag, "div")
        self.assertEqual(node.value, "Content")
        self.assertEqual(node.props, {"class": "container"})

    def test_htmlnode_props_to_html(self):
        node = HTMLNode(props={"id": "main", "class": "container"})
        expected_props_str = ' id="main" class="container"'
        self.assertEqual(node.props_to_html(), expected_props_str)

    def test_htmlnode_with_children(self):
        child1 = HTMLNode(tag="p", value="Paragraph 1")
        child2 = HTMLNode(tag="p", value="Paragraph 2")
        parent = HTMLNode(tag="div", children=[child1, child2])
        self.assertEqual(len(parent.children), 2)
        self.assertEqual(parent.children[0].value, "Paragraph 1")
        self.assertEqual(parent.children[1].value, "Paragraph 2")

    def test_htmlnode_repr(self):
        node = HTMLNode(tag="span", value="Text", props={"style": "color:red;"})
        expected_repr = "HTMLNode(tag=span, value=Text, children=None, props={'style': 'color:red;'})"
        self.assertEqual(repr(node), expected_repr)

    def test_leafnode_to_html_with_tag_and_props(self):
        leaf = LeafNode(tag="p", value="Hello, World!", props={"style": "color:red;"})
        expected_html = '<p style="color:red;">Hello, World!</p>'
        self.assertEqual(leaf.to_html(), expected_html)

    def test_leafnode_to_html_without_tag(self):
        leaf = LeafNode(tag=None, value="Just text")
        expected_html = 'Just text'
        self.assertEqual(leaf.to_html(), expected_html)

    def test_leafnode_to_html_without_value(self):
        leaf = LeafNode(tag="span", value=None)
        with self.assertRaises(ValueError):
            leaf.to_html()

    def test_leafnode_p(self):
        leaf = LeafNode(tag="p", value="Paragraph")
        expected_html = '<p>Paragraph</p>'
        self.assertEqual(leaf.to_html(), expected_html)

    def test_leafnode_a(self):
        leaf = LeafNode(tag="a", value="Link", props={"href": "http://example.com"})
        expected_html = '<a href="http://example.com">Link</a>'
        self.assertEqual(leaf.to_html(), expected_html)

    def test_leafnode_repr(self):
        leaf = LeafNode(tag="a", value="Link", props={"href": "http://example.com"})
        expected_repr = "HTMLNode(tag=a, value=Link, children=None, props={'href': 'http://example.com'})"
        self.assertEqual(repr(leaf), expected_repr)

    

if __name__ == '__main__':
    unittest.main()