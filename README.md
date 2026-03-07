# RAG Project with Redis and RedisVL

A vector database setup using Redis Stack and RedisVL for RAG (Retrieval-Augmented Generation) applications.

## Project Structure

```
ragproject/
├── docker-compose.yml      # Redis Stack service configuration
├── requirements.txt        # Python dependencies (redis, redisvl)
├── .env.example           # Environment variable template
├── SERVICES.md            # Detailed service documentation
├── test_redis.py          # Redis connection test
├── example_vectordb.py    # Vector search example
└── README.md              # This file
```

## Quick Start

### 1. Start Services with Docker Compose

```bash
# Start Redis Stack (includes Redis + vector search modules)
docker-compose up -d

# Verify services are running
docker-compose ps

# View logs (optional)
docker-compose logs -f redis-stack
```

**Services Started:**
- **Redis Stack** on `localhost:6379`
  - Used by Python `redis` client (basic operations)
  - Used by Python `redisvl` client (vector search)
  - Includes modules: RediSearch, RedisJSON, RedisTimeSeries, RedisBloom
- **RedisInsight UI** on `http://localhost:8001`
  - Web-based Redis management and monitoring
- **Persistent Storage**
  - Docker volume: `ragproject_redis-data`
  - Data persists across container restarts

### 2. Setup Python Environment

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies from requirements.txt
pip install -r requirements.txt

# Verify installation
pip list | grep redis
# Should show:
#   redis       7.1.1
#   redisvl     0.15.0
```

### 3. Test Your Setup

```bash
# Test Redis connection
python test_redis.py

# Run vector search example
python example_vectordb.py

# Access RedisInsight UI (optional)
open http://localhost:8001
```

## Docker Compose Configuration

The `docker-compose.yml` file defines your Redis infrastructure:

**Key Configuration:**
- **Image**: `redis/redis-stack:latest`
- **Ports**: 6379 (Redis) and 8001 (RedisInsight)
- **Volume**: Persistent storage at `ragproject_redis-data`
- **Restart Policy**: `unless-stopped`
- **Health Check**: Pings Redis every 10 seconds

**Common Commands:**
```bash
# Stop services (keeps data)
docker-compose down

# Stop and remove all data
docker-compose down -v

# Restart a service
docker-compose restart redis-stack

# View resource usage
docker stats redis-stack
```

For detailed service information, see [SERVICES.md](SERVICES.md).

## Configuration

### Environment Variables (Optional)

Copy `.env.example` to `.env` and customize:
```bash
cp .env.example .env
```

**Available Settings:**
- `REDIS_HOST=localhost` - Redis server hostname
- `REDIS_PORT=6379` - Redis server port
- `REDISINSIGHT_URL=http://localhost:8001` - RedisInsight web UI

To enable Redis password authentication, uncomment in `docker-compose.yml`:
```yaml
environment:
  REDIS_ARGS: "--requirepass yourpassword"
```

## What is RedisVL?

**RedisVL** (Redis Vector Library) is purpose-built for RAG (Retrieval-Augmented Generation) applications:

- **Vector similarity search**: Find semantically similar documents
- **Hybrid search**: Combine vector search with filtering
- **Index management**: Create and manage vector indexes
- **Integration**: Works with popular embedding models (OpenAI, Hugging Face, Cohere)

### Key Features

1. **Vector Storage & Search**: Store embeddings and perform similarity search
2. **Metadata Filtering**: Filter results by attributes (date, category, etc.)
3. **Hybrid Queries**: Combine vector similarity with Redis queries
4. **Batch Operations**: Efficiently load and query large datasets

### Port Usage

| Port | Service | Client | Purpose |
|------|---------|--------|---------|
| 6379 | Redis Server | `redis` Python package | Basic Redis operations |
| 6379 | Redis Server | `redisvl` Python package | Vector search operations |
| 8001 | RedisInsight | Web Browser | Redis GUI management |

## Next Steps

### Completed Setup ✅
- Docker Compose configuration for Redis Stack
- Python virtual environment with `redis` and `redisvl`
- Connection test script (`test_redis.py`)
- Vector search example (`example_vectordb.py`)
- Persistent data storage
- RedisInsight UI for monitoring

### Next: Build Your RAG Pipeline ➡️

1. **Add Real Embeddings**
   - Replace random embeddings with actual models
   - Options: OpenAI, Sentence Transformers, Cohere, etc.
   - Add to `requirements.txt`: `openai`, `sentence-transformers`, etc.

2. **Load Your Data**
   - Import your documents
   - Generate embeddings for each document
   - Store in Redis with metadata (category, date, source, etc.)

3. **Integrate with LLM**
   - Implement semantic search for relevant context
   - Pass retrieved context to LLM (ChatGPT, Claude, etc.)
   - Build RAG query pipeline

4. **Scale & Optimize**
   - Adjust vector dimensions and distance metrics
   - Add hybrid search with filters
   - Configure resource limits in `docker-compose.yml`

## Resources

- **Redis Stack Docs**: https://redis.io/docs/stack/
- **RedisVL Docs**: https://www.redisvl.com/
- **Service Details**: See [SERVICES.md](SERVICES.md) for complete documentation

## Troubleshooting

**Services won't start:**
```bash
docker-compose down
docker-compose up -d
docker-compose logs -f
```

**Connection refused:**
- Ensure ports 6379 and 8001 are not in use
- Check Docker is running: `docker ps`

**Data persistence:**
- Volume name: `ragproject_redis-data`
- List volumes: `docker volume ls`
- Inspect volume: `docker volume inspect ragproject_redis-data`
