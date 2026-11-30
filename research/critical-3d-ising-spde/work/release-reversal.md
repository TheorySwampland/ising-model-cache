# 撤场时如何从整条轨迹辨认时间方向

2026-11-30，作者推导。将一层自旋冻结，另一层撤场后运行原零场连续时间热浴。在严格二点记录上，只要 \(T=o(R^2)\)，独立平衡参考中的竖边重叠在 \(T\) 内的均方增量就趋零。由此，在任何固定 \(0<\gamma<1\) 的竖键制备中，即使观察整个区间也渐近无法区分正向和倒放的释放轨迹。在校准的 \(\gamma=1\) 制备中，若原磁化的 Binder 缺口在记录上有统一正下界，同样结论成立。[严格记录和观测的定义](vertical-response.md) · [真实释放的条件熵](block-entropy.md)

## 宏观分块去掉时间窗中的对数

沿用[单层释放时钟](release-clock.md)的原有限自由盒、\(p_*<p<3/2\)、权 \(w_i\)、\(\pi=\mu\otimes\mu\)、\(O=\sum_i w_i\tau_i\sigma_i\)。第二层 \(\tau\) 始终冻结。给定任意 \(0<\kappa<3-2p\)，有
\[
 \mathbb E_\pi |O_T-O_0|^2\le
           C_\kappa\left(\frac{\sqrt{1+T}}R\right)^\kappa ,
                   \qquad 0\le T\le R^2.                              \tag{1}
\]
对边长 \(\ell\) 的格子 \(B\)，置 \(O_B=\sum_{i\in B}w_i\tau_i\sigma_i\)。支撑可由 \(C(R/\ell)^3\) 枚格子覆盖。按两份独立原自旋的二点函数直接求和，有 \(\|O_B\|_2^2\le C(\ell/R)^{6-2p}\)。这一步在自由盒靠近边界处仍由全格二点函数上盖。给定 \(\tau\)，每一对格子都比较 \(\langle O_B,(1-P_T)O_C\rangle\)，其范数界在完整的 \(\pi\) 内取。

