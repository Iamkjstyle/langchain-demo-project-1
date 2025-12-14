from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm=ChatOpenAI()
prompt=PromptTemplate(
    template="generate 5 interesting fact about {topic}",
    input_variables=["topic"]
)
parser=StrOutputParser()
chain=prompt|llm|parser


topic = "apple macbook's"
print(f"Invoking chain with topic: {topic}")
result = chain.invoke({"topic": topic})
print(result)

chain.get_graph().print_ascii()

