# 原格短区间接触的复算

八站立方完全枚举按既有平磁源、首站零和字典序报告树，逐叶保留原固定源奇图、真实端点热距与原站区间，再在同一奇图上积分本层偶计数和独立真空。十二站自由条盒的源仍为全盒平磁源，正式报告规则另在每份样本开始时独立均匀选取横截面八个对称之一及长轴反射。实际端点一直固定在原坐标。站号为 \(x+2y+4z\)。[八站逐叶复算](chain-contact-probe-cube-section.md) · [十二站无报告边际](chain-contact-probe-base.md) · [主结果](../output/chain-contact-probe.md)

十二站每侧从其边界允许的 512 个原奇图按 \(\tanh(\beta_*)^{|\eta|}\) 精确归一抽样。重用原程序的活动图磁响应、保方差报告系数及正耦合更新。给定原奇图，逐步按正向有源核推送当前奇位，从完整记录取得实际端点区间，再从该区间以新路由币和环位逆抽原奇图。每次并联反抽用同一枚 \(H\) 同时得到所有环位置零的路线和真有源奇图，这两个分量分别存档。原自旋、原奇图和有效键按不同的给定资料取样，正向固定源核已包含末叶应有的端点偏置。采样器检查每一步的四种旧奇位归一、正向终端区间、原图逆路由及给无色支撑的必达和可达集合。6291456 份正式报告中，最大对数核归一残差为 \(3.36\times10^{-14}\)，保方差残差为 \(9.11\times10^{-15}\)。原均衡采样及逆路由耗费约 101 单核 CPU 秒。[保方差活动图程序](forest-chain-probe.cpp) · [固定源报告及逆抽](chain-contact-probe.cpp)

给定各自的原奇位，偶边以 \(1-\operatorname{sech}\beta_*\) 独立添入支撑。每一侧的真空奇图另在原图按真空边界抽取，再独立补偶边。输出保留源奇根、自身整数根、加真空奇边及加真空整数后的有标根。给源加真空支撑 \(U\)，删一条边后若两端点仍在同一分量、而被考察的站从这个分量脱离，就为该站记一枚必经旁桥。正真源可达的站构成其余原根块路径及相应去桥块。对给两份增真空根的共同候选按站计数，桥表的分母是这些点的总期望数。[有源核、并联币及原整数补全](rotor-forest-current.md) · [可达、割点与旁桥](rotor-chain-contact-lift.md)

每个端对、每侧使用 \(2^{20}\) 个独立样本，均分 64 组。随机流区间按端对设计、侧、样本和币种编码，互不重叠，每个子流最多可用 \(2^{14}\) 个字，程序逐样本检查用量。分组档保存各热阈、每侧物理窗中逐层掩码的整组频数，中央窗另保存区间掩码和未裁剪原根掩码的联合频数，还保留每侧两组各 64 个原输出。用两独立侧的所有掩码对求同点概率。出现在分子和分母的区间及实际根均取自本侧同一份记录。整组删一误差同时移除两侧各自的一个组，覆盖共享组所产生的相关性。对子集的二项计数另用 Clopper–Pearson 区间，对三个严格中央窗、阈 \(1,1.5\)、两侧和各层所用的 648 个计数分配 \(0.05\) 的总误差。两侧独立给各子集概率的乘积，容斥得同点率的上下界，候选失败数另可由逐站未到达的期望数上盖。表中覆盖率针对统计抽样，八站的确定性区间另列。[轴向两步分组](../output/chain-contact-probe.axial.npz) · [错开边分组](../output/chain-contact-probe.staggered.npz) · [端面对角分组](../output/chain-contact-probe.face.npz) · [同候选卷积](chain-contact-probe.py) · [频数与覆盖核验](chain-contact-probe-check.py)

以下命令从单元根目录执行。

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
uv run --script work/chain-contact-probe-cube.py
uv run --script work/chain-contact-probe-cube-interval.py
uv run --script work/chain-contact-probe-cube-enhancement.py
uv run --script work/chain-contact-probe-base.py
uv run --script work/chain-contact-probe-base-support.py
c++ -O3 -ffp-contract=off -std=c++20 work/chain-contact-probe.cpp -o /tmp/chain-contact-probe
uv run --script work/chain-contact-probe.py sample
uv run --script work/chain-contact-probe-check.py
~~~

已有分组档时，执行采样驱动的 \(\texttt{summarize}\) 子命令和末条核验即可再生十二站的所有接触统计。
