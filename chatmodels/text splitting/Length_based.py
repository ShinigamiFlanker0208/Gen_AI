from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


text='''Some documents have an inherent structure, such as HTML, Markdown, or JSON files. In these cases, it’s beneficial to split the document based on its structure, as it often naturally groups semantically related text. Key benefits of structure-based splitting:
Preserves the logical organization of the document
Maintains context within each chunk
Can be more effective for downstream tasks like retrieval or summarization
'''

splitter=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
) ##splitting in the form of char (one char at a time)
result=splitter.split_text(text)
# print(result[0])

splitter2=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator='\n\n'## splitting the document in the form of tokens/words
)

result2=splitter2.split_text(text)
# print(result2[0])



# splitting the document based on length
loader=PyPDFLoader(r"D:\devan\Documents\FLOWGENIX REPORT.pdf")
docs=loader.load()

splitter3=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)

result3=splitter3.split_documents(docs)
print(result3[0])



splitter4=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0, #text_structured_based
)