"""
Qdrant 默认无认证，这里演示如何在代码层面做基础保护。
生产环境建议：
1. Qdrant启动时设置 API Key
2. 或者通过 Nginx/防火墙限制访问
"""

# 方法1：Docker启动时加 API Key（推荐）
# docker run -d --name qdrant \
#   -p 6333:6333 -p 6334:6334 \
#   -v /opt/projects/game-rag/qdrant_storage:/qdrant/storage \
#   -e QDRANT__SERVICE__API_KEY="your-secret-key-here" \
#   qdrant/qdrant:latest

# 方法2：客户端连接时带 Key
# from qdrant_client import QdrantClient
# client = QdrantClient(url="http://localhost:6333", api_key="your-secret-key-here")

print("Qdrant 认证配置说明：")
print("1. 默认无认证，适合本地开发")
print("2. 生产环境建议加 API Key 或用防火墙限制")
print("3. 我们先不加，MVP阶段先跑通功能")
