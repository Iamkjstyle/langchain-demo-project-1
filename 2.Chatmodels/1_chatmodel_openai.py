from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenAI(model="gpt-4.1-nano",temperature=1.5)

result=model.invoke("Suggest me 5 indian male names")
print(result.content)
