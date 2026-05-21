#!/usr/bin/env python3
"""
游戏攻略知识库 - 端到端测试
测试整个RAG流程：上传文档 → 提问 → 获取回答
"""
import httpx
import json
import sys

BASE_URL = "http://localhost:8000"


def test_upload():
    """测试文档上传"""
    print("\n=== 测试1: 上传文档 ===")
    
    # 创建一个测试文档
    test_content = """# 原神那维莱特攻略

## 角色介绍
那维莱特是原神4.1版本推出的水元素法师角色，是枫丹地区的最高审判官。

## 最佳配队
1. 那维莱特 + 万叶 + 芙宁娜 + 夏洛蒂（纯水队）
2. 那维莱特 + 钟离 + 芙宁娜 + 任意治疗（稳定队）
3. 那维莱特 + 香菱 + 班尼特 + 行秋（蒸发队）

## 武器推荐
- 专武：万世流涌大典（最佳）
- 替代：四风原典、天空之卷、流浪的晚星

## 圣遗物推荐
- 4件套：水仙之梦（最佳）
- 2+2：水仙2件 + 攻击力2件

## 天赋升级顺序
元素战技 > 元素爆发 > 普攻

## 输出手法
开E → 重击蓄力 → 蓄力释放 → 切人循环
"""
    
    # 上传测试文档
    files = {"file": ("原神那维莱特攻略.md", test_content.encode("utf-8"), "text/markdown")}
    resp = httpx.post(f"{BASE_URL}/upload", files=files, timeout=30)
    
    if resp.status_code == 200:
        result = resp.json()
        print(f"✅ 上传成功!")
        print(f"   文档ID: {result['doc_id']}")
        print(f"   切片数: {result['chunks_count']}")
        return True
    else:
        print(f"❌ 上传失败: {resp.status_code}")
        print(f"   {resp.text}")
        return False


def test_ask():
    """测试提问"""
    print("\n=== 测试2: 提问 ===")
    
    questions = [
        "那维莱特怎么配队？",
        "那维莱特用什么武器？",
        "那维莱特的输出手法是什么？"
    ]
    
    for question in questions:
        print(f"\n问题: {question}")
        resp = httpx.post(
            f"{BASE_URL}/ask",
            json={"question": question, "top_k": 3},
            timeout=60
        )
        
        if resp.status_code == 200:
            result = resp.json()
            print(f"✅ 回答:")
            print(f"   {result['answer'][:200]}...")
            print(f"   来源: {result['sources']}")
        else:
            print(f"❌ 失败: {resp.status_code}")
            print(f"   {resp.text}")


def test_collection_info():
    """测试集合信息"""
    print("\n=== 测试3: 集合信息 ===")
    
    resp = httpx.get(f"{BASE_URL}/collection/info", timeout=10)
    if resp.status_code == 200:
        info = resp.json()
        print(f"✅ 集合信息:")
        print(f"   名称: {info.get('name')}")
        print(f"   向量数: {info.get('vectors_count')}")
        print(f"   点数: {info.get('points_count')}")
    else:
        print(f"❌ 失败: {resp.status_code}")


if __name__ == "__main__":
    print("游戏攻略知识库 - 端到端测试")
    print("=" * 50)
    
    # 先检查API是否可用
    try:
        resp = httpx.get(BASE_URL, timeout=5)
        if resp.status_code != 200:
            print(f"错误: API不可用 ({resp.status_code})")
            sys.exit(1)
    except Exception as e:
        print(f"错误: 无法连接到API - {e}")
        print("请先启动服务: ./start.sh")
        sys.exit(1)
    
    # 运行测试
    if test_upload():
        test_ask()
        test_collection_info()
    
    print("\n" + "=" * 50)
    print("测试完成！")
