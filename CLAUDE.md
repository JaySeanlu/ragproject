# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Start Redis Stack (required before running any Python scripts)
docker-compose up -d

# Verify Redis is running
docker-compose ps

# Test Redis connection and loaded modules
python test_redis.py

# Run vector search example
python example_vectordb.py

# Redis CLI access
docker-compose exec redis-stack redis-cli

# Stop services (data persists in volume)
docker-compose down

# Stop and wipe all data
docker-compose down -v
```

## Architecture

This project is a **RAG (Retrieval-Augmented Generation) foundation** — it provides the vector database infrastructure but not yet a full pipeline.

**Stack:**
- **Redis Stack** (Docker): Single container providing Redis + RediSearch (vector search), RedisJSON, RedisTimeSeries, RedisBloom, and RedisGears. All accessed on port 6379; RedisInsight UI on port 8001.
- **`redis` (7.1.1)**: Low-level Python client for basic key/value operations.
- **`redisvl` (0.15.0)**: Higher-level Python library for vector index management and similarity search. Used for all RAG-related operations.

**Vector index pattern** (see `example_vectordb.py`):
- Schemas are defined as dicts with `index` and `fields` sections, then instantiated via `SearchIndex.from_dict()`
- Indexes connect to Redis with `index.connect("redis://localhost:6379")`
- Documents are loaded as dicts with embeddings stored as `np.float32.tobytes()`
- Queries use `VectorQuery` with optional tag filters via `query.set_filter()`

**Current state:** Embeddings in `example_vectordb.py` are random (`np.random.rand`). The next step is replacing these with real embeddings from a model (e.g., OpenAI, Sentence Transformers) and integrating an LLM for the retrieval → generation step.

**Data persistence:** Redis data is stored in the `ragproject_redis-data` Docker volume and survives container restarts.
