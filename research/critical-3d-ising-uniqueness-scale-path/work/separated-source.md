# 用分离点关联重建原格距的磁源响应

在[原模型与固定归一化](../input/foundation.md)中，令 $a=1/R$，归一化常数记作 $b_R$。本节在原格距上把间距至多 $\epsilon$ 的自旋对收缩，保留其真实二点函数。对磁源生成函数，所有不按这一对收缩的贡献在有界物理区域上的总误差是 $O((\epsilon+a)^3)$。据此可在任意两个格距之间使用同一个固定分离距离和有限个关联函数，校准短距离方差只用原窗 $\psi$ 的单位方差。

## 在一个格距上收缩近对

取固定实 $f\in C_c^\infty(\mathbb R^3)$。用物理坐标 $v_i=ax_i$，记 $S_{n,R}$ 为原格点 $n$ 自旋期望乘 $b_R^n$ 的原子测度，包含重复的点。记 $F_R(z;f)=\mathbb E e^{z X_{1/R}(f)}$。给定 $0<\epsilon\le1$，置
$$
 A_{n,R}^{\epsilon}(f)=\int_{\min_{i<j}|v_i-v_j|>\epsilon}
              \prod_i f(v_i)\,dS_{n,R},\qquad
 v^{<}_{R,\epsilon}(f)=\int_{|v-w|\le\epsilon}f(v)f(w)\,dS_{2,R}.
$$
约定零阶为一，奇数阶为零。定义 $H_R^\epsilon(z;f)=\sum_n z^n A_{n,R}^{\epsilon}(f)/n!$。紧支集内的 $\epsilon$ 分离集点数有界，故它是多项式。对任意固定 $T$，所有实 $R\ge1$、$|z|\le T$ 上有
$$
 \left|F_R(z;f)-
  \exp\!\big(z^2 v^{<}_{R,\epsilon}(f)/2\big)H_R^\epsilon(z;f)\right|
 \le C_{f,T}(\epsilon+a)^3.                                         \tag{1}
$$
这里 $z$ 可为复数；在特征函数中取 $z=it$。高斯因子是局部配对的生成函数。有符号源的 $v^{<}_{R,\epsilon}(f)$ 可以有符号，(1) 不依赖它的正性。

证明使用[原格点配对递推 (5)–(6)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/contact-moment-decomposition.md)。对指定一对标号 $i,j$，$S_n-S_2^{ij}S_{n-2}^{\widehat{ij}}$ 非负，且不超过配对中把 $i$ 连向 $j$ 以外标号的所有 Wick 项之和。记 $W_P$ 为一个完整标号配对 $P$ 的二点函数乘积测度，各因子用不相交的变量。上述原子测度递推允许重复坐标。

在 (1) 右侧乘积按 $z$ 展开并乘回 $n!$，得到对部分配对 $M$ 求和。$M$ 中的每一对必须相距至多 $\epsilon$，剩余标号须两两相距大于 $\epsilon$。被积权重是 $M$ 的二点函数乘积与剩余标号的原自旋关联的乘积。对一组固定的坐标，连起所有距离至多 $\epsilon$ 的标号。
 
- 若所得图本身为匹配，唯一可能的 $M$ 正是这一匹配。依次剥离它的各条边，对差值使用递推和 Wick 上界。每个误差项的完整配对都漏掉了某条近边。按第一条漏边归类即可，每份配对至多计一次。
- 若有两条近边共享一个端点，则每个完整配对都漏掉至少一条近边。真实关联受所有 Wick 项的和控制。近对展开中的剩余关联同样受 Wick 项控制；给定完整配对，至多有 $2^{n/2}$ 种方式指定其部分边为 $M$。

因此 $n$ 阶系数差乘 $n!$ 的绝对值至多为
$$
 (1+2^{n/2})\sum_P\ \sum_{\{i,j\}\notin P}
   \int {\bf1}_{\{|v_i-v_j|\le\epsilon\}}\prod_\ell|f(v_\ell)|\,dW_P .
                                                                    \tag{2}
$$
估计此式时，$i,j$ 位于不同的二点因子。每个带 $|f|\otimes|f|$ 权的二点因子总质量至多 $C_f$，其任一坐标在一个格点上的边际质量至多
$$
 b_R^2\|f\|_\infty^2\chi_{c_f R}\le C_f R^{-3}.
$$
这是[原窗方差及磁化率比较](localized-perturbation.md)。半径 $\epsilon$ 的物理球至多含 $C(1+R\epsilon)^3$ 个格点。独立积分这两个因子的锚点后，(2) 至多为 $(n-1)!!\, n^2 C_f^{\,n}(\epsilon+a)^3$，常数已吸收 $2^{n/2}$。除以 $n!$ 后在任意有界复圆盘上绝对可和，得 (1)。误差来自两个不同二点因子的端点相遇，即使同一二点因子在零位移高度集中，估计也适用。

