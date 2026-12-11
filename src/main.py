from textnode import TextNode, TextType


def main():
    dummy_text_node = TextNode("hello", TextType.TEXT, "https://www.boot.dev")
    print(dummy_text_node)


if __name__ == "__main__":
    main()
