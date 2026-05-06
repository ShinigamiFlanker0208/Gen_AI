# vector Stores
## Why were they even needed?
--> lets take an example of movie catlouge system
how a catalog works (movie name genre when released hit/flop actor name)

how does this info came(public api etc)

and this is stored in a database(simplest approach)
- but what if i want to make a recommendation system (how will this be achieved)
- how can this be made
- - keyword matching (first approach)
- the biggest flaw will be sometimes it will give illogical recommendations
- quality principles are compromised

So what can fix this 
- Semantic score maybe the plot
- the main thing is kee for this you need to get the plot of each of it first
- that means make the database first
- embedding wallah yes thats the way to use semantic searches made with the help of embedding of that database

The challenges will be 
- creating embedding vectors
- 2nd will be storing of this embeddings
- 3rd challenge is Semantic Score(obviosuly duhh Cosine similarity)

### All of these challenges are going to be solved by Vector stores the reason why they are so important


## What are Vector Stores
- A vector Store is a system designed to store and retrieve data represented as 
numerical vectors
### Key Features
- Storage ensures that vectors and their associated metadata are retained
whether in memory for quick lookups or on-disk
- Similarity search
- Vector Indexing
- CRUD OPERATIONS
