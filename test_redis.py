#!/usr/bin/env python3
"""Test Redis connection and basic operations."""

import redis

def test_connection():
    """Test basic Redis connection."""
    print("Testing Redis connection...")

    # Connect to Redis
    client = redis.Redis(
        host='localhost',
        port=6379,
        decode_responses=True
    )

    # Test connection
    try:
        client.ping()
        print("✓ Connected to Redis successfully!")
    except redis.ConnectionError as e:
        print(f"✗ Failed to connect: {e}")
        return False

    # Test basic operations
    print("\nTesting basic operations...")

    # Set a value
    client.set('test_key', 'Hello from Redis!')
    print("✓ Set test_key")

    # Get the value
    value = client.get('test_key')
    print(f"✓ Retrieved test_key: {value}")

    # Set with expiration
    client.setex('temp_key', 10, 'This expires in 10 seconds')
    print("✓ Set temp_key with 10s expiration")

    # Check Redis info
    info = client.info('server')
    print(f"\n✓ Redis version: {info['redis_version']}")

    # Check for vector search module (RediSearch)
    modules = client.module_list()
    print(f"\n✓ Loaded modules:")
    for module in modules:
        print(f"  - {module['name']} v{module['ver']}")

    # Cleanup
    client.delete('test_key', 'temp_key')
    print("\n✓ Cleanup complete")

    return True

if __name__ == '__main__':
    test_connection()
