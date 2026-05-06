# What are Retirevers
- Retrievers takes the query scans the entire database finds the relevent docs
and outputs multiple document object
- A func()--> takes query-->works like a search engine in the DB-->outputs the document
- All retrievers are runnables that means ou can form chains
or make a use of retrievers in exisiting chains

## Types of Retrievers

retrievers that work on Data Source:-
- wikipedia retriever
- vector store retriever
- Archive retriever

retrievers on the basis of search-strategy:-
- maximum marginal relevence
- multi-query retriever
- context-compression retriever


## Vector Store retriever
- the most commonly used retriever
--> query converted to embedding-->the query is now searched semantically-->documents data is searched and matched(sem search)--->
the relevent data is retrieved now --> presented to the user


## Maximum Marginal Relevence
- an informational rtrievel algo
- degined to retrieve the document resucing redundancy while maintain high relevence in the search


## MultiQUery Retriever
- kills the ambiguity in users query

## Contextual Compression Retriever
- an advanced retriever that improves retriever quality by compressing documents after retrieval- keeping only the
relevant content based on the user's query 
