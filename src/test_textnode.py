from platform import node
import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_neq(self):
        node = TextNode("Different", TextType.BOLD)
        node3 = TextNode("Different", TextType.ITALIC)
        self.assertNotEqual(node, node3)
    def test_link(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node4 = TextNode("This is a text node", TextType.ITALIC,"www.test.com")
        self.assertNotEqual(node, node4)
    def test_image(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node5 = TextNode("This is a text node", TextType.LINK)
        self.assertNotEqual(node, node5)
    def test_image_eq(self):
        node6 = TextNode("This is a text node", TextType.IMAGE,"test")
        node7 = TextNode("This is a text node", TextType.IMAGE,"test")
        self.assertEqual(node6, node7)

if __name__ == "__main__":
    unittest.main()



