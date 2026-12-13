""""
node has a tag  but might not have a value if so it has children if it has a value it doesn't have children
if it has no props then props is empty

tag is just what kind of node it is
value is the text if any
children if it has any
props is a key value dict example <a> may have { href : "link" }
"""
class HTMLNode :
    def __init__(self, tag, value=None, props=None, children=None):
        self.tag = tag
        self.value = value 
        self.children = children or [] 
        self.props = props or    {}

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        return " ".join(f'{k}:"{v},"' for k, v in self.props.items())
    def __repr__(self) -> str:
        return f"<{self.tag} {self.props_to_html()}>"