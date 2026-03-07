#!/usr/bin/env python3
"""Example: Using RedisVL for vector similarity search."""

import numpy as np
from redisvl.index import SearchIndex
from redisvl.query import VectorQuery
from redisvl.schema import IndexSchema

def create_sample_index():
    """Create a sample vector index for document search."""

    # Define schema for our documents
    schema = {
        "index": {
            "name": "docs",
            "prefix": "doc:",
        },
        "fields": [
            {"name": "text", "type": "text"},
            {"name": "category", "type": "tag"},
            {"name": "embedding", "type": "vector",
             "attrs": {
                 "dims": 384,
                 "distance_metric": "cosine",
                 "algorithm": "flat",
             }
            }
        ]
    }

    # Create index
    index = SearchIndex.from_dict(schema)

    # Connect and create
    index.connect("redis://localhost:6379")
    index.create(overwrite=True)

    print(f"✓ Created index: {index.name}")
    print(f"✓ Index schema: {index.schema}")

    return index


def add_sample_documents(index):
    """Add sample documents with random embeddings."""

    # Sample documents
    docs = [
        {
            "text": "Python is a high-level programming language.",
            "category": "programming",
            "embedding": np.random.rand(384).astype(np.float32).tobytes()
        },
        {
            "text": "Redis is an in-memory data structure store.",
            "category": "database",
            "embedding": np.random.rand(384).astype(np.float32).tobytes()
        },
        {
            "text": "Machine learning models require large datasets.",
            "category": "ai",
            "embedding": np.random.rand(384).astype(np.float32).tobytes()
        },
        {
            "text": "Vector databases enable semantic search.",
            "category": "database",
            "embedding": np.random.rand(384).astype(np.float32).tobytes()
        },
    ]

    # Load documents
    keys = index.load(docs)
    print(f"\n✓ Loaded {len(keys)} documents")

    return docs


def search_similar(index, query_embedding, category_filter=None):
    """Search for similar documents."""

    # Create vector query
    query = VectorQuery(
        vector=query_embedding,
        vector_field_name="embedding",
        return_fields=["text", "category"],
        num_results=3
    )

    # Add filter if provided
    if category_filter:
        query.set_filter(f"@category:{{{category_filter}}}")

    # Execute search
    results = index.query(query)

    return results


def main():
    """Main example workflow."""

    print("=" * 60)
    print("RedisVL Vector Search Example")
    print("=" * 60)

    # Create index
    index = create_sample_index()

    # Add documents
    docs = add_sample_documents(index)

    # Perform vector search
    print("\n" + "=" * 60)
    print("Searching for similar documents...")
    print("=" * 60)

    # Generate a random query vector
    query_vector = np.random.rand(384).astype(np.float32).tobytes()

    # Search without filter
    print("\n1. Search all categories:")
    results = search_similar(index, query_vector)
    for i, doc in enumerate(results, 1):
        print(f"   {i}. [{doc['category']}] {doc['text']}")

    # Search with filter
    print("\n2. Search only 'database' category:")
    results = search_similar(index, query_vector, category_filter="database")
    for i, doc in enumerate(results, 1):
        print(f"   {i}. [{doc['category']}] {doc['text']}")

    print("\n" + "=" * 60)
    print("Next steps:")
    print("  1. Replace random embeddings with real embeddings")
    print("     (use OpenAI, Sentence Transformers, etc.)")
    print("  2. Add your own documents and metadata")
    print("  3. Build RAG pipeline with LLM integration")
    print("=" * 60)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nMake sure Redis is running:")
        print("  docker ps | grep redis")
