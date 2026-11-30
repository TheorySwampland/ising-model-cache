# 最近邻自旋的局域 Langevin 表示

2026-11-30，作者推导。用每个格点和每条最近邻边上的独立布朗运动，构造一个局域梯度扩散。其平衡态能精确读出[题面](../input/problem.md)的有外场及零场自旋关联。两套动力学的 Dirichlet 型可以通过条件期望比较。下一稿用这一表示追踪磁场造成的[空间分离的响应损失](langevin-response.md)。

## 站点与键上的独立噪声

取有限自由子图 \(\Lambda\subset\mathbb Z^3\)，\(\beta=\beta_c\)。固定辅助参数 \(s>1\)。用 \(Q\) 表示行标集为格点与边的不交并、列标集为格点的矩阵。其格点行是 \(Q_{v,x}=s\mathbf1_{v=x}\)，边行是 \(Q_{e,x}=\sqrt\beta\,\mathbf1_{x\in e}\)。记 \(\ell_x=Q_{\cdot,x}\)，\(B=Q^\mathsf T Q\)。有
\[
 B_{xy}=\beta\mathbf1_{x\sim y}\quad(x\ne y),\qquad
 B_{xx}=s^2+\beta\deg_\Lambda(x),\qquad
 \|B\|\le b=s^2+12\beta .
\]
对格点系数 \(w\) 令 \(c_w\) 在格点行取 \(w/s\)，在边行取零。于是 \(Q^\mathsf T c_w=w\)，\(\tau_w=|c_w|^2=\sum w_x^2/s^2\)。令 \(C_w(z)=c_w\cdot z\)。以下用 \(w\) 施加外场，用可另选的 \(a\) 观测磁化。

对 \(\sigma,z\) 取关于计数测度及 Lebesgue 测度的联合密度
\[
  {\rm const.}\exp\{-|z|^2/2+z\cdot Q\sigma+h\,C_w(z)\}.
  \tag{1}
\]
先积掉 \(z\)，平方完成给 \(\tfrac12\sigma^\mathsf T B\sigma+h w\cdot\sigma+\tfrac12h^2\tau_w\)，对角项为常数。因此自旋边际 \(\mu_h\) 是通常的自由边界最近邻 Ising 律，物理外场为 \(h w\)。给定自旋，\(z=Q\sigma+h c_w+\xi\)，其中 \(\xi\) 是与自旋独立的单位协方差高斯。给定 \(z\)，各自旋独立，均值 \(m_x(z)=\tanh(\ell_x\cdot z)\)。记连续边际为 \(\rho_h\)，有
\[
 \rho_h(dz)={\rm const.}\,e^{-|z|^2/2+h C_w(z)}
       \prod_x2\cosh(\ell_x\cdot z)\,dz,\qquad
 C_a(z)=a\cdot\sigma+h\,c_a\cdot c_w+c_a\cdot\xi .
 \tag{2}
\]
因而 \(C_a\) 的方差比物理磁化方差多 \(\tau_a\)，所有三阶及以上的联合累积量与对应自旋读数完全相等。这用到了整个探针的条件高斯噪声独立性，包括根点重合的情形。静态平方完成沿用已有固定 Ising 辅助场；此处选择局域的矩阵因子以及只占格点行的外场方向。[原固定模型的 Hubbard–Stratonovich 表示](https://github.com/ACACIA0047/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-field.md)

连续边际在下式中平稳可逆，其中 \(W\) 为各行独立的标准布朗运动，
\[
 dz_t=\big[-z_t+Qm(z_t)+h c_w\big]dt+\sqrt2\,dW_t .
 \tag{3}
\]
漂移为 \(\nabla\log\rho_h\)，导数有界，且高斯尾足以对线性读数分部积分。每个漂移坐标只读取与该格点或该边端点相邻的行。取零外场、临界温度和一组固定格距就可写出 (3)。这是原自旋平衡态的一种格点随机量子化。其连续时间是所选扩散的时钟。下文所有动力等式先在有限自由盒中使用，原场极限始终先对每个固定 \(R\) 穷竭自由盒。

## 与逐点自旋热浴的能量比较

以下估计统一于外场及盒大小。记 \(Tf=\mathbb E[f(\sigma)\mid z]\)、\(T^*g=\mathbb E[g(z)\mid\sigma]\)，它们在相应边际 \(L^2\) 中互为伴随。速率一自旋热浴与 (3) 的型分别为
\[
 E_\sigma(f)=\sum_i\mathbb E_{\mu_h}{\rm Var}(f\mid\sigma_{\ne i}),
 \qquad E_z(g)=\mathbb E_{\rho_h}|\nabla g|^2 .
\]
有
\[
 \begin{aligned}
 \|f\|^2-\|Tf\|^2&\le E_\sigma(f),&
 E_z(Tf)&\le b E_\sigma(f),\\
 \|g\|^2-\|T^*g\|^2&\le E_z(g),&
 E_\sigma(T^*g)&\le 2b\,e^{(s^2+6\beta)/2} E_z(g).
 \end{aligned}                                                     \tag{4}
\]
证明第一行。给定 \(z\) 用独立自旋的方差张量化，再对 \(z\) 积分。记 \(v_i=1-m_i^2,\ \delta_i f=(f(\sigma^{i,+})-f(\sigma^{i,-}))/2\)。结果是 \(\sum_i\mathbb E[v_i(\delta_i f)^2]\le E_\sigma(f)\)，因为进一步给定 \(z\) 会降低条件于 \(\sigma_{\ne i}\) 的平均条件方差。另有 \(\nabla Tf=Q(\operatorname{Cov}(f,\sigma_i\mid z))_i\)，该列中的每个元素为 \(v_i\mathbb E[\delta_i f\mid z]\)。Jensen 和 \(v_i^2\le v_i\) 给所需能量界。

给定自旋，单位协方差高斯 Poincaré 不等式给第二行的方差界。再固定 \(\sigma_{\ne i}\)，令 \(p=\mu_h(\sigma_i=+\mid\sigma_{\ne i})\)，两个条件高斯的中心为 \(u\pm\ell_i\)。沿其连线对 \(g\) 的高斯均值积分，\(\delta_i T^*g=\int_{-1}^1\mathbb E_{N_t}[\ell_i\cdot\nabla g]\,dt/2\)，其中 \(N_t=N(u+t\ell_i,I)\)。固定 \(t\) 的中间高斯密度由两端密度的加权几何平均乘 \(e^{(1-t^2)|\ell_i|^2/2}\) 给出，进而被此因子乘 \([(1+t)N_++(1-t)N_-]/2\) 控制。在积分上用 Jensen，乘自旋条件方差 \(4p(1-p)\)，得到至多 \(2e^{|\ell_i|^2/2}\) 乘在 \(pN_++(1-p)N_-\) 下的 \((\ell_i\cdot\nabla g)^2\) 均值。对 \(i\) 求和用 \(\|Q\|^2\le b\)，先对光滑函数推导，再按型范数闭合，得 (4)。

若 \(\gamma_\sigma,\gamma_z\) 表示各自谱隙，全方差公式给
\[
 \gamma_\sigma^{-1}\le 1+b\,\gamma_z^{-1},\qquad
 \gamma_z^{-1}\le 1+2b e^{(s^2+6\beta)/2}\gamma_\sigma^{-1}.          \tag{5}
\]
特别地每个有限盒的扩散都遍历，且发散的最长弛豫时间在这两个时钟中具有相同数量级。此比较通过条件期望作用在观测量上。要识别单个时滞四点函数，仍需直接分析相应半群。
