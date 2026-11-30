# 非高斯标度子列

固定 \(\mathbb Z^3\) 上单位最近邻铁磁耦合、零外场、精确临界逆温度 \(\beta_c\) 的 Ising 模型。令 \(\mu\) 为先取自由边界热力学极限得到的无限体积态。选定与尺度无关的非负非零探针 \(\varphi\in C_c^\infty(\mathbb R^3)\)。对 \(f\in\mathcal S(\mathbb R^3)\) 定义
\[
M_R(f)=\sum_{x\in\mathbb Z^3} f(x/R)\sigma_x,\qquad
\Psi_R(f)=\frac{M_R(f)}{\sqrt{\mathbb E_\mu M_R(\varphi)^2}},\qquad
Y_R=\Psi_R(\varphi).
\]

证明存在确定的 \(R_j\to\infty\)，使 \(\Psi_{R_j}\) 在 \(\mathcal S'(\mathbb R^3)\) 中依分布收敛到非高斯随机场。对上述固定探针，一个充分判据是 \(\limsup_{R\to\infty}(3-\mathbb E_\mu Y_R^4)>0\)，结合沿同一子列的场紧性和矩收敛即可使用。[原非高斯题面](../../critical-3d-ising-non-gaussian-tangent/input/problem.md) · [紧性与矩传递原稿](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)
