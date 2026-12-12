# Retrieval-Augmented Generation
Retrieval-augmented generation (RAG) retrieves relevant evidence from an external knowledge base before asking a language model to generate an answer. The retrieved context can help reduce hallucinations but does not guarantee factual accuracy. Retrieval failures, outdated sources and unsupported synthesis can still produce errors.

A typical RAG pipeline loads documents, divides them into chunks, computes embeddings and indexes vectors. At query time, the query is embedded and compared to stored vectors. The highest-ranked passages are passed to the model as context. Source identifiers help users trace claims back to evidence.

Chunk size controls how much context each passage contains. Small chunks may improve precision but lose context; large chunks may include irrelevant information. Overlap preserves continuity at boundaries but increases storage and duplicate retrieval.
