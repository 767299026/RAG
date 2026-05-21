"""
游戏攻略知识库 - FastAPI主应用
提供REST API接口
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

from document_processor import process_uploaded_file
from vector_store import VectorStore
from llm_generator import LLMGenerator

# 创建FastAPI应用
app = FastAPI(
    title="游戏攻略知识库",
    description="基于RAG的游戏攻略问答系统",
    version="0.1.0"
)

# CORS中间件 - 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局实例（应用启动时初始化）
vector_store: Optional[VectorStore] = None
llm_generator: Optional[LLMGenerator] = None


@app.on_event("startup")
async def startup_event():
    """应用启动时初始化组件"""
    global vector_store, llm_generator
    
    print("正在初始化向量存储...")
    vector_store = VectorStore()
    
    print("正在初始化LLM生成器...")
    llm_generator = LLMGenerator()
    
    print("应用启动完成！")


# ========== 数据模型 ==========

class QueryRequest(BaseModel):
    """查询请求"""
    question: str
    top_k: int = 5  # 返回前K个相关结果


class QueryResponse(BaseModel):
    """查询响应"""
    answer: str
    sources: list[str]
    search_results: list[dict]


class DocumentInfo(BaseModel):
    """文档信息"""
    doc_id: str
    filename: str
    chunks_count: int


# ========== API接口 ==========

@app.get("/")
async def root():
    """首页"""
    return {
        "message": "游戏攻略知识库 API",
        "version": "0.1.0",
        "endpoints": {
            "上传文档": "POST /upload",
            "提问": "POST /ask",
            "文档列表": "GET /documents",
            "集合信息": "GET /collection/info"
        }
    }


@app.post("/upload", response_model=DocumentInfo)
async def upload_document(file: UploadFile = File(...)):
    """
    上传攻略文档
    
    支持格式：PDF、Markdown、TXT
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="文件名不能为空")
    
    try:
        # 读取文件内容
        content = await file.read()
        
        # 处理文档：保存 → 解析 → 切片
        doc_id, documents = process_uploaded_file(content, file.filename)
        
        # 向量化并存入Qdrant
        chunks_count = vector_store.add_documents(documents)
        
        return DocumentInfo(
            doc_id=doc_id,
            filename=file.filename,
            chunks_count=chunks_count
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"处理文档失败: {str(e)}")


@app.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    """
    提问接口：基于知识库回答游戏攻略问题
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="问题不能为空")
    
    try:
        # 1. 向量检索相关文档
        search_results = vector_store.search(
            query=request.question,
            top_k=request.top_k
        )
        
        # 2. 用LLM生成回答
        answer, sources = llm_generator.generate_with_sources(
            query=request.question,
            search_results=search_results
        )
        
        return QueryResponse(
            answer=answer,
            sources=sources,
            search_results=search_results
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"回答问题失败: {str(e)}")


@app.get("/documents")
async def list_documents():
    """获取已上传的文档列表"""
    from config import UPLOAD_DIR
    
    documents = []
    for file_path in UPLOAD_DIR.iterdir():
        if file_path.is_file():
            documents.append({
                "filename": file_path.name,
                "size": file_path.stat().st_size,
                "created_at": file_path.stat().st_ctime
            })
    
    return {"documents": documents}


@app.get("/collection/info")
async def get_collection_info():
    """获取向量集合信息"""
    try:
        info = vector_store.get_collection_info()
        return info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ========== 启动入口 ==========

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
