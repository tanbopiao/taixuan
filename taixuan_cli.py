# -*- coding: utf-8 -*-
"""taixuan_cli -- 太玄三元数学核心命令行：self 六断言自检 + demo 演示。"""

import argparse
import sys

from taixuan import (
    BalancedTernary,
    SHOU_COUNT,
    ZAN_TOTAL,
    seal,
    shou_code,
    trits_to_int,
    int_to_trits,
    verify_sequence,
    zan_code,
    zan_sequence,
)


def run_self() -> int:
    """六断言自检：全部通过返回 0，任何一条失败抛异常返回 1。"""
    # 断言1：平衡三进制往返与负数天然可表
    assert trits_to_int(int_to_trits(-2)) == -2 and int_to_trits(5) == [1, -1, -1]
    # 断言2：精确乘法无浮点（7 * 13 = 91）
    assert (BalancedTernary(7) * BalancedTernary(13)).value == 91
    # 断言3：八十一首规模与首 40 码（方州部家各 1）
    assert SHOU_COUNT == 81 and shou_code(40) == (1, 1, 1, 1)
    # 断言4：七百二十九赞规模与末赞码全 2
    assert ZAN_TOTAL == 729 and zan_code(80, 8) == (2, 2, 2, 2, 2, 2)
    # 断言5：赞序列指纹稳定（sha256 前 16 位）
    seq = zan_sequence()
    fp = seal([[s, z, list(c)] for s, z, c in seq])
    assert fp.startswith("b9d6ecd58bda625c"), fp
    # 断言6：封印校验通过、篡改必被现形
    assert verify_sequence(seq, fp) is True
    try:
        broken = list(seq)
        s, z, c = broken[0]
        broken[0] = (s, z, tuple((x + 1) % 3 for x in c))
        verify_sequence(broken, fp)
    except Exception:
        pass
    else:
        raise AssertionError("篡改序列未被现形")
    print("self: 6/6 断言通过")
    return 0


def run_demo() -> int:
    seq = zan_sequence()
    fp = seal([[s, z, list(c)] for s, z, c in seq])
    print(f"[太玄] 平衡三进制：7 × 13 = {(BalancedTernary(7) * BalancedTernary(13)).value}")
    print(f"[太玄] 八十一首：{SHOU_COUNT} 首，第 40 首码 {shou_code(40)}")
    print(f"[太玄] 七百二十九赞：{ZAN_TOTAL} 赞，末赞码 {zan_code(80, 8)}")
    print(f"[太玄] 序列指纹：{fp[:16]}…，封印校验 {verify_sequence(seq, fp)}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="太玄·三元数学核心 CLI")
    parser.add_argument("command", choices=["self", "demo"], help="self=六断言自检, demo=演示")
    args = parser.parse_args(argv)
    return run_self() if args.command == "self" else run_demo()


if __name__ == "__main__":
    sys.exit(main())
