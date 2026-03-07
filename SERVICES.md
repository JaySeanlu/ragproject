# Services Overview

## Running Services

### Redis Stack Container
- **Image**: `redis/redis-stack:latest`
- **Container Name**: `redis-stack`
- **Status**: Managed by docker-compose

#### Ports
| Port | Service | Used By | Purpose |
|------|---------|---------|---------|
| 6379 | Redis Server | Python `redis` client | Primary Redis connection for data operations |
| 6379 | Redis Server | Python `redisvl` client | Vector search and index operations |
| 8001 | RedisInsight | Web Browser | GUI for Redis management and monitoring |

#### Included Redis Modules
- **RediSearch** (search) - Full-text search and vector similarity
- **RedisJSON** (ReJSON) - JSON document storage
- **RedisTimeSeries** (timeseries) - Time-series data
- **RedisBloom** (bf) - Probabilistic data structures
- **RedisGears** (redisgears_2) - Serverless engine

#### Storage
- **Volume**: `ragproject_redis-data`
- **Mount Point**: `/data` (inside container)
- **Persistence**: Data survives container restarts

## Python Dependencies

### Installed Packages
```
redis==7.1.1         # Low-level Redis client
redisvl==0.15.0      # Vector library for RAG applications
```

### Connection Configuration
```python
# Redis connection
import redis
client = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

# RedisVL connection
from redisvl.index import SearchIndex
index.connect("redis://localhost:6379")
```

## Docker Compose Commands

```bash
# Start services
docker-compose up -d

# View status
docker-compose ps

# View logs
docker-compose logs -f redis-stack

# Stop services (keeps data)
docker-compose down

# Stop and remove all data
docker-compose down -v

# Restart service
docker-compose restart redis-stack
```

## Resource Usage

### Default Configuration
- No CPU limits set
- No memory limits set
- Restart policy: `unless-stopped`

### Optional Limits (commented in docker-compose.yml)
- CPU: 1.0 core max
- Memory: 512MB max

## Access Points

1. **Redis CLI** (from container):
   ```bash
   docker-compose exec redis-stack redis-cli
   ```

2. **RedisInsight UI**:
   - URL: http://localhost:8001
   - Browser-based interface
   - View data, run commands, monitor performance

3. **Python Applications**:
   - Connect via `localhost:6379`
   - Examples: `test_redis.py`, `example_vectordb.py`
