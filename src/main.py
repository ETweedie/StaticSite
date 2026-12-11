from textnode import TextNode, TextType

def main():
    new_node = TextNode("Test text", TextType.BOLD_TEXT)
    print(new_node)

if __name__ == "__main__":
    main()