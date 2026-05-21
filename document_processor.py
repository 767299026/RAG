"""
游戏攻略知识库 - 文档处理模块
负责：文档上传、解析、切片
"""
import os
import uuid
from pathlib import Path
from datetime import datetime

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import markdown

from config import UPLOAD_DIR, SUPPORTED_EXTENSIONS, CHUNK_SIZE, CHUNK_OVERLAP


class Document:
    """文档数据模型"""
    def __init__(self, content: str, metadata: dict):
        self.content = content
        self.metadata = metadata


def save_uploaded_file(file_content: bytes, filename: str) -> Path:
    """保存上传的文件到本地"""
    # 生成唯一文件名
    ext = Path(filename).suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"不支持的文件类型: {ext}，支持: {SUPPORTED_EXTENSIONS}")
    
    unique_name = f"{uuid.uuid4().hex[:12]}_{filename}"
    file_path = UPLOAD_DIR / unique_name
    file_path.write_bytes(file_content)
    return file_path


def parse_pdf(file_path: Path) -> str:
    """解析PDF文件，提取文本"""
    reader = PdfReader(str(file_path))
    text_parts = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)
    return "\n\n".join(text_parts)


def parse_markdown(file_path: Path) -> str:
    """解析Markdown文件，转为纯文本"""
    content = file_path.read_text(encoding="utf-8")
    # 简单处理：去掉Markdown标记，保留纯文本
    # 这里可以用markdown库转HTML再提取，但简单场景直接返回原文也行
    return content


def parse_text(file_path: Path) -> str:
    """解析纯文本文件"""
    return file_path.read_text(encoding="utf-8")


def parse_document(file_path: Path) -> str:
    """根据文件类型解析文档"""
    ext = file_path.suffix.lower()
    
    if ext == ".pdf":
        return parse_pdf(file_path)
    elif ext == ".md":
        return parse_markdown(file_path)
    elif ext == ".txt":
        return parse_text(file_path)
    else:
        raise ValueError(f"不支持的文件类型: {ext}")


def split_document(text: str, source: str, doc_id: str) -> list[Document]:
    """
    将文档文本切分成小片段
    
    Args:
        text: 文档全文
        source: 来源标识（文件名等）
        doc_id: 文档唯一ID
    
    Returns:
        切分后的Document列表
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", "。", "！", "？", ".", "!", "?", "；", ";", " "]
    )
    
    chunks = splitter.split_text(text)
    
    documents = []
    for i, chunk in enumerate(chunks):
        doc = Document(
            content=chunk,
            metadata={
                "doc_id": doc_id,
                "source": source,
                "chunk_index": i,
                "total_chunks": len(chunks),
                "created_at": datetime.now().isoformat()
            }
        )
        documents.append(doc)
    
    return documents


def process_uploaded_file(file_content: bytes, filename: str) -> tuple[str, list[Document]]:
    """
    处理上传的文件：保存 → 解析 → 切片
    
    Returns:
        (doc_id, 切分后的Document列表)
    """
    # 1. 保存文件
    file_path = save_uploaded_file(file_content, filename)
    doc_id = file_path.stem  # 用文件名（不含扩展名）作为文档ID
    
    # 2. 解析文档
    text = parse_document(file_path)
    if not text.strip():
        raise ValueError("文档内容为空")
    
    # 3. 切分文档
    documents = split_document(text, filename, doc_id)
    
    return doc_id, documents
