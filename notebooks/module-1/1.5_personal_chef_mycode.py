from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from typing import Dict, Any
from tavily import TavilyClient
from ipywidgets import FileUpload
from IPython.display import display
import base64


uploader  = FileUpload(accept='.png', multiple=False)
display(uploader)

print(uploader.value)


# Get the uploaded file content
uploaded_file = uploader.value[0]
file_content = uploaded_file['content']

# Encode the file content to base64
img_bytes = bytes(file_content)
encoded_content = base64.b64encode(img_bytes).decode('utf-8')

# Print the base64 encoded content
print(encoded_content)


TavilyClient = TavilyClient()
@tool
def get_personal_chef_recipe(ingredients: str) -> str:
    """Get a recipe from Personal Chef given a list of ingredients."""

    return TavilyClient.search("Recipes using " + ingredients)

agent = create_agent(
    model="gpt-5-nano",
    tools=[get_personal_chef_recipe],
)


question = HumanMessage(
content=[
    {"type": "text", "content": "Give me recipes with ingredients in the image, use websearch"},
    {"type": "image", "base64": encoded_content, "mime_type": "image/png"}
])
response = agent.invoke(
    {"messages": [question]}
)

from pprint import pprint
pprint(response)

