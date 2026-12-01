# -*- coding: utf-8 -*-
"""taixuan -- 太玄·三元数学核心（The Grand Mystery ternary math core）。

道统语义：扬雄《太玄》以三分法立玄，方、州、部、家四位八十一首，
每首九赞，共七百二十九赞；玄者，幽推万类而不见其形。

工程语义：
- 平衡三进制（balanced ternary）：基 3，数位取 -1/0/+1，
  负数天然可表、加减无需借位特判，是确定性的三元数学基座；
- 八十一首序列：3^4 = 81 个四位三进制码，按规范次序生成；
- 七百二十九赞：每首九赞（9 = 3^2），共 81 * 9 = 729 个六位码；
- 指纹封印：sha256 对规范序列取指纹，seal/verify 篡改现形。

仅依赖标准库。
"""

from __future__ import annotations

import hashlib
import json
from typing import Iterable, List, Sequence, Tuple

__all__ = [
    "TritError",
    "TamperError",
    "trits_to_int",
    "int_to_trits",
    "BalancedTernary",
    "SHOU_COUNT",
    "ZAN_PER_SHOU",
    "ternary_digits",
    "shou_code",
    "shou_codes",
    "zan_code",
    "zan_sequence",
    "canonical_bytes",
    "seal",
    "verify",
    "verify_sequence",
]

# 《太玄》结构常数
SHOU_COUNT = 81          # 3 ** 4，八十一首
ZAN_PER_SHOU = 9         # 3 ** 2，每首九赞
ZAN_TOTAL = SHOU_COUNT * ZAN_PER_SHOU  # 729，七百二十九赞


class TritError(ValueError):
    """数位不是 -1/0/+1 时抛出。"""


class TamperError(RuntimeError):
    """指纹校验不符、序列遭篡改时抛出。"""


def _check_trit(t: int) -> int:
    if t not in (-1, 0, 1):
        raise TritError(f"数位必须为 -1/0/+1，得到 {t!r}")
    return t


def trits_to_int(trits: Iterable[int]) -> int:
    """平衡三进制数位序列（高位在前）转整数。

    例：[-1, 1] = -1*3 + 1*1 = -2。
    """
    value = 0
    for t in trits:
        value = value * 3 + _check_trit(int(t))
    return value


def int_to_trits(value: int) -> List[int]:
    """整数转平衡三进制数位序列（高位在前，规范形：无冗余前导零，0 记作 [0]）。

    例：-2 -> [-1, 1]；5 -> [1, -1, -1]（9 - 3 - 1 = 5）。
    """
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError("value 必须是整数")
    if value == 0:
        return [0]
    digits: List[int] = []
    n = value
    while n != 0:
        r = n % 3
        if r == 0:
            digits.append(0)
        elif r == 1:
            digits.append(1)
            n -= 1
        else:  # r == 2，借位为 -1
            digits.append(-1)
            n += 1
        n //= 3
    digits.reverse()
    return digits


class BalancedTernary:
    """平衡三进制数：确定性三元运算基座。"""

    __slots__ = ("trits",)

    def __init__(self, value=0, trits: Sequence[int] | None = None):
        if trits is not None:
            checked = [_check_trit(int(t)) for t in trits]
            # 去掉冗余前导零，保持规范形
            first = next((i for i, t in enumerate(checked) if t != 0), len(checked) - 1)
            self.trits = checked[first:] if checked else [0]
        else:
            if isinstance(value, BalancedTernary):
                self.trits = list(value.trits)
            else:
                self.trits = int_to_trits(int(value))

    # ---- 基本性质 ----
    @property
    def value(self) -> int:
        return trits_to_int(self.trits)

    def __int__(self) -> int:
        return self.value

    def __neg__(self) -> "BalancedTernary":
        return BalancedTernary(trits=[-t for t in self.trits])

    def __abs__(self) -> "BalancedTernary":
        return self if self.value >= 0 else -self

    # ---- 运算（全程整数精确，无浮点） ----
    def __add__(self, other) -> "BalancedTernary":
        return BalancedTernary(self.value + BalancedTernary(other).value)

    __radd__ = __add__

    def __sub__(self, other) -> "BalancedTernary":
        return BalancedTernary(self.value - BalancedTernary(other).value)

    def __rsub__(self, other) -> "BalancedTernary":
        return BalancedTernary(BalancedTernary(other).value - self.value)

    def __mul__(self, other) -> "BalancedTernary":
        return BalancedTernary(self.value * BalancedTernary(other).value)

    __rmul__ = __mul__

    def __eq__(self, other) -> bool:
        try:
            return self.value == BalancedTernary(other).value
        except (TypeError, ValueError, TritError):
            return NotImplemented

    def __lt__(self, other) -> bool:
        return self.value < BalancedTernary(other).value

    def __le__(self, other) -> bool:
        return self.value <= BalancedTernary(other).value

    def __hash__(self):
        return hash(self.value)

    def __repr__(self):
        sign = {1: "+", 0: "0", -1: "-"}
        return f"BalancedTernary({''.join(sign[t] for t in self.trits)}={self.value})"


