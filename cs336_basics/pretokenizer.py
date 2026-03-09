import regex as re
from collections import defaultdict

PAT = r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""

def pretokenize_and_count(text: str) -> dict:
    """
    输入：一段文本
    输出：一个字典，key是Token的字节元组，value是出现次数
    
    例如：
    输入 "low low lower" 
    输出 {(108, 111, 119): 2, (32, 108, 111, 119, 101, 114): 1}
           ↑ 这是 "low"        ↑ 这是 " lower"
    """
    word_counts = defaultdict(int)
    
    # 步骤1：用正则切分文本
    tokens = re.findall(PAT, text)
    
    # 步骤2：遍历每个Token
    for token in tokens:
        # TODO: 你来填空！
        # 1. 把token转成UTF-8字节 (提示: .encode('utf-8'))
        # 2. 转成元组 (提示: tuple(...))
        # 3. 在字典里计数加1
        token_bytes = token.encode("utf-8")
        # 关键：每个字节变成一个chunk，word表示为 chunk序列
        token_chunks = tuple((b,) for b in token_bytes)   # 例如 "low" -> ((108,),(111,),(119,))
        word_counts[token_chunks] += 1


    
    return word_counts


from collections import defaultdict

def get_pair_counts(word_counts: dict) -> dict:
    pair_counts = defaultdict(int)
    for word_chunks, freq in word_counts.items():
        for i in range(len(word_chunks) - 1):
            pair = (word_chunks[i], word_chunks[i + 1])  # 相邻两个chunk
            pair_counts[pair] += freq
    return pair_counts


def merge_pair_in_word(word_chunks: tuple, pair: tuple) -> tuple:
    new_word = []
    i = 0
    while i < len(word_chunks):
        if i < len(word_chunks) - 1 and (word_chunks[i], word_chunks[i + 1]) == pair:
            # 合并：两个chunk拼接成一个更长的chunk
            merged_chunk = word_chunks[i] + word_chunks[i + 1]
            new_word.append(merged_chunk)
            i += 2
        else:
            new_word.append(word_chunks[i])
            i += 1
    return tuple(new_word)


def merge_pair_in_all_words(word_counts: dict, best_pair: tuple) -> dict:
    """
    对所有词执行一次“最佳pair合并”，返回更新后的 word_counts。
    """
    new_word_counts = {}

    for word_bytes, freq in word_counts.items():
        # 对这个词做一次合并
        merged_word = merge_pair_in_word(word_bytes, best_pair)

        # 注意：合并后可能不同原始词变成同一个表示，所以要把频率累加
        if merged_word in new_word_counts:
            new_word_counts[merged_word] += freq
        else:
            new_word_counts[merged_word] = freq

    return new_word_counts

def flatten_chunk_to_bytes(chunk) -> bytes:
    """
    chunk 可能是：
    - (108, 111)
    - ((108, 111),)
    - ((108,), (111,))
    - 更复杂的嵌套
    
    我们要把其中所有 int 抽出来，组成一个连续的 bytes 对象。
    """
    ints = []

    def _collect(x):
        if isinstance(x, int):
            ints.append(x)
        elif isinstance(x, tuple):
            for y in x:
                _collect(y)
        else:
            # 理论上不该出现其它类型
            raise TypeError(f"unexpected type in chunk: {type(x)}")

    _collect(chunk)
    return bytes(ints)


def train_bpe_simple(text: str, num_merges: int):
    """
    只在一小段文本上跑 BPE 若干轮，返回 merges 列表。
    不考虑 special tokens，也不做复杂优化。
    """
    # 1. 预分词 + 统计每个词（字节元组）的频率
    word_counts = pretokenize_and_count(text)

    merges = []

    for step in range(num_merges):
        print(f"\n=== 第 {step + 1} 轮合并 ===")

        # 2. 统计所有 pair 的频率
        pair_counts = get_pair_counts(word_counts)
        if not pair_counts:
            print("没有可合并的 pair 了，提前结束。")
            break

        # 3. 找出最高频 pair
        best_pair, best_count = max(pair_counts.items(), key=lambda x: x[1])

        # best_pair 的结构是：((b1, ...), (b2, ...))
        left_bytes = bytes(best_pair[0])   # 先取 [0] 再 bytes(...)
        right_bytes = bytes(best_pair[1])

        left_str = left_bytes.decode('utf-8')
        right_str = right_bytes.decode('utf-8')

        print(f"最高频 pair: ('{left_str}', '{right_str}')  次数: {best_count}")

        # 4. 记录这次合并
        merges.append(best_pair)

        # 5. 在所有词上执行合并
        word_counts = merge_pair_in_all_words(word_counts, best_pair)

        # 6. 打印当前词的表示，帮助理解
        print("当前词表示：")
        for w, c in word_counts.items():
            chunks_str = [flatten_chunk_to_bytes(chunk).decode('utf-8') for chunk in w]
            print("  ", chunks_str, "freq:", c)


    return merges

if __name__ == "__main__":
    sample = "low low low low low\nlower lower widest widest widest\nnewest newest newest newest newest newest"
    merges = train_bpe_simple(sample, num_merges=6)

    print("\n最终 merges 列表：")
    for i, pair in enumerate(merges):
        left_bytes = flatten_chunk_to_bytes(pair[0])
        right_bytes = flatten_chunk_to_bytes(pair[1])
        left = left_bytes.decode('utf-8')
        right = right_bytes.decode('utf-8')
        print(f"{i+1}. '{left}' + '{right}'")
