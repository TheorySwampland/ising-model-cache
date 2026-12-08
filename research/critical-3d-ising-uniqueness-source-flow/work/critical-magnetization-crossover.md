# 以真实磁化定出临界均匀场开始改变原场律的宽度

全篇固定 $\beta=\beta_c$。令 $m(H)=\langle\sigma_0\rangle_{H\mathbf1}$，$H\ge0$，$q(r)=G(\lfloor r\rfloor e_1)$。在 $H\downarrow0$ 时 $m(H)\downarrow0$，定义整数半径
$$
 r_H=\min\{n\ge1:q(n)\le m(H)^2\}.
$$
取 $r_0=\infty$。温度不动，外场可以施满全格，各站符号任意。题面所用的 $b_R$ 始终由零场、固定窗 $\psi$ 给出。以下三种范围可在同一实宽度序列上读出。

* 若 $R/r_H\to0$，则对任意逐站满足 $|h_x|\le H$ 的外场，$X^h_R$ 与 $X_R^0$ 的全部固定实压力、混合矩和子列场极限相同。
* 若沿某列 $R/r_H$ 有严格正下界，则均匀 $+H$ 对任何非零非负体窗的平均读数都和零场隔开。若此比也有上界，两族场律都紧；若 $R/r_H\to\infty$，同一均匀场读数依概率趋于正无穷。于是 $R/r_H\to0$ 是所有允许外场一致保留**未中心化**临界场律的充要条件。
* 在齐次 $H$ 的截断二点上，轴向指数关联长度至少为 $c r_H$，磁化率至少为 $c\chi_{r_H}$。作为小距离比较，$1-C_h(x,y)/G(x-y)\le C(1+|x-y|)/r_H$ 于 $1+|x-y|\le c r_H$，对上述任意带号背景都成立。[零场滑动界与格壳二点](separator-scale-rigidity.md) · [齐次场的协方差极值](signed-source-extremum.md)

## 单调耦合及恰好实现的距离

写 $D_R=R^3b_R\asymp q(R)^{-1/2}$，因为 $q(R)\asymp\chi_R/R^3$。原二点的定倍比较与单调性给 $q(r_H)\asymp m(H)^2$。滑动红外界和滑动下指数还给，对 $1\le r\le R$，
$$
       c R/r\le q(r)/q(R)\le C_s(R/r)^{3-s},
                  \qquad 1<s<p_- .                                   \tag{1}
$$
在任何固定正窗 $f$ 上，任给两个实常场 $h_1\le h_2$，两读数的一阶 Wasserstein 距离**精确等于**
$$
 W_1\big(\operatorname{Law}X_R^{h_1}(f),\operatorname{Law}X_R^{h_2}(f)\big)
   =D_R[m(h_2)-m(h_1)]\, R^{-3}\sum_x f(x/R).                        \tag{2}
$$
这里将 $m$ 作奇延拓。两律按自旋序单调耦合，所以均值差既是所有耦合的下界，也由此耦合取到。对遍布全格的任意 $|h_x|\le H$，把零场与该场夹在 $\pm H\mathbf1$ 的两份配置之间；有限盒可用共同均匀随机数的热浴更新，耗尽后由零场临界边界影响趋零得到无限体积耦合。因此每站的绝对差期望至多 $2m(H)$。对任意固定 Schwartz 窗 $f$，
$$
        E|X_R^h(f)-X_R^0(f)|\le C_f D_R m(H).
                                                                        \tag{3}
$$
$D_Rm(H)\asymp\sqrt{q(r_H)/q(R)}$，由 (1) 在小宽区至多 $C\sqrt{R/r_H}$，大宽区至少 $c\sqrt{R/r_H}$。任意实场的中心化磁源由零场协方差作用在绝对值窗上的二次型给出统一次高斯上盖，所以 (3) 趋零可传给全部混合矩、实压力和有限维场分布；共同 Schwartz 半范数给场紧性。反向在 $+H$ 直接用 (2) 给均值分离，若均值发散，方差上盖给依概率发散。$R/r_H$ 有界时均值也一致有界，子列比较不会因均值逃向极端小概率事件而失效。[带源场的中心指数矩](magnetic-tail-equivalence.md)

由零场和齐次场的 GKS 比较及有符号场协方差极值，$G(z)-m(H)^2\le C_h(x,x+z)\le G(z)$。由 MMS 与 (1) 即得开头的相对误差。保留半径 $c r_H$ 的内壳，原格轴二点及定倍比较给磁化率下界。沿轴，在 $b\asymp r_H$、$2b\le c r_H$ 有 $q_H(b)\le q(b)\le C q(2b)\le 2C q_H(2b)$，其中 $q_H$ 为齐次实场的截断二点。轴向正转移矩阵给其对数凸性，向右延长这条割线得到 $q_H(n)\ge c q(2b)e^{-C n/r_H}$ 于 $n\ge2b$。在 $H>0$，非零均匀场的聚类与压力可微性给 $m'(H)=\sum_z C_{H\mathbf1}(0,z)$。设 $A_r=\chi_r/r^{3/2}$，由 $m(H)^2\asymp\chi_{r_H}/r_H^3$ 及本段的磁化率和长度下界，
$$
 m(H)^2m'(H)\ge c A_{r_H}^2,\qquad
 m(H)^{4/3}\xi(\beta_c,H)\ge c A_{r_H}^{2/3}.