每格只有固定数量的相邻格和次近邻格，其总贡献由 \(L^2\) 收缩至多为 \(C(\ell/R)^{3-2p}\)。其余格对的距离至少为 \(\ell\)。在 \(u\le c_A\ell\) 的短时，逐点展开并使用[原热浴的有限传播 (2)](release-clock.md)中的短时部分，差至多 \(C R^q e^{-A\ell}\)，其中固定的 \(q\) 支付全部格点系数。在 \(P_T\) 的 Chebyshev 展开中，低次数项继续受该短时界控制，高次数项则直接在 \(L^2(\pi)\) 中用 \(2\|O_B\|_2\|O_C\|_2\)。对全部格对求和并轻微减小指数，得到
\[
 \mathbb E_\pi |O_T-O_0|^2\le C\left[
       (\ell/R)^{3-2p}
       +R^{q'}e^{-c\ell}
       +(R/\ell)^{2p}e^{-c\ell^2/(1+T)}\right].                      \tag{2}
\]
末项只保留格子的范数，避免了用单自旋范数时带入的格点总数。取 \(v=\sqrt{1+T}/R\le1\)、\(\ell=\lceil R v^{\kappa/(3-2p)}\rceil\)，则首项至多 \(C v^\kappa\)，\(\ell\) 至少是 \(R\) 的一个正幂，且末项也至多 \(C_\kappa v^\kappa\)。\(v\) 在一的固定邻域时直接用统一的静态范数即可。这证明 (1)。

## 路径相对熵的精确读数

在相同的自由盒中制备 \(\nu_\gamma=f_\gamma\pi\)，\(f_\gamma=Z(\gamma)^{-1}e^{\gamma O}\)。令 \(\mathcal P_\gamma\) 为撤场后的整条路径律，\(\mathcal P_\gamma^\leftarrow\) 为其在 \([0,T]\) 上的时间反演。独立平衡参考是可逆的，故两条路径相对该参考的密度分别为 \(f_\gamma(X_0)\) 和 \(f_\gamma(X_T)\)。因此
\[
 {\rm KL}(\mathcal P_\gamma\Vert\mathcal P_\gamma^\leftarrow)
       =\gamma\mathbb E_{\mathcal P_\gamma}(O_0-O_T)
       =(H_0-H_T)+\mathbb E_\nu
           {\rm KL}\!\left(\lambda_T^\tau\Vert\lambda_0^\tau\right).   \tag{3}
\]
这里 \(\lambda_t^\tau\) 是给定被冻结的整层后的第一层律，\(H_t\) 是其相对原零场的平均条件熵。等式表明，辨别时间方向用到的全部似然都可由两个端点的同一个重叠读数算出。用原路径读取更复杂的统计量也受 (3) 控制。

先取固定 \(0<\gamma<1\)。存在 \(q>1\) 使 \(\|f_\gamma\|_{L^q(\pi)}\le C_\gamma\)，由严格记录上 \(Z(q\gamma)\) 的次临界行列式界得到。独立平衡下 \(O_0,O_T\) 有相同的统一双侧指数矩。因此将 (1) 与较高的固定矩插值，再对 \(f_\gamma(X_0)(O_0-O_T)\) 用 Hölder，便得 (3) 至多 \(C_\gamma v^{c_\gamma}\)。在 \(\gamma=1\)、\(d_R\ge d_*>0\) 的记录上，[临界压力估计 (4)–(6)](saturation-pressure.md)对 \(1\) 以上的固定邻域给统一指数矩，前述论证同样适用。这里 \(d_R\) 指制备所用自由态探针的缺口；若直接使用无限态，则先在充分大的自由盒逼近该尺度的平衡量。固定宽高比自由块中需要该块各自的缺口下界。

在 \(\gamma=1\) 且 \(d=d_R\downarrow0\) 的情形也有定量估计。由同一临界压力界，可取固定 \(c>0\) 使 \(\mathbb E_\pi f_1^{1+c\sqrt d}\le C\) 且 \(\mathbb E_{\nu_1}O^2\le C/d\)。设 \(0<v<1/2\)，由 (1) 及 Hölder 得
\[
 \mathcal P_1(|O_T-O_0|>v^{\kappa/4})
                 \le C\exp[-c_\kappa\sqrt d\log(1/v)] .
\]
整条释放路径的末端另有 \(\mathbb E_{\mathcal P_1}|O_T|^2\le2\mathbb E_{\nu_1}|O|^2\)。确实，在平稳参考中先将 \(e^{O_0}\) 上盖为 \(e^{|O_0|}\)。由 \(|O_0|,|O_T|\) 同分布，递增重排使它乘 \(|O_T|^2\) 的期望至多为乘 \(|O_0|^2\) 的期望，再用原零场的层翻转对称性。Cauchy–Schwarz 作用于上式的小概率事件，因而
\[
 0\le{\rm KL}(\mathcal P_1\Vert\mathcal P_1^\leftarrow)
 \le v^{\kappa/4}+\frac C{\sqrt d}
                   \exp[-c_\kappa\sqrt d\log(1/v)].                   \tag{4}
\]
例如若 \(\sqrt d\log(1/v)/(1+|\log d|)\to\infty\)，右侧也趋零。由 Pinsker 不等式，这些结论控制对整段记录作任意时间方向检验时的总变差。

式 (3)–(4) 给出一个指向相反侧的静态诊断：如果在 \(\gamma=1\)、\(T=o(R^2)\) 的一串释放实验中，用整段路径能以固定优势辨认时间方向，则该串制备自由态的 \(d_R\) 必趋零。若给定自由盒只是固定比例的近似盒，要据此判定无限态还须反向比较两种缺口。原单层所需的正缺口仍待证明。