# ---- 八十一首 / 七百二十九赞 ----
#
# 编码口径：方、州、部、家各取三态（0/1/2），用普通三进制（数位 0..2）
# 定位八十一首；每首九赞（9 = 3^2）用两位普通三进制。平衡三进制
# （-1/0/+1）只用于运算层，与编码层分离，互不混用。

def ternary_digits(value: int, width: int) -> List[int]:
    """整数转 width 位普通三进制数位（0/1/2，高位在前），超宽抛 ValueError。"""
    if value < 0:
        raise ValueError(f"编码序号须非负，得到 {value}")
    digits: List[int] = []
    n = value
    for _ in range(width):
        digits.append(n % 3)
        n //= 3
    if n != 0:
        raise ValueError(f"{value} 超出 {width} 位三进制可表范围")
    digits.reverse()
    return digits


def shou_code(index: int) -> Tuple[int, int, int, int]:
    """第 index 首（0..80）的四位三进制码（方、州、部、家，高位在前）。"""
    if not 0 <= index < SHOU_COUNT:
        raise ValueError(f"首序号须在 0..{SHOU_COUNT - 1}，得到 {index}")
    t = ternary_digits(index, 4)
    return (t[0], t[1], t[2], t[3])


def shou_codes() -> List[Tuple[int, int, int, int]]:
    """八十一首规范序列：3^4 个四位码按字典序生成。"""
    return [shou_code(i) for i in range(SHOU_COUNT)]


def zan_code(shou_index: int, zan_index: int) -> Tuple[int, ...]:
    """第 shou_index 首第 zan_index 赞（0..8）的六位码：四位首码 + 两位赞码。"""
    if not 0 <= zan_index < ZAN_PER_SHOU:
        raise ValueError(f"赞序号须在 0..{ZAN_PER_SHOU - 1}，得到 {zan_index}")
    s = shou_code(shou_index)
    z = ternary_digits(zan_index, 2)
    return s + tuple(z)


def zan_sequence() -> List[Tuple[int, int, Tuple[int, ...]]]:
    """七百二十九赞规范序列：(首序号, 赞序号, 六位码)，首序优先、赞序次之。"""
    return [
        (s, z, zan_code(s, z))
        for s in range(SHOU_COUNT)
        for z in range(ZAN_PER_SHOU)
    ]


# ---- 指纹封印：篡改现形 ----

def canonical_bytes(obj) -> bytes:
    """规范序列化：排序键 + 紧凑分隔，保证同一实质内容指纹唯一。"""
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def seal(obj) -> str:
    """对任意可规范序列化对象取 sha256 指纹。"""
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def verify(obj, fingerprint: str) -> bool:
    """校验对象指纹；不符即篡改，抛 TamperError。"""
    actual = seal(obj)
    if actual != fingerprint:
        raise TamperError(
            f"篡改现形：期望指纹 {fingerprint[:16]}…，实际 {actual[:16]}…"
        )
    return True


def verify_sequence(sequence: Sequence[Tuple[int, int, Tuple[int, ...]]],
                    fingerprint: str) -> bool:
    """校验七百二十九赞序列的实质内容（码表）未被篡改。"""
    payload = [[s, z, list(code)] for s, z, code in sequence]
    return verify(payload, fingerprint)
