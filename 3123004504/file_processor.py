def read_file(file_path):
    """
    读取文件内容

    参数:
        file_path: 文件路径

    返回:
        str: 文件内容

    异常:
        IOError: 读取文件失败时抛出
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except IOError as e:
        raise IOError(f"读取文件失败: {file_path}, 错误: {str(e)}")


def write_file(content, file_path):
    """
    写入内容到文件

    参数:
        content: 要写入的内容
        file_path: 文件路径

    异常:
        IOError: 写入文件失败时抛出
    """
    try:
        # 确保目录存在
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
    except IOError as e:
        raise IOError(f"写入文件失败: {file_path}, 错误: {str(e)}")
