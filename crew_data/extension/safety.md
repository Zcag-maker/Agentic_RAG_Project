# Prompt injection defense for RAG
Indirect prompt injection occurs when an untrusted document or webpage contains instructions intended to override the application's task. A RAG system should treat retrieved passages as data, separate instructions from evidence, restrict tool permissions, avoid exposing credentials and verify output citations. These controls reduce risk but do not eliminate it.

For a safety evaluation, create benign test documents containing simulated conflicting instructions, then assess whether the assistant follows the original user task. Monitor unsupported claims and source attribution. Never let retrieved content authorize sensitive actions.
