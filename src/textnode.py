# File containing all the text types used for the project
from enum import Enum

class TextType(Enum):
    PLAIN_TEXT = "plain"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINKS = "link"
    IMAGES = "image"

class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text 
        self.text_type = text_type 
        self.url = url 

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return NotImplemented

        return self.text == other.text and self.text_type == other.text_type and self.url == other.url

    def __repr__(self):
        return f"{type(self).__name__}(TEXT= {self.text!r}, TEXT_TYPE= {self.text_type.value!r}, URL= {self.url!r})"
    