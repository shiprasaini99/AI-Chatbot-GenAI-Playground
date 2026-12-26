from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Three sentences
sentences = [
    "I love dogs",
    "I like puppies",
    "I enjoy programming"
]

# Convert sentences into vectors
vectors = embeddings.embed_documents(sentences)

# Calculate similarity
similarity = cosine_similarity(vectors)

print(similarity)