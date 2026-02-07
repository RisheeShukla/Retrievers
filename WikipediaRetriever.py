from dotenv import load_dotenv
from langchain_community.retrievers import  WikipediaRetriever

query="the geopolitical history of india and pakistan from the perspective of a chinese"
retriever=WikipediaRetriever(top_k_results=2,lang='en')
docs=retriever.invoke(query)
print(docs)
# you have to pip install wikipedia to run it.