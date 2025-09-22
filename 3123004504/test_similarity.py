import sys
import unittest
import os
import tempfile
from similarity import calculate_similarity
from file_processor import read_file, write_file
import main



class TestPaperPlagiarismChecker(unittest.TestCase):

    def test_identical_texts(self):
        """测试完全相同的文本"""
        text = "今天是星期天，天气晴，今天晚上我要去看电影。"
        similarity = calculate_similarity(text, text)
        self.assertAlmostEqual(similarity, 1.0, places=2)

    def test_example_texts(self):
        """测试示例中的原文和抄袭版"""
        original = "今天是星期天，天气晴，今天晚上我要去看电影。"
        plagiarized = "今天是周天，天气晴朗，我晚上要去看电影。"
        similarity = calculate_similarity(original, plagiarized)
        # 预期相似度约为0.7-0.85之间
        self.assertGreater(similarity, 0.7)
        self.assertLess(similarity, 0.85)

    def test_completely_different(self):
        """测试完全不同的文本"""
        text1 = "这是一段原创内容，讲述了一个有趣的故事。"
        text2 = "Python是一种流行的编程语言，以其简洁的语法而闻名。"
        similarity = calculate_similarity(text1, text2)
        self.assertLess(similarity, 0.1)

    def test_empty_texts(self):
        """测试空文本情况"""
        self.assertEqual(calculate_similarity("", ""), 1.0)
        self.assertEqual(calculate_similarity("测试文本", ""), 0.0)
        self.assertEqual(calculate_similarity("", "测试文本"), 0.0)

    def test_special_characters(self):
        """测试包含特殊字符的文本"""
        text1 = "Hello, 世界！这是一个测试。"
        text2 = "Hello, 世界！这是另一个测试。"
        similarity = calculate_similarity(text1, text2)
        self.assertGreater(similarity, 0.7)

    def test_short_sentences(self):
        """测试短句子的相似度"""
        text1 = "我爱编程"
        text2 = "我喜欢编程"
        similarity = calculate_similarity(text1, text2)
        self.assertGreater(similarity, 0.5)
        self.assertLess(similarity, 0.8)

    def test_long_texts(self):
        """测试长文本的相似度"""
        text1 = "Java是一种广泛使用的计算机编程语言，拥有跨平台、面向对象、泛型编程的特性，广泛应用于企业级Web应用开发和移动应用开发。Java编程语言是个简单、面向对象、分布式、解释性、健壮、安全与系统无关、可移植、高性能、多线程和动态的语言。"
        text2 = "Java是一种被广泛使用的编程语言，它具有跨平台、面向对象和泛型编程等特性，主要应用于企业级Web应用和移动应用开发。Java是一种简单、面向对象、分布式、解释性、健壮、安全、可移植、高性能、多线程和动态的语言。"
        similarity = calculate_similarity(text1, text2)
        self.assertGreater(similarity, 0.85)

    def test_partially_similar(self):
        """测试部分相似的文本"""
        text1 = "机器学习是人工智能的一个分支，它使计算机系统能够自动学习和改进，而无需明确编程。监督学习、无监督学习和强化学习是机器学习的主要类型。"
        text2 = "人工智能是一个广泛的研究领域，包括机器学习、自然语言处理和计算机视觉等分支。机器学习使计算机能够从数据中学习并改进。"
        similarity = calculate_similarity(text1, text2)
        self.assertGreater(similarity, 0.3)
        self.assertLess(similarity, 0.6)

    def test_file_operations(self):
        """测试文件读写功能"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("测试文件内容")
            temp_path = f.name

        content = read_file(temp_path)
        self.assertEqual(content, "测试文件内容")

        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            write_path = f.name

        write_file("写入测试", write_path)
        self.assertEqual(read_file(write_path), "写入测试")

        # 清理临时文件
        os.unlink(temp_path)
        os.unlink(write_path)

    def test_main_function(self):
        """测试主函数流程"""
        # 创建临时文件
        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("今天是星期天，天气晴，今天晚上我要去看电影。")
            orig_path = f.name

        with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as f:
            f.write("今天是周天，天气晴朗，我晚上要去看电影。")
            plag_path = f.name

        result_path = tempfile.mktemp()

        # 执行主函数
        original_argv = sys.argv
        sys.argv = ['main.py', orig_path, plag_path, result_path]
        main.main()
        sys.argv = original_argv

        # 检查结果
        with open(result_path, 'r', encoding='utf-8') as f:
            result = f.read()

        # 结果应该是两位小数的浮点数
        try:
            value = float(result)
            self.assertGreaterEqual(value, 0.0)
            self.assertLessEqual(value, 1.0)
        except ValueError:
            self.fail("结果文件内容不是有效的浮点数")

        # 清理临时文件
        os.unlink(orig_path)
        os.unlink(plag_path)
        os.unlink(result_path)


if __name__ == '__main__':
    unittest.main()
