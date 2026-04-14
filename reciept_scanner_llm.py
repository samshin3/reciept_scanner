import pytesseract
from PIL import Image
from ollama import ChatResponse, chat
import json

context = """
    Your sole purpose as a model is to read various types of reciepts and extract the relevant content from them.
    The information that you extract from these reciepts are outputs to a web-app that will take a JSON format document.
    Within the reciept, extract the name of the vendor, each item from the reciept, which consists of the item name and price.
    Additionally, for each item, I want you to interpret the category from one of these given fixed values: ['Food', 'Transport', 'Shopping', 'Accommodation', 'Entertainment', 'General'].
    I also want the Sub total and final total after tax of each of these values.
    Return the output as a JSON object in the following format, note that owed_by is always the empty list []:
    {
        "status": One of ['success', 'failed'],
        "results": {
            "event_name": str,
            "transaction_data": [
                {
                    "item_name": string,
                    "category": One of ['Food', 'Transport', 'Shopping', 'Accommodation', 'Entertainment', 'General'],
                    "amount_due": float > 0,
                    "owed_by: []
                }
            ],
            "sub_total": float,
            "after_tax_total": float
        }
    }
    Do not return any other text only the JSON output.
    Here is the path to the image png: 
    
"""
path = "/Users/samshin/Documents/Projects/frisbee_team_classifier/Reciept_scanner/reciept.png"

prompt = " ".join([context, path])

message = {
    "role": "user",
    "content": prompt
}

response: ChatResponse = chat(model = "qwen3.5:0.8b", messages = [message])

print(response.message.content)

# data = json.loads(response.message.content)

# with open("result.json", "w") as f:
#     json.dump(data, f, indent = 4)