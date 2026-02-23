from dotenv import load_dotenv
import os
load_dotenv()

from langsmith import Client
client = Client()
print("LangSmith connected:", client.list_projects())