"""
游戏攻略知识库 - 配置管理
"""
import os
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# MiMo API配置
MIMO_BASE_URL = "https://token-plan-cn.xiaomimimo.com/v1"
MIMO_API_KEY = "tp-csjnsz8gwpwxr3g48jvozx9fwlnu9krge60l063snw6lfbs3"
MIMO_MODEL = "mimo-v2.5-pro"

# Qdrant配置
QDRANT_URL = "http://localhost:6333"
QDRANT_COLLECTION = "game_guides"  # 向量集合名称

# Embedding配置
EMBEDDING_MODEL = "BAAI/bge-small-zh-v1.5"  # 中文小模型，速度快
EMBEDDING_DIM = 512  # 向量维度

# 文档切片配置
CHUNK_SIZE = 500      # 每个切片的最大字符数
CHUNK_OVERLAP = 50    # 切片之间的重叠字符数

# 文件上传配置
UPLOAD_DIR = PROJECT_ROOT / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# 支持的文件类型
SUPPORTED_EXTENSIONS = {".pdf", ".md", ".txt"}
