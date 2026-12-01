# 只用临界点以下的温差与热长度检验 Binder

2026-11-30，作者推导。在一个原自由盒中选择三处磁方差，分别为临界盒值的 \(1,2/3,1/2\)。从前两值到后两值，倒方差的增长相同。若磁化对热能的响应在整个温区能解释固定比例的能量起伏，两个温差的比本身就给原 Binder 下界。该实验无须进入有序侧，也无需估计临界箱整体的冷热相对熵。

## 两个相邻温差

用同一固定非负磁源 \(Y\)，在 \(\beta_c\) 的这个盒内按方差一归一。令 \(v(b)=\mu_bY^2\)、\(d(b)=3v(b)^2-\mu_bY^4\)，\({\cal E}=\sum_e q_iq_j\)。取 \(\beta_c>\beta_m>\beta_h\ge0\)，满足 \(v(\beta_m)=2/3,\ v(\beta_h)=1/2\)。在题面固定倍的充分大自由盒中，高温独立态磁方差趋零，原正源的 GKS 与连续性允许这样选；若在有限试验中达不到该方差范围，可在能达到的范围用下面的三点式。置
\[
  W_1=\beta_c-\beta_m,\quad W_2=\beta_m-\beta_h,\qquad
  r_*=\inf_{[\beta_h,\beta_c]}
              \frac{\partial_b\log v(b)}{\sqrt{\operatorname{Var}_b{\cal E}}}.
\]
在每个这样的有限盒有绝对常数 \(c>0\) 使
\[
       d(\beta_c)\ \ge\
       c\,r_*^4\,\min\{1,\,[\log(W_1/W_2)]_+^2\}.                    \tag{1}
\]
由于 \(\partial_b v=\operatorname{Cov}_b(Y^2,{\cal E})\)，上式的 \(r(b)\) 等于 \(\operatorname{Corr}_b(Y^2,{\cal E})\sqrt{\operatorname{Var}_b(Y^2)}/v(b)\)，且 \(r(b)\le\sqrt2\)。可用实际方差曲线与热容直接测得它。对一串充分大自由盒，若 \(r_*\) 和正的温差对数比都不趋零并沿同一子列有正下界，原无限临界场便有题目所需的非高斯子列。传回原探针时使用[固定倍自由盒与四点核的正源比较](rotor-bridge-pressure.md)。

## 热长度与局部倒方差的曲率

对任一 \(\beta_0<\beta_1\) 定义热长度
\[
       L_{01}=\int_{\beta_0}^{\beta_1}\sqrt{\operatorname{Var}_b{\cal E}}\,db .
\]
两端的平方根 Gibbs 密度在单位球上。该曲线速度为 \(\sqrt{\operatorname{Var}_b{\cal E}}/2\)，故两态亲和度至少为 \(\cos(L_{01}/2)\) 于 \(L_{01}<\pi\)。对任意 \(\alpha\in[0,1]\) 的压力代价 \(A_\alpha=\alpha P(\beta_0)+(1-\alpha)P(\beta_1)-P(\alpha\beta_0+(1-\alpha)\beta_1)\)，Cauchy 给 \({\cal H}^2\le e^{-A_\alpha}e^{-A_{1-\alpha}}\le e^{-A_\alpha}\)，从而
\[
         A_\alpha\le-2\log\cos(L_{01}/2)\le C L_{01}^2
                                 \qquad (L_{01}\le1).                  \tag{2}
\]
这里并没有从一般较大长度推出端点的压力控制。若 \(r_*>0\)，长度也可由磁方差定标，
\[
       L_{01}\le r_*^{-1}\log[v(\beta_1)/v(\beta_0)] .
\]
现在按从冷到热的方向写 \(x=\beta_c-b\)，取 \(m=2\lceil4/r_*\rceil\)。以 \(y(x)=1/v(\beta_c-x)\) 等距划分，令 \(y(x_j)=1+j/m,\ 0\le j\le m\)，并写 \(w_j=x_j-x_{j-1}\)。\(r_*=0\) 时 (1) 自然成立。每个相邻两段合并的热长度至多 \(2/(m r_*)<1\)。三点 \(x_{j-1},x_j,x_{j+1}\) 的两端倒方差在 \(x_j\) 处作直线插值，与实值的有符号差为
\[
      \frac1m\frac{w_j-w_{j+1}}{w_j+w_{j+1}} .
\]
若此数为正，令末项比例为 \(\epsilon_j\)，则两端磁方差按该权的调和平均除以中间方差，等于 \(y(x_j)/(y(x_j)+\epsilon_j/m)\)。[磁源可分别分配的压力下界 (2)、(6)](rotor-bridge-pressure.md)要求
\[
       c\,\epsilon_j^2/m^2
           \le [d(\beta_c-x_j)/v(\beta_c-x_j)^2] A_{\alpha_j}
           \le C d(\beta_c)/(m^2 r_*^2).
 \tag{3}
\]
最后一项使用 (2)、\(v\ge1/2\)，以及非负源未归一四阶缺口在全部亚临界温度上不超过其临界盒值。原证明与其勘误分别见[四点耦合单调性](https://arxiv.org/abs/2207.12247)和[勘误](https://arxiv.org/abs/2611.09151)。

于是每一步 \([(w_j-w_{j+1})/(w_j+w_{j+1})]_+\le C\sqrt{d(\beta_c)}/r_*\)。若此上界至少为 \(1/2\)，由 \(r_*\le\sqrt2\) 已有 (1)。反之 \(w_{j+1}\ge e^{-C'\sqrt{d(\beta_c)}/r_*}w_j\)。比较间隔 \(m/2\) 的各段后分别相加得到 \(W_2\ge e^{-C'm\sqrt{d(\beta_c)}/r_*}W_1\)。因 \(m\le C/r_*\)，证明 (1)。这个论证允许不同局部温差相距很多倍，不假定有限尺寸的温度曲线有已知标度函数。

因此，若原磁化高斯化而全冷侧的倒方差仍向上弯曲一个固定比例，那么这一实际温区内必有一处 \(r(b)\) 趋零。在 \(v(b)\ge1/2,\ d(\beta_c)\to0\) 时，这也等价于原磁化平方与整盒热能的相关系数沿某些温度趋零。要从 (1) 得尺度一致的原四点下界，仍需控制真实温差的方向及整段温区中的磁热响应。
