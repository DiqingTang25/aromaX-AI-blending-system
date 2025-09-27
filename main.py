print("=== 中药香薰分析系统 ===")
print("Python环境测试成功")
test_text = "沉香有安神助眠功效"
print(f"测试文本：{test_text}")
import jieba
words = jieba.lcut(test_text)
print(f"分词结果：{words}")
print("所有基础功能都正常！")
