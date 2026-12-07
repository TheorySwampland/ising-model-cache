# 子列唯一性的研究单元

日期：2026-12-07。三个单元从已经存在的非零归一化切线出发，研究固定光滑窗方差归一化的全场律唯一性。任务以各自 `ENTRY.md` 为准；本页是非权威导航。

| 路线 | 需要建立的选择机制 | 入口 |
| --- | --- | --- |
| source-flow | 完整源响应的尺度流 | [critical-3d-ising-uniqueness-source-flow](../research/critical-3d-ising-uniqueness-source-flow/ENTRY.md) |
| scale-path | 比较不同起始尺度的受控近似重整化 | [critical-3d-ising-uniqueness-scale-path](../research/critical-3d-ising-uniqueness-scale-path/ENTRY.md) |
| fk-geometry | FK 宏观簇记录的尺度选择 | [critical-3d-ising-uniqueness-fk-geometry](../research/critical-3d-ising-uniqueness-fk-geometry/ENTRY.md) |

## 已有出发点

各单元的 `input/foundation.md` 均直接链接本机原稿及 GitHub 固定版本：非零强分布子列、同一子列上全部 Schwartz 矩、矩确定性、全部切线的 Euclidean 对称和聚类、精确归一化尺度流，以及两条不公度几何网格的全实格距升级。另行列明至少一条无接触切线的选择、任意切线的独立白噪声分裂及各自范围。

旧 session 6、8 的状态稿已经使用存在性和矩界；三个 stress 单元也已实际使用相关切线结果。这次把引用集中到入口，补入后续对称性和接触分裂结果。同步更新的既有单元为三个 stress 单元及旧 session 6、8、9；各自原目标与研究推导保持原样。

完整场律唯一性会给出正则变化；固定纯幂振幅、非高斯性、局部应力和特殊共形仍按各自命题推进。三条路线分别在源响应、跨模型比较和 FK 质量演化上寻找实际选择机制，均须返回同一个原临界模型。

## 启动提示词

```text
/goal 在 https://github.com/ACACIA0047/ising-model-cache 的 main 分支推进 research/critical-3d-ising-uniqueness-source-flow/。完整读取该单元的 ENTRY.md。
```

```text
/goal 在 https://github.com/ACACIA0047/ising-model-cache 的 main 分支推进 research/critical-3d-ising-uniqueness-scale-path/。完整读取该单元的 ENTRY.md。
```

```text
/goal 在 https://github.com/ACACIA0047/ising-model-cache 的 main 分支推进 research/critical-3d-ising-uniqueness-fk-geometry/。完整读取该单元的 ENTRY.md。
```

## 已有会话的通知提示词

以下提示词分别发给 stress-renormalization、stress-scale-path、stress-reconstruction，以及旧 phase-2-session-6、8、9 的会话即可：

```text
本单元入口已更新到 main。读取最新 ENTRY.md、input/foundation.md 和 input/README.md，将所链接的既有结论按原稿条件接入当前证明路线，继续原目标。
```