$$
特别地，采用边际壳的 $A_r\to\infty$，两项均在每个趋零正场上发散。再用加权电流的振幅增益，分别除以 $(\log\log(1/m(H)))^{2\sigma}$ 与 $(\log\log(1/m(H)))^{2\sigma/3}$ 仍发散。这里 $c m(H)^{-4/3}\le r_H\le C m(H)^{-2}$ 来自 $c r^{-3/2}\le q(r)\le C/r$。[均匀非零场的截断关联](https://arxiv.org/abs/1512.05707) · [带场轴转移证明](near-critical-magnetic-length.md)

## 让真实均匀磁化成为尺度流的参数

逐宽选常场 $h_R(\lambda)$ 使 $D_R m(h_R(\lambda))=\lambda$。每个固定有界参数段在充分晚的宽度可如此选择：$D_R\to\infty$，磁化连续、单调，在正场严格上升（单站条件方差在有界场段有正下界）。在任意给定的零场收敛子列上，可再抽取一列，使所有实 $\lambda$ 的一参数场同时有边际极限。它们可以实现于一个共同的单调耦合中，且对 $\lambda_2\ge\lambda_1$，
$$
 X^{\lambda_2}-X^{\lambda_1}\text{ 是正 Radon 测度},\qquad
 E(X^{\lambda_2}-X^{\lambda_1})(dz)
                   =(\lambda_2-\lambda_1)\,dz .                       \tag{4}
$$
先在所有有理参数上作共同单调耦合。均值及中心化指数矩给逐坐标紧性与矩传递，对角抽取后仍保持分布序，正分布即为正 Radon 测度。由 (2) 任一正窗上的差在 $L^1$ 中由 $|\lambda_2-\lambda_1|\int f$ 精确控制。可从稠密有理参数单调延拓，对每个确定的实参数，两侧极限几乎必然相同；对原格实参数的边际用两侧夹逼。对一般测试使用绝对值包络。同一论证在任意小宏观窗 $f(\cdot/u)$ 上给相对于零场标准差的 $O_f(|\lambda|\sqrt u)$ 误差，$0<u\le1$：在格上比较 $b_{uR}$，用 (1) 的 $q(R)/q(uR)\le C u$ 再取极限。该接回零场的速率允许零场自身仍随宽度变化；(4) 未选择一条与初始子列无关的磁场曲线。

## 临界等温线上的全小场增益

记 $\Pi(H)=p_{\beta_c}(H)-p_{\beta_c}(0)$。将边长可比 $R$ 的不交块平铺，块磁化的正指数函数可用 FKG 从下乘积估计；传到每站压力，得 $|Q_R|\Pi(H)\ge\log E\exp(H\sum_{Q_R}\sigma_x)$。在 $H_R=(R^3\chi_R)^{-1/2}$，对称性及二阶项给右侧固定正下界。因此
$$
        \frac{m(H_R)}{H_R^{1/3}}\ge
        \frac{\Pi(H_R)}{H_R^{4/3}}\ge c(\chi_R/R^{3/2})^{2/3}.
$$
$H_R$ 的相邻二幂值可比，$\log(1/H_R)\asymp\log R$，两个正量对 $H$ 递增（这里指 $m$ 与 $\Pi$ 的分子）。因而[全尺度二点振幅增益](all-scale-marginal-amplitude.md)将这两项平均场振幅在**全部**小场上加强至
$$
 \frac{\Pi(H)}{H^{4/3}(\log\log(1/H))^{2\sigma/3}}\to\infty,\qquad
 \frac{m(H)}{H^{1/3}(\log\log(1/H))^{2\sigma/3}}\to\infty .
$$
这一步继承加权电流与壳清除输入的复核状态。只取[多环峰值的原宽度](marked-current-amplitude-peak.md)，两项振幅的上极限还超过每一个固定的 $\log\log(1/H)$ 幂。[原均匀压力的块下界](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

还可把两个导数和长度的增益放在**同一个**趋零正场。对[晚窗口振幅定理 (1)](magnetic-amplitude-window.md)所给的格壳半径 $r$，选取满足 $m(H)=\sqrt{q(r)}$ 的正场。由 (1) 得 $r_H\asymp r$，故
$$
 \min\{[m(H)^2m'(H)]^{1/2},\ [m(H)^{4/3}\xi(\beta_c,H)]^{3/2}\}
                          \ge c A_r .
$$
在每个足够晚的窗口 $(\log X)^b\le r\le X$（固定 $0<b<1$），同一真实场的两项因而都达到该定理的峰值预算。只涉及 $m(H)/H^{1/3}$ 本身时，相邻单元已有更强的全小场 $[1+\log B_{\lfloor H^{-1/31}\rfloor}]^{1/3}$ 下界；对该下界直接求导不能推出这里对每个场值的 $m'(H)$ 结论。[相邻单元的场窗及共同 FK 记录](../../critical-3d-ising-two-point-renormalization/work/tree-rate.md)
