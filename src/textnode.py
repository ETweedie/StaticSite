# File containing all the text types used for the project
from enum import Enum

class TextType(Enum):
    PLAIN_TEXT = ""
    BOLD_TEXT = ""
    ITALIC_TEXT = ""
    CODE_TEXT = ""
    LINKS = ""
    IMAGES = ""

class TextNode():
    def __init__(self, text, text_type, url):
        self.text = text 
        self.text_type = text_type 
        self.url = url 