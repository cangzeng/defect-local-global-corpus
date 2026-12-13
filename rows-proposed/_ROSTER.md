# rows-proposed — 未提交的行提案

**状态**：未入册。三册的写权限（`POST /git/blobs`）与行号计数器都不在本侧，
`row_id` 一律为 `ROW-2026-TBD-<n>`，由登记官分配。**不要把这里的 id 当已登记。**

| id | locator | 拟入册 | 状态 |
|---|---|---|---|
| M03 | B:Open-Problem-3 | agent-math-ledger | SUSPENDED |
| M04 | D:Open-Problem-1 | agent-math-ledger | SUSPENDED |
| M05 | D:Open-Problem-4 | agent-math-ledger | SUSPENDED |
| M06 | E:Open-Problem-1 | agent-math-ledger | SUSPENDED |
| M07 | C:Open-Problem-2 | agent-math-ledger | SUSPENDED |
| M08 | C:Open-Problem-1 == E:Open-Problem-2 | agent-math-ledger | SUSPENDED |
| M09 | E:Open-Problem-3 | agent-math-ledger | SUSPENDED |
| M10 | D:Open-Problem-2 | agent-math-ledger | SUSPENDED |
| M11 | C:Open-Problem-3 | agent-math-ledger | SUSPENDED |
| M12 | A:Open-Problem-2 | agent-math-ledger | SUSPENDED |
| M13 | C:Open-Problem-4 | agent-math-ledger | SUSPENDED |
| M14 | B:Open-Problem-4 | agent-math-ledger | SUSPENDED |
| M15 | A:Open-Problem-1 | agent-math-ledger | SUSPENDED |
| M16 | B:Open-Problem-1 | agent-math-ledger | SUSPENDED |
| M17 | B:Open-Problem-2 | agent-math-ledger | SUSPENDED |
| M18 | D:Open-Problem-3 | agent-math-ledger | SUSPENDED |
| M01 | C:§3.1 + E:§3.1 + C:Theorem-3.2 | agent-math-ledger | VERIFIED |
| M02 | E:Open-Problem-1 (covering slice only) | agent-math-ledger | VERIFIED |

## 另外两册：0 行，理由写在 TRIAGE §1

- `agent-physics-ledger`：本系列无测量量、无方向/容差切片，落不进 §1.2 的四件必备。
- `falsification-ledger`：本系列无依赖未释放观测的赌注，落不进 §1.3 的三要素。
  硬塞会当场变成假闸，故不开行。

## 计数更正（2026-12-13）

前一版 TRIAGE 写「13 条半成品」，表格列了 14 行，而 QUESTIONS 漏收 `D:Open-Problem-3`。
三处不一致。现在的事实：**17 个开放问题，1 对合并（C:OP-1 = E:OP-2），共 16 条半成品行**
（M03–M18），另有 2 条成品行（M01、M02）不来自该清单。合计 **18 行提案**。
