from langchain_community.retrievers import WikipediaRetriever
from langchain_community.utilities import WikipediaAPIWrapper

retriever  = WikipediaRetriever(top_k_results=2, lang='en',wiki_client=WikipediaAPIWrapper())
try:
    query='History of India–Pakistan relations'
    docs=retriever.invoke(query)
    print(docs[0].page_content[:])
except Exception as e:
    print(e)