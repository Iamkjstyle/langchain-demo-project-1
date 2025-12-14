import sys
print(f"Python executable: {sys.executable}")

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnableParallel

load_dotenv()

model1=ChatOpenAI()

model2 = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

prompt1=PromptTemplate(
    template="generate short and simple notes from the following text \n{text}",
    input_variables=["text"]
)

prompt2=PromptTemplate(
    template="generate 5 short questions and answers from the following text\n{text}",
    input_variables=["text"]
)

prompt3=PromptTemplate(
    template="Merge the provided notes and quiz into a single document \n notes ->{notes}\n quiz ->{quiz}",
    input_variables=["notes","quiz"]
)
parser=StrOutputParser()

parallel_chain=RunnableParallel({
    "notes": prompt1 | model1 | parser,
    "quiz": prompt2 | model2 | parser
}
)
merge_chain= prompt3 | model1 | parser
chain=parallel_chain | merge_chain
text="""Elon Musk's career is a masterclass in perseverance, 
defined by his refusal to quit when faced with seemingly insurmountable odds.
During the formative years of his companies, failure was not just a possibility,
but a recurring reality. At SpaceX, the first three launches of the Falcon 1 rocket ended in spectacular explosions, 
burning through capital and credibility. With enough funding for only one more attempt,
and many experts urging him to abandon the venture, Musk pushed his team to persevere,
leading to a successful fourth launch that secured a vital NASA contract and the company's future.
Simultaneously, during the 2008 financial crisis,
Tesla was on the brink of bankruptcy, plagued by production problems with the Roadster and dwindling cash reserves.
Faced with the choice of saving one company or losing both, 
Musk famously invested the last of his personal fortune from the PayPal sale into them. 
He worked relentlessly, often sleeping on the factory floor, driven by an unwavering belief in his mission to accelerate sustainable energy and make humanity multi-planetary.
His story is not one of avoiding failure, but of confronting it head-on and refusing to let it be the final word.
"""


result = chain.invoke({"text": text})
print(result)