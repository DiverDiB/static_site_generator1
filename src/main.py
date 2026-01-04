from textnode import TextType, TextNode

def main():
    # Create a new TextNode object with dummy values then print it, using the value field to get the string representation
    node = TextNode("Hello, World!", TextType.TEXT, "http://example.com")
    print(node)


# Run the main function
if __name__ == "__main__":
    main()
