# Taixuan (太玄)

[中文](README.md) | English

[Taixuan Sequence] Taixuan - The Grand Mystery ternary math core (81 shou / 729 zan)

Naming semantics: Taixuan — the mystery that quietly projects all things without showing its form. Yang Xiong's Taixuan ternary method establishes the Xuan with four positions (fang, zhou, bu, jia) across 81 shou (3⁴), each shou with nine zan (3²), 729 zan in total.

## Naming semantics and engineering mapping

| Dao-tradition semantics | Engineering semantics |
| --- | --- |
| The mystery quietly projects all things without showing its form | Balanced ternary (-1/0/+1) deterministic arithmetic base; negative numbers native, integer-only throughout, no floats |
| Four positions (fang, zhou, bu, jia), 81 shou (3⁴) | `shou_code`/`shou_codes`: plain ternary four-digit codes (0/1/2) locating the 81 shou |
| Nine zan per shou, 729 zan in total | `zan_code`/`zan_sequence`: four-digit shou code + two-digit zan code; all 729 six-digit codes are pairwise distinct |
| Mystery upon mystery, the gate of all wonders (seal verifiable) | sha256 fingerprint `seal`/`verify`/`verify_sequence`; any tampering surfaces as TamperError |

## Quick start

```bash
python -m unittest discover        # 19 unit tests
python taixuan_cli.py self         # six-assertion self-check
python taixuan_cli.py demo         # demo
python examples/demo.py            # path-bootstrap demo
```

```python
from taixuan import BalancedTernary, zan_sequence, seal, verify_sequence

print((BalancedTernary(7) * BalancedTernary(13)).value)  # 91, exact, no floats
seq = zan_sequence()                                     # canonical 729-zan sequence
fp = seal([[s, z, list(c)] for s, z, c in seq])
verify_sequence(seq, fp)                                 # True; tampering raises TamperError
```

## The six-piece set

- `taixuan.py`: core (balanced ternary arithmetic + 81-shou/729-zan encoding + fingerprint sealing)
- `test_taixuan.py`: 19 unit tests
- `taixuan_cli.py`: CLI (self six-assertion check + demo)
- `examples/demo.py`: path-bootstrap demo
- `tests/regression.md`: three regressions (R1 encoding/arithmetic layering, R2 perturbation must change, R3 assertions actually run)
- `README.md` + `.gitignore`

## Preservation value and utilization plan

Preservation value: within the Taixuan Sequence, Taixuan is the deterministic base of "ternary mathematics" — balanced ternary provides an exact arithmetic layer free of float error, the 81 shou / 729 zan provide a canonical encoding layer strictly matching the structure of the classic Taixuan, and the fingerprint seal makes any sequence tampering visible. It belongs to the same canon-family as taichu (oscillation spectrum), taishi (exact form-quantity) and taisu (exact composition table), completing the "number, form, quality, order" set at the order position.

Utilization plan: ① prototype validation for three-valued logic / ternary computing (negative numbers native, no two's complement needed); ② a deterministic enumeration and sealing component within the Yuanshu system, a reusable piece for scenarios needing "structurally unique encoding + tamper visibility" (canon numbering, version fingerprints); ③ teaching the difference between the ternary method and balanced ternary (the R1 regression doubles as a living textbook).

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Website</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal navigation</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
