# Embeddings and vector search
Text embeddings represent passages as numerical vectors. Semantic search ranks passages by similarity rather than exact keyword matching. FAISS supports efficient nearest-neighbor search. With normalized vectors, squared Euclidean distance and cosine similarity induce the same ranking; lower squared distance indicates a closer match.

PCA projects high-dimensional vectors into fewer dimensions while preserving as much variance as possible. A two-dimensional visualization can reveal patterns but does not preserve every neighborhood. Evaluating retrieval requires labeled relevant sources, not just attractive clusters.
