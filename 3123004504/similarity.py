import jieba
import math
from collections import defaultdict


def calculate_similarity(text1, text2):
    """
    计算两个文本的相似度

    参数:
        text1: 第一个文本
        text2: 第二个文本

    返回:
        float: 相似度值，范围0-1
    """
    # 处理空文本情况
    if not text1 and not text2:
        return 1.0
    if not text1 or not text2:
        return 0.0

    # 分词
    words1 = jieba.lcut(text1)
    words2 = jieba.lcut(text2)

    # 计算词频
    freq1 = defaultdict(int)
    freq2 = defaultdict(int)

    for word in words1:
        freq1[word] += 1
    for word in words2:
        freq2[word] += 1

    # 获取所有唯一词
    all_words = set(freq1.keys()).union(set(freq2.keys()))

    # 计算TF-IDF向量（简化版，这里使用词频作为权重）
    vector1 = [freq1[word] for word in all_words]
    vector2 = [freq2[word] for word in all_words]

    # 计算余弦相似度
    dot_product = sum(a * b for a, b in zip(vector1, vector2))
    norm1 = math.sqrt(sum(a * a for a in vector1))
    norm2 = math.sqrt(sum(b * b for b in vector2))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)
