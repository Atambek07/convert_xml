"""
Custom XML renderer for the API.
"""
from rest_framework import renderers
import xml.dom.minidom as dom


class XMLRenderer(renderers.BaseRenderer):
    """
    Renderer which serializes to XML.
    """
    media_type = 'application/xml'
    format = 'xml'
    charset = 'utf-8'

    def render(self, data, accepted_media_type=None, renderer_context=None):
        """
        Renders data into XML.
        """
        if data is None:
            return ""

        xml_doc = dom.getDOMImplementation().createDocument(None, "response", None)
        root = xml_doc.documentElement

        if isinstance(data, dict):
            for key, value in data.items():
                element = xml_doc.createElement(key)
                
                if isinstance(value, (str, int, float, bool)):
                    text = xml_doc.createTextNode(str(value))
                    element.appendChild(text)
                elif isinstance(value, list):
                    for item in value:
                        item_element = xml_doc.createElement("item")
                        item_text = xml_doc.createTextNode(str(item))
                        item_element.appendChild(item_text)
                        element.appendChild(item_element)
                        
                root.appendChild(element)
                
                
        elif isinstance(data, str):
            text_element = xml_doc.createElement("text")
            text_content = xml_doc.createTextNode(data)
            text_element.appendChild(text_content)
            root.appendChild(text_element)

        return xml_doc.toxml(encoding=self.charset)