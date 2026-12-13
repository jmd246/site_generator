from enum import Enum
"""text (plain)

**Bold text**

_Italic text_

`Code text`

Links, in this format: [anchor text](url)

Images, in this format: ![alt text](url)

Everything else we're considering block level, like headings, paragraphs, and bullet lists, and we'll handle those later.

"""

class TextType(Enum):
    TEXT = "TEXT"
    BOLD = "BOLD"
    ITALIC = "ITALIC"
    CODE = "CODE"
    LINK = "LINK"
    IMAGE = "IMAGE" 
class TextNode():
    def __init__(self, text,text_type,url = None):
        self.text = text
        self.type = text_type
        self.url = url

    def __eq__(self, b):
        return self.text == b.text and self.type == b.type and self.url == b.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.type}, {self.url})"

