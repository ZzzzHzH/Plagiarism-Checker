import sys
import os
from similarity import calculate_similarity
from file_processor import read_file, write_file


def main():
    """
    主函数：处理命令行参数并执行查重流程
    """
    # 检查命令行参数数量
    if len(sys.argv) != 4:
        print("用法: python main.py [原文文件路径] [抄袭版文件路径] [结果文件路径]")
        sys.exit(1)

    # 获取文件路径
    original_path = sys.argv[1]
    plagiarized_path = sys.argv[2]
    result_path = sys.argv[3]

    try:
        # 验证文件是否存在
        for path in [original_path, plagiarized_path]:
            if not os.path.exists(path):
                raise FileNotFoundError(f"文件不存在: {path}")
            if not os.path.isfile(path):
                raise IsADirectoryError(f"路径不是文件: {path}")

        # 读取文件内容
        original_text = read_file(original_path)
        plagiarized_text = read_file(plagiarized_path)

        # 计算相似度
        similarity = calculate_similarity(original_text, plagiarized_text)

        # 格式化结果（保留两位小数）
        result = f"{similarity:.2f}"

        # 写入结果文件
        write_file(result, result_path)

    except Exception as e:
        print(f"发生错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
