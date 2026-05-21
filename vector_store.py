"""
游戏攻略知识库 - 向量存储模块
负责：文本向量化、存入Qdrant、向量检索
"""
import uuid
import hashlib
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct, Filter, FieldCondition, MatchValue
from fastembed import TextEmbedding

from config import QDRANT_URL, QDRANT_COLLECTION, EMBEDDING_MODEL, EMBEDDING_DIM
from document_processor import Document


class VectorStore:
    """向量存储管理器"""
    
    def __init__(self):
        # 初始化Qdrant客户端
        self.client = QdrantClient(url=QDRANT_URL)
        
        # 初始化Embedding模型（首次会自动下载模型）
        print(f"Loading embedding model: {EMBEDDING_MODEL}")
        self.embedding_model = TextEmbedding(model_name=EMBEDDING_MODEL)
        print("Embedding model loaded!")
        
        # 确保集合存在
        self._ensure_collection()
    
    def _ensure_collection(self):
        """确保Qdrant集合存在"""
        collections = self.client.get_collections().collections
        collection_names = [c.name for c in collections]
        
        if QDRANT_COLLECTION not in collection_names:
            print(f"Creating collection: {QDRANT_COLLECTION}")
            self.client.create_collection(
                collection_name=QDRANT_COLLECTION,
                vectors_config=VectorParams(
                    size=EMBEDDING_DIM,
                    distance=Distance.COSINE
                )
            )
            print(f"Collection {QDRANT_COLLECTION} created!")
        else:
            print(f"Collection {QDRANT_COLLECTION} already exists")
    
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """将文本列表转换为向量"""
        embeddings = list(self.embedding_model.embed(texts))
        return [emb.tolist() for emb in embeddings]
    
    @staticmethod
    def _generate_point_id(doc_id: str, chunk_index: int) -> str:
        """生成确定性的唯一Point ID（UUID格式）"""
        raw = f"{doc_id}:{chunk_index}"
        hex_str = hashlib.md5(raw.encode()).hexdigest()
        # 转为UUID格式: 8-4-4-4-12
        return f"{hex_str[:8]}-{hex_str[8:12]}-{hex_str[12:16]}-{hex_str[16:20]}-{hex_str[20:32]}"

    def add_documents(self, documents: list[Document]) -> int:
        """
        将文档列表向量化并存入Qdrant
        
        Args:
            documents: Document对象列表
        
        Returns:
            存入的文档数量
        """
        if not documents:
            return 0
        
        # 提取文本内容
        texts = [doc.content for doc in documents]
        
        # 批量向量化
        print(f"Embedding {len(texts)} chunks...")
        embeddings = self.embed_texts(texts)
        
        # 构建Point对象，使用确定性UUID避免ID冲突
        points = []
        for doc, embedding in zip(documents, embeddings):
            point_id = self._generate_point_id(
                doc.metadata.get("doc_id", ""),
                doc.metadata.get("chunk_index", 0)
            )
            point = PointStruct(
                id=point_id,
                vector=embedding,
                payload={
                    "content": doc.content,
                    **doc.metadata
                }
            )
            points.append(point)
        
        # 批量存入Qdrant
        print(f"Inserting {len(points)} points into Qdrant...")
        self.client.upsert(
            collection_name=QDRANT_COLLECTION,
            points=points
        )
        
        return len(points)
    
    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """
        向量检索：根据查询文本找到最相关的文档片段
        
        Args:
            query: 用户查询文本
            top_k: 返回前K个结果
        
        Returns:
            检索结果列表，每个结果包含content和score
        """
        from qdrant_client.models import QueryRequest
        
        # 将查询文本向量化
        query_embedding = self.embed_texts([query])[0]
        
        # 在Qdrant中搜索（新版API用query_points）
        results = self.client.query_points(
            collection_name=QDRANT_COLLECTION,
            query=query_embedding,
            limit=top_k
        )
        
        # 格式化结果
        formatted_results = []
        for point in results.points:
            formatted_results.append({
                "content": point.payload.get("content", ""),
                "source": point.payload.get("source", "未知来源"),
                "score": point.score,
                "doc_id": point.payload.get("doc_id", ""),
                "chunk_index": point.payload.get("chunk_index", 0)
            })
        
        return formatted_results
    
    def delete_by_doc_id(self, doc_id: str) -> int:
        """
        根据doc_id删除该文档的所有向量
        
        Args:
            doc_id: 文档ID（即文件名前缀）
        
        Returns:
            删除的点数量
        """
        from qdrant_client.models import Filter, FieldCondition, MatchValue
        
        # 先搜索该doc_id的所有点
        result = self.client.scroll(
            collection_name=QDRANT_COLLECTION,
            scroll_filter=Filter(
                must=[FieldCondition(
                    key="doc_id",
                    match=MatchValue(value=doc_id)
                )]
            ),
            limit=1000,
            with_payload=False,
            with_vectors=False
        )
        
        points = result[0]
        if not points:
            return 0
        
        point_ids = [p.id for p in points]
        self.client.delete(
            collection_name=QDRANT_COLLECTION,
            points_selector=point_ids
        )
        
        return len(point_ids)
    
    def get_collection_info(self) -> dict:
        """获取集合信息"""
        info = self.client.get_collection(QDRANT_COLLECTION)
        return {
            "name": QDRANT_COLLECTION,
            "indexed_vectors_count": info.indexed_vectors_count,
            "points_count": info.points_count,
            "segments_count": info.segments_count,
            "status": str(info.status)
        }
