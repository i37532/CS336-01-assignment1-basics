import regex as re

# GPT-2使用的预分词规则
PAT = r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""

# 测试一些句子
test_cases = [
    "Hello, world!",
    "I'm learning BPE tokenization.",
    "low low low lower newest",
    "Python代码123",
]

print("=" * 60)
print("预分词测试")
print("=" * 60)

for text in test_cases:
    tokens = re.findall(PAT, text)
    print(f"\n原文: {text}")
    print(f"切分结果: {tokens}")
    print(f"Token数量: {len(tokens)}")


print("\n" + "=" * 60)
print("字节转换测试")
print("=" * 60)

# 拿第一个测试案例
text = "Hello, world!世界"
tokens = re.findall(PAT, text)

for token in tokens:
    # 转成UTF-8字节
    byte_sequence = token.encode('utf-8')
    
    # 看看每个字节的数值
    byte_values = list(byte_sequence)
    
    print(f"\nToken: '{token}'")
    print(f"  字节序列: {byte_values}")
    print(f"  长度: {len(byte_values)} 字节")