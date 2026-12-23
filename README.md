# taixuan

[中文](README.md) | English
> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Taixuan - The Grand Mystery ternary math core (81首/729赞)

定名语义：太玄——玄者，幽推万类而不见其形；扬雄《太玄》三分法立玄，方、州、部、家四位八十一首（3⁴），每首九赞（3²），共七百二十九赞。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 玄，幽推万类而不见其形 | 平衡三进制（-1/0/+1）确定性运算基座，负数天然可表、全程整数无浮点 |
| 方、州、部、家四位八十一首（3⁴） | `shou_code`/`shou_codes`：普通三进制四位码（0/1/2）定位 81 首 |
| 每首九赞，共七百二十九赞 | `zan_code`/`zan_sequence`：四位首码＋两位赞码，729 个六位码两两不同 |
| 玄之又玄，众妙之门（封印可验） | sha256 指纹 `seal`/`verify`/`verify_sequence`，篡改现形抛 TamperError |

## 快速开始

```bash
python -m unittest discover        # 19 项单元测试
python taixuan_cli.py self         # 六断言自检
python taixuan_cli.py demo         # 演示
python examples/demo.py            # 路径自举演示
```

```python
from taixuan import BalancedTernary, zan_sequence, seal, verify_sequence

print((BalancedTernary(7) * BalancedTernary(13)).value)  # 91，精确无浮点
seq = zan_sequence()                                     # 729 赞规范序列
fp = seal([[s, z, list(c)] for s, z, c in seq])
verify_sequence(seq, fp)                                 # True；篡改抛 TamperError
```

## 六件套清单

- `taixuan.py`：核心（平衡三进制运算＋八十一首/七百二十九赞编码＋指纹封印）
- `test_taixuan.py`：19 项单元测试
- `taixuan_cli.py`：CLI（self 六断言自检＋demo）
- `examples/demo.py`：路径自举演示
- `tests/regression.md`：R1 编码/运算分层、R2 扰动必变、R3 断言实跑三项回归
- `README.md`＋`.gitignore`

## 保存价值与利用方案

保存价值：太玄是 Taixuan 序列中"三元数学"的确定性基座——平衡三进制给出无浮点误差的精确运算层，八十一首/七百二十九赞给出与《太玄》结构严格对应的规范编码层，指纹封印让任何序列篡改现形。与 taichu（振荡谱）、taishi（精确形量）、taisu（精确成分表）同谱系，补齐"数、形、质、序"中的序位。

利用方案：①三值逻辑/三进制计算原型验证（负数天然可表，无需补码）；②作为火斗云智AIOS内确定性枚举与封印组件，为需要"结构唯一编码＋篡改现形"的场景（谱系编号、版本指纹）提供可复用件；③教学演示三分法与平衡三进制的差异（R1 回归即活教材）。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taixuan?**
taixuan (taixuan) — 定名语义：太玄——玄者，幽推万类而不见其形；扬雄《太玄》三分法立玄，方、州、部、家四位八十一首（3⁴），每首九赞（3²），共七百二十九赞。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -m unittest discover        # 19 项单元测试
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
