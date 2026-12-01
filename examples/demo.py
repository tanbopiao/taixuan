# -*- coding: utf-8 -*-
"""太玄核心演示：平衡三进制运算 + 八十一首七百二十九赞 + 指纹封印。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taixuan import (
    BalancedTernary,
    SHOU_COUNT,
    ZAN_TOTAL,
    seal,
    shou_code,
    verify_sequence,
    zan_code,
    zan_sequence,
)


def main() -> None:
    seq = zan_sequence()
    fp = seal([[s, z, list(c)] for s, z, c in seq])
    print(f"[太玄] 平衡三进制：7 × 13 = {(BalancedTernary(7) * BalancedTernary(13)).value}")
    print(f"[太玄] 八十一首：{SHOU_COUNT} 首，第 40 首码 {shou_code(40)}")
    print(f"[太玄] 七百二十九赞：{ZAN_TOTAL} 赞，末赞码 {zan_code(80, 8)}")
    print(f"[太玄] 序列指纹：{fp[:16]}…，封印校验 {verify_sequence(seq, fp)}")


if __name__ == "__main__":
    main()
