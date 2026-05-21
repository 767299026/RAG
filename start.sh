#!/bin/bash
# 游戏攻略知识库 - 启动脚本

cd /opt/projects/game-rag

echo "=========================================="
echo "  游戏攻略知识库 - 启动中..."
echo "=========================================="

# 检查Qdrant是否运行
if ! docker ps | grep -q qdrant; then
    echo "错误: Qdrant未运行，请先启动Qdrant"
    echo "运行: docker start qdrant"
    exit 1
fi

echo "Qdrant: ✅ 运行中"
echo "API地址: http://localhost:8000"
echo "API文档: http://localhost:8000/docs"
echo "=========================================="

# 启动FastAPI应用
.venv/bin/python main.py
