# Performance Report (Baseline)

## Upload Pipeline

| Stage | Time |
|--------|------|
| Save PDF | ~0.01 s |
| Extract Text | ~0.6–0.7 s |
| Split Text | ~0.003 s |
| Load Embedding Model | ~8–9 s |
| Create Vector Store | ~4–12 s |
| Create Retriever | ~0.01 s |

## Question Answering

| Stage | Time |
|--------|------|
| Retrieval | ~0.3 s |
| Load LLM | ~1.9 s |
| Generate Answer | ~158 s |

## Observations

- Embedding model loading is expensive.
- Vector store creation is expensive.
- LLM response generation is the biggest bottleneck on the current hardware.
- Retrieval is already fast.
- The retriever returned duplicate chunks for the test query.