## 用固定窗校准短距离方差

令 $d_R(\epsilon)=b_R^2 R^3\sum_{|y|\le\epsilon R}G(y)$。由原窗比较它一致有界。格上平移恒等式给出
$$
 R^{-3}\sum_x f(x/R)f((x+y)/R)
 =R^{-3}\sum_x f(x/R)^2
  -\tfrac12 R^{-3}\sum_x |f((x+y)/R)-f(x/R)|^2 .
$$
最后一项为 $O_f(|y/R|^2)$，第一项与 $\|f\|_2^2$ 相差 $O_{f,N}(a^N)$。于是 $v^{<}_{R,\epsilon}(f)=d_R(\epsilon)\|f\|_2^2+O_{f,N}(\epsilon^2+a^N)$。同式用于 $\psi$，并用 $v^{<}_{R,\epsilon}(\psi)=1-A_{2,R}^{\epsilon}(\psi)$，得到
$$
 v^{<}_{R,\epsilon}(f)
 =r_f[1-A_{2,R}^{\epsilon}(\psi)]+O_{f,\psi,N}(\epsilon^2+a^N),
 \qquad r_f=\|f\|_2^2/\|\psi\|_2^2 .                               \tag{3}
$$
在 $f=\psi$ 时此式精确。该校准保留了可能的白噪声接触项，也允许浓缩在任何中间格点距离上的二点质量。

## 两个真实起点的有限阶估计

写 $R,S$ 为两个逆格距，$a=R^{-1},b=S^{-1}$。给定 $m\ge1$ 和 $|t|\le T$，在 (1) 中取 $z=it$，用 (3) 替换指数，并把分离点展开截至 $2m$ 阶。以 $V_f=\sup_R\mathbb E X_{1/R}(|f|)^2$，记 $E_m(x)=\sum_{j>m} x^j/j!$。Wick 上界给出的截尾不超过 $E_m(T^2V_f/2)$。因此
$$
\begin{split}
 |\mathbb E e^{itX_{1/R}(f)}-\mathbb E e^{itX_{1/S}(f)}|
 \le C_{f,\psi,T}\bigg[&
  (\epsilon+a+b)^3+\epsilon^2+a^4+b^4+
  E_m(T^2V_f/2)+|A_{2,R}^{\epsilon}(\psi)-A_{2,S}^{\epsilon}(\psi)|\\
 &+\sum_{j=1}^{m}\frac{T^{2j}}{(2j)!}
          |A_{2j,R}^{\epsilon}(f)-A_{2j,S}^{\epsilon}(f)|\bigg].
\end{split}                                                         \tag{4}
$$
对 $f=\psi$ 可删去 $\epsilon^2+a^4+b^4$。全部常数独立于 $m,\epsilon,R,S$。给定精度，可先选 $\epsilon$ 和阶数，再在相同的有界、分离的物理区域上比较原格距的有限阶关联；探针的完整方差及原始 FK 排名质量均已由 (4) 的右端替代。对有限组源的线性组合同样成立。式 (4) 支付了近对和高阶尾的误差；分离区上的关联差仍需估计。

## 在规定的小区域上选择极限

每一偶数阶 $n$ 预先给定任意一个非空开集 $U_n\subset\operatorname{Conf}_n(\mathbb R^3)$。它可以只包含一份指定形状附近的点组。以下条件对原模型是充要的：对每个 $n=2,4,\ldots$，对每个支于 $U_n$ 的紧支光滑探针，格上 $S_{n,R}$ 的积分都有全实格距极限。也可只取稠密的可数探针。事实上，两条任意场切线的分离点关联密度实解析；在 $U_n$ 上弱相等即在连通的整个 $\operatorname{Conf}_n(\mathbb R^3)$ 上相同。格点分离层级沿每条收敛子列局部一致趋向这些密度。因此任意固定 $\epsilon>0$ 时，(4) 中每个所需有限阶积分在这两条子列上极限相同，硬球边界在连续极限中为零测集。令 $\epsilon\downarrow0,m\to\infty$ 得到全场特征泛函相同，调用原有紧性与矩接口即可。必要性由同一分离层级收敛给出。[分离点解析性与格点收敛](../input/foundation.md)

式 (4) 为全分离区提供显式误差。最后的小区域准则使用解析唯一延拓，此处未估计任意指定 $U_n$ 的误差传播速率。在同一小球测量多组盒磁化时，[原格局部比较](local-window-comparison.md)给出正幂误差界。即使只比较一个开集，仍须在真实临界模型上选出该处的关联函数。
