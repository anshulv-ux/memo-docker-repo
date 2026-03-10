# mem0_config.py

def get_mem0_config():
    return {
        "vector_store": {
            "provider": "pgvector",
            "config": {
                "host": "localhost",
                "port": 8432,
                "dbname": "postgres",
                "user": "postgres",
                "password": "postgres",
                "embedding_model_dims": 768,
                "collection_name": "mem0_memories",
            },
        },
        "graph_store": {
            "provider": "neo4j",
            "config": {
                "url": "bolt://localhost:8687",
                "username": "neo4j",
                "password": "mem0graph",
            },
        },
        "llm": {
            "provider": "ollama",
            "config": {
                "model": "llama3.1:latest",
                "temperature": 0,
                "max_tokens": 500,
                "ollama_base_url": "http://localhost:11434",
            },
        },
        "embedder": {
            "provider": "ollama",
            "config": {
                "model": "nomic-embed-text:latest",
                "ollama_base_url": "http://localhost:11434",
                "embedding_dims": 768,
            },
        },
    }