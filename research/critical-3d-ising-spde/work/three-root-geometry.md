# 弱幽灵三根热导的普通三角不等式

有限无场两体铁磁 Ising 图，\(Y=\sum_s a_s q_s,\ a_s\ge0\)，记 \(G_{ij}=E(q_iq_j)\)、\(F_i=E(q_iY)>0\)、\(C_{ij}=\operatorname{Cov}(Y^2,q_iq_j)\)，\(\theta_{ij}=C_{ij}/(2F_iF_j)\)。磁源无须另作归一。下述结论针对普通三角 \(\theta_{ik}\le\theta_{ij}+\theta_{jk}\)。

一般有限铁磁图上的普通三角已有完整电流证明。本文各项有限图、系数和关节点证书也单独给出成立的范围。[一般图的三根不等式 (A)–(D)](rotor-three-root-response.md)

* **任意原图的四标记定理。** 三根和某个源三次单项式的标记并集至多四站时，三角裕度的该系数总非负。任意内部未标记自旋及任意近割边均容许。因而在三根及任意第四站上放置任意强度的非负磁源，普通三角成立。
* **关节点拼接定理。** 若原图的每个双连通块对其全部正源、全部三根满足普通三角，整图也如此。任意长度环及任意非均匀耦合的整数多项式证书给出该性质，故任意多环的仙人掌图成立。边、任意不超过五站的块和下表中的已证块均可任意拼接。
* **真实三维自由盒。** 在 \(3^3\) 自由立方、54 根原近邻键同耦合时，对每个温度、每个非负磁源、每组三根，三角成立。\(2^3\) 自由立方还容许三个方向独立取强度，并容许另指定一根键具有任意第四种强度。两项均为覆盖所有系数的整数检验。

五、六个不同标记落在一般大双连通块内时的符号仍未决。以下的双样本表示、精确等号及一般图上两个接触点的推导，均不假设热导已是度量。[弱幽灵热导](rotor-ghost-thermal.md) · [平方距离与原空间代价](rotor-ghost-capacity.md)

## 两个原磁端点的交换

令磁端点分布 \(h_i(s)=a_sG_{is}/F_i\)，记 \(D(p,q)=\mathrm{TV}(p\otimes q,q\otimes p)\)。在树上，把边的独立符号相乘即可取出任意二、四点。对四标记，三种配对积有两个共同最小值，四点矩是其最大值。故 \(-\kappa(i,j,s,t)/2=\min(G_{is}G_{jt},G_{it}G_{js})\)，包括同站重根。因此严格有
\[
 \theta_{ij}=D(h_i,h_j)=\sum_{s<t}|h_i(s)h_j(t)-h_j(s)h_i(t)|.             \tag{1}
\]
对一枚真树边 \(ij\)，其两侧在 \(i,j\) 的未归一内侧磁腿为 \(A,B\)，边传递率为 \(r\)。此时似然比在每侧都为常数，(1) 给 \(\theta_{ij}=AB(1-r^2)/[(A+rB)(B+rA)]\)。任意概率族的 \(D\) 会违反普通三角。例如 \(p=(6,3,1)/10,\ q=(2,1,2)/5,\ w=(1,3,6)/10\) 有 \(D(p,q)=D(q,w)=.30,\ D(p,w)=.65\)。树的磁腿另有结构。

一般图的双流切换给 \(0\le-\kappa(i,j,s,t)/2\le\min(G_{is}G_{jt},G_{it}G_{js})\)。裕度由每对磁端点的两条原电流是否接触决定。对任一站 \(u\)，边际化与重复根还给
\[
 \theta_{ij}\ge D(h_i,h_j)\ge\mathrm{TV}(h_i,h_j),\qquad
 1-\theta_{ij}\ge h_i(u)h_j(u).                                          \tag{2}
\]
最后一式保留两枚磁端点同为 \(u\) 的正项。平面图中若四个标记同在一面，边界 Pfaffian 公式令 \(-\kappa/2\) 等于按面次序交叉的那一对二点乘积。若 \(s,t\) 在弦 \(ij\) 的同一边，交换的最小配对已经等于此积。若它们交替，则附加量为 \(\min(G_{is}G_{jt},G_{it}G_{js})-G_{ij}G_{st}\)，须乘磁权后汇总。这给出环路相对 (1) 的精确修正。[Aizenman–Duminil-Copin，双流切换](https://annals.math.princeton.edu/2021/194-1/p03) · [Aizenman–Duminil-Copin–Tassion–Warzel，平面边界 Pfaffian 公式](https://arxiv.org/abs/1801.04960)

## 关节点拼接

一块挂支通过单站 \(u\) 接余图。挂支内部磁源为 \(S\)，原 \(u\) 的源计在余图。设 \(s=E(Sq_u)\)。给定余图，\(E(S\mid q_u)=s q_u\)，\(\operatorname{Var}(S\mid q_u)\) 是常数。因此余图的全部 \(F,C\) 等于在 \(u\) 增加源 \(s\) 后的余图原量，边耦合不变。

若挂支内仅含三根中的 \(i\)，令 \(g=G_{iu},\ e=E(Sq_i)-gs\)，\(w=\operatorname{Cov}(S^2,q_iq_u)\)。在钉住 \(q_u=+1\) 的铁磁态，\(e=\operatorname{Cov}_+(S,q_i)\ge0\)，且 \(w-2se=\kappa_+(S,S,q_i)\le0\)。后者是非负外场的 GHS，原无场 GKS 还给 \(w\ge0\)。对外部任一站 \(j\)，分别条件化 \(q_i,Sq_i,S^2q_i\) 得
\[
 F_i=gF_u+e,\qquad C_{ij}=gC_{uj}+2e F_j+(w-2es)G_{uj}.
\]
这里 \(F_u,F_j,C_{uj}\) 均用有效余源。若 \(e>0\)，置 \(\lambda=gF_u/F_i,\ \alpha=s-w/(2e)\in[0,s]\)，于是
\[
 \theta_{ij}=\lambda\theta_{uj}+(1-\lambda)\big[1-\alpha G_{uj}/F_j\big]. \tag{3}
\]
\(e=0\) 时 \(w=0\) 并只需首项。写 \(a'_u=a_u+s\)，则 \(\alpha\le a'_u\)。若 \(i\) 是三角的端点，由 (2) 有 \(\theta_{jk}\ge\alpha|G_{uj}/F_j-G_{uk}/F_k|\)。若 \(i\) 是中间站，由 (2) 及 \((1-h_j(u))(1-h_k(u))\ge0\) 有 \(\theta_{jk}\le2-h_j(u)-h_k(u)\le2-\alpha(G_{uj}/F_j+G_{uk}/F_k)\)。故把端点或中间站 \(i\) 由 \(u\) 提升回挂支后，三角都保留。\(u\) 与另一根重合也包括在内。在每个割点把图分成两侧，至少一侧的严格内部至多一枚标记根。吸收该侧的源并对块数归纳，即证拼接定理。[Griffiths–Hurst–Sherman，非负场第三累积量](https://doi.org/10.1063/1.1665211)

## 任意内部图的四标记检验

清除正分母后，须证
\[
 N=F_k C_{ij}+F_i C_{jk}-F_j C_{ik}\ge0.                               \tag{4}
\]
取 \(i=0,j=1,k=2\)，可加入一枚第四站 3，任意其余未标记站仍在原态中。写
\[
 x=G_{02},\ y=G_{01},\ z=G_{12},\ u=G_{03},\ v=G_{23},\ w=G_{13},
 \qquad K=-\kappa(0,1,2,3),\qquad B=x-yz\ge0 .
\]
下表给 \(N\) 对源三次单项式的系数除以 2。省略的行由交换 \(0,2\)（同时交换 \(y,z\) 与 \(u,v\)）得到。

| 源标号 | 裕度系数除以 2 |
|---|---|
| 三标号全同，或 \(002,022\) | \(0\) |
| \(001,011\) | \(2B,\ 2yB\) |
| \(012\) | \(1+3x^2-2xyz-y^2-z^2\) |
| \(003,033\) | \(2wx-K,\ u(2wx-K)\) |
| \(113\) | \(K-2wyz\) |
| \(133\) | \(wK+2uv-2uwz-2vwy\) |
| \(013\) | \(3uB+v(1-y^2)-w(z-xy)\) |
| \(023\) | \(-2Kx+uxz-uy+vxy-vz+3wx^2+w\) |

这些式子由展开 \(G_{0123}=xw+yv+zu-K\) 得到。双流切换给 \(K\le2wx\)。在钉 \(q_1=+\) 的原态上，\(\kappa_+(q_0,q_2,q_3)=-K+2wyz\le0\)。故 \(133\) 至少为 \(2(u-wy)(v-wz)\ge0\)。\(012\) 对 \(x\ge yz\) 单调增，在 \(x=yz\) 等于 \((1-y^2)(1-z^2)\)。\(013\) 由 \(v\ge wz\) 下盖于 \((3u+wy)B\)。

对 \(023\) 先用 \(K\le2wx\)，剩下
\[
 w(1-x^2)-u(y-xz)-v(z-xy)\ge0 .
\]
给定两枚端点 \(q_0,q_2\)，对称性使 \(E(q_1\mid q_0,q_2)=[(y-xz)q_0+(z-xy)q_2]/(1-x^2)\)。上式恰是 \((1-x^2)E\operatorname{Cov}(q_1,q_3\mid q_0,q_2)\ge0\)。自由度中出现正负混合场时，条件测度仍为两体铁磁 Ising，FKG 仍适用。有限耦合有 \(x<1\)，硬锁定可取极限。

特别地，只在 \(0,2\) 放两端磁源时，任意中间根都恰取三角等号。由于四标记系数已全部处理，给该源再添任意第四站的任意正权，也无法造成违反。第一个尚须对一般图研究的重复源项含五个不同标记，其 \(a_s^2a_t\) 系数除以 2 为
\[
 2G_{si}G_{sk}G_{tj}-G_{sk}K_{stij}-G_{si}K_{stjk}+G_{sj}K_{stik},
 \qquad K_{abcd}=-\kappa(a,b,c,d).
\]
前三因子对应同一组三条独立原电流 \((si),(sk),(tj)\)。直接切换其中两条可能改变与第三条的接触事件，全图结论还需控制这种接触。

## 两条物理邻边所夹的角

若含中间站 \(j\) 的任意零场子图只通过 \(i,k\) 接外部，且磁源在外部，则条件均值为 \(E(q_j\mid q_i,q_k)=Aq_i+Bq_k\)，其中 \(A,B\ge0\)。外部的任一站 \(p\) 满足 \(F_j=AF_i+BF_k\)，\(C_{pj}=A C_{pi}+B C_{pk}\)。故 \(\theta_{pj}\) 是 \(\theta_{pi},\theta_{pk}\) 的同一凸组合，三根 \(i,j,k\) 精确取等号。

更具体地，\(j\) 的原物理度恰为二且直接接 \(i,k\)，允许 \(j\) 本身有任意正磁权 \(b\)。写 \(Y=S+bq_j\)，\(S\) 在余图。令 \(t=\tanh J_{ij}\tanh J_{jk}\)，\(c=1-A^2-B^2\)。对余图完全删去 \(j\) 后的零场律加下标 0，\(g_0=G^0_{ik}\)，\(P_0=E_0(Sq_i), Q_0=E_0(Sq_k), C_0=\operatorname{Cov}_0(S^2,q_iq_k)\)。则 (4) 的常数项为零，一次项为
\[
 \frac{c(1-t^2)^2}{(1+t^2)(1+tg_0)^2}
 \bigg[4P_0 Q_0-\frac{1-tg_0}{1+tg_0}C_0\bigg]\ge0,                  \tag{5}
\]
二次项为 \(4E(Sq_j)(G_{ik}-G_{ij}G_{jk})\ge0\)，没有更高次。故对于余图任意宽广的磁源，度二中间站所夹物理角确实满足普通三角。

验证 (5) 时先对 \(b\) 展开。记现有 \(P=E(Sq_i),Q=E(Sq_k),g=G_{ik},C=\operatorname{Cov}(S^2,q_iq_k)\)。一次项是 \(4[cPQ-AB(P^2+Q^2)]-(c-2ABg)C\)，且 \(AB/c=t/(1+t^2)\)。积分 \(j\) 后，余图相对删站零场律的密度为 \((1+tq_iq_k)/(1+tg_0)\)。所以 \(P-tQ=(1-t^2)P_0/(1+tg_0)\)，\(Q-tP\) 对称，\(C=(1-t^2)C_0/(1+tg_0)^2\)。代入得 (5)，用 \(C_0\le2P_0Q_0\) 完成。

## 第三条正磁臂的有限强度效应

可直接从前节的度二等号面接一根可调强弱的原铁磁键。设中间站 \(j\) 的三个原邻点为 \(i,k,\ell\)，源在 \(j\) 处为零，其余磁源任意。积分 \(j\) 后对三个邻点作精确星三角变换。把**新生成的** \(ik\) 有效耦合单独撤去，保留新生成的 \(i\ell,k\ell\) 耦合和全部其它原边，得到另一张真实的零场铁磁余图 \(\mu_0\)。记 \(T=\tanh J_{ik}^{\rm eff}\)、\(g=G^0_{ik}\)、\(K^0_{Yik\ell}=-\kappa_0(Y,q_i,q_k,q_\ell)\)，并以 \(N_{abc}\) 表示 (4) 中间站为 \(b\) 的分子。存在显式正因子 \(c_\star\)，使
\[
 N_{ijk}=c_\star\left[N^0_{i\ell k}
       +\frac{T C^0_{ik}}{1+Tg}\left(2gF^0_\ell-K^0_{Yik\ell}\right)\right].       \tag{6}
\]
由双流切换，对每个磁端点 \(s\) 有 \(K^0_{sik\ell}\le 2G^0_{ik}G^0_{s\ell}\)，故修正项非负。只要以上真实余图的 \((i,\ell,k)\) 满足三角，就不能通过原站 \(j\) 的第三根磁臂制造 \((i,j,k)\) 的局部反例。第三臂取任意正强度均成立。

为证 (6)，零场奇性给
\[
 E(q_j\mid{\rm 外})=A_i q_i+A_k q_k+A_\ell(1-\lambda q_iq_k)q_\ell .
\]
固定 \(q_iq_k=\pm1\) 后，改变 \(q_\ell\) 的半差为
\[
 B_\pm=\frac{\sinh(2J_{j\ell})}
 {\cosh(2(J_{ji}\pm J_{jk}))+\cosh(2J_{j\ell})}.
\]
故 \(A_\ell=(B_++B_-)/2>0\)。另一方面，四个边界条件的 \(\cosh\) 交叉比给 \(e^{4J_{ik}^{\rm eff}}=B_-/B_+\)，所以 \(\lambda=(B_--B_+)/(B_-+B_+)=2T/(1+T^2)\)。置 \(z=q_iq_k\)、\(D=1+Tg\)。实际外部律相对 \(\mu_0\) 的密度为 \((1+Tz)/D\)。上式前两个线性项在 (4) 中完全相消。对剩项用
\((1+Tz)(1-\lambda z)=(1-T^2)(1-Tz)/(1+T^2)\)、
\(E_\mu Y^2-E_0Y^2=T C^0_{ik}/D\) 和
\(C^\mu_{ik}=(1-T^2)C^0_{ik}/D^2\)，直接展开即得 (6)，其中 \(c_\star=A_\ell(1-T^2)^2/[(1+T^2)D^2]\)。第三臂为零时回到度二等号。这里从头到尾使用的两个原态都是非负耦合。

## 对整个耦合锥的整数检验

以 \(v_e=e^{2J_e}-1\ge0\) 写原边权 \(1+v_e\mathbf1_{q_i=q_j}\)，记未归一偶矩多项式 \(P_S\)，\(Z=P_\varnothing\)。原图不变时，可对 \(Z^3 N\) 的每个源三次项检查其全部边活度系数。基本项只有
\[
 P_{kw}\,[ZP_{ijuv}-P_{ij}P_{uv}]
]
及 (4) 的两种换位，其中 \(u,v,w\) 对源指标排对称，重复的自旋按奇偶约去。每个独立边变量次数至多三。一元系数非负足以证明本计算的均匀温度命题，多元系数非负则覆盖整个标定的铁磁耦合锥。

单一环上的一个源系数总共最多六个不同标记，至少有三个不同的三角根。两个连续标记之间所有未标记站可串联消去，传递率为该段各原传递率之积。余下是 \(m=3,4,5,6\) 之一的环，每条耦合保留独立参数。因此覆盖下表四个环即可给出任意长度环的结论。三个根中间站固定在 0，并只约去两端互换。其它家族还约去图的同构与相应变量重命名。五站任意图是完整 \(K_5\) 将缺边变量置零所得。

| 原图及参数 | 根与源标记代表数 | 严格正的边多项式单项数 | 负项数 |
|---|---:|---:|---:|
| 3、4、5、6 环，每边独立 | 10、30、30、10 | 134、1871、8050、10980 | 0 |
| \(K_4\)，6 边独立 | 10 | 12404 | 0 |
| \(K_5\)，10 边独立 | 13 | 3893118 | 0 |
| \(K_{2,3}\)，6 边独立 | 96 | 122483 | 0 |
| \(K_{3,3}\)，9 边独立 | 73 | 6902239 | 0 |
| 三角柱，9 边独立 | 256 | 23219859 | 0 |
| \(2^3\) 立方，三方向独立 | 452 | 641514 | 0 |
| 同立方，再独立指定一根例外键 | 4824 | 20716785 | 0 |
| \(3^3\) 真实自由立方，54 边同温 | 678187 | 101572855 | 0 |

最后一行有 254 种有序中根、无序两端的几何轨道，463 个源系数恒零。计算用九站切片求全部 17,902 个零、二、四根矩所对应的 504 个对称轨道。先在 \(u^{\#\text{失配边}}\) 的基底上用有符号整数打包，单系数绝对值至多 \(2^{27}\)，故每位 30 比特可无损解码，再换回 \((1+v)^{54-\#\text{失配边}}\)。对三次积取基数 \(A=2^{256}\)，因为 \(P_S(v)\) 的系数由 FK 展开非负，且 \(P_S(1)\le2^{27+54}\)，每枚待判系数的绝对值远小于 \(A/2\)。在 \(v=A\) 的精确整数值上同时检测所有进位格的最高位。若存在任何负系数，最低次的负位必触发最高位，或整个整数为负。该检查没有温度网格、拟合或浮点容差。

## 实际格点上的最小三角裕度

在同一个指定耦合 \(\beta_0=0.221654626\) 下，取以前归档的真自由盒切片矩，逐一对所有 \(i,j,k\) 互异的原站核对 \(\theta_{ij}+\theta_{jk}-\theta_{ik}\)。即使站在磁源为零的中央层，也保留为候选根。对两条正项各取区间下端，对被减项取上端，最后再向下舍入，得到以下严格下界。

| 三维自由盒 | 全盒平源 | 两端分离磁窗 |
|---|---:|---:|
| \(4^3\) | .25350 | .17097 |
| \(4\times4\times6\) | .24277 | .15665 |
| \(4\times4\times8\) | .23845 | .11702 |

两端源在 \(4^3\) 各占一层，在另两盒各占两层，中央原物理边都保留。对 \(3^3\) 平源同法得 .28069。这里固定了具体探针，区别于上节 \(3^3\) 的全正源、全温定理。[切片矩及其误差传播](ghost-thermal-probe.md) · [归档原切片](../output/ghost-thermal-probe.slice-input.csv.gz)

平源周期盒按完整真实 FK 轨道矩阵取值。利用平移和立方对称，将 \(j\) 固定为原点，枚举一端的位移轨道以及另一端的全部原站，再重复四次删一链计算。

| 周期边长 | 实测最小三角裕度 | 四个删一链最小值的范围 | 最大 \(\theta_{ik}/(\theta_{ij}+\theta_{jk})\) |
|---:|---:|---:|---:|
| 16 | .05568 | .05347–.05700 | .76662 |
| 24 | .04930 | .04744–.05089 | .77363 |
| 32 | .04002 | .03887–.04217 | .77460 |

三个最小值都由同轴的三个连续原站取得。这里是已有同批全位移统计的诊断，删一范围也只给有限统计量的波动。若某一大图能证明全部普通三角，则沿原路径可把端距上盖为沿路径各段热导之和。无限格上的相应估计仍待证明。[全部周期响应轨道](../output/ghost-thermal-probe.spectrum-orbit.csv) · [原批统计](../output/ghost-thermal-probe.spectrum-block.csv.gz)

## 可复演的证书

第一段使用 Python 与 python-flint。将代码存为临时脚本，以 `uv run --with python-flint python <脚本>` 运行，亦可在命令末指定单个表中代号。源和根只按真正保持该参数家族的同构约化，耦合变量重命名保留每个系数的符号。

~~~python
import itertools as it
import math
from collections import Counter
from functools import cache
from flint import fmpz_mpoly_ctx

def network(label):
    if label.startswith("cycle"):
        n = int(label[5:])
        return n, [(i, (i+1)%n, i) for i in range(n)], [], True
    if label in ("cube", "contact"):
        n = 8
        edges = [(i, i^b, 3 if label=="contact" and (i,b)==(0,1) else h)
                 for h,b in enumerate([1,2,4]) for i in range(n) if not i&b]
        group = []
        for shift in range(8):
            for axes in it.permutations(range(3)):
                p = tuple(shift^sum((v>>h&1)<<axes[h] for h in range(3)) for v in range(n))
                if label=="cube" or {p[0],p[1]}=={0,1}:
                    group.append(p)
        return n,edges,group,False
    if label in ("K4","K5"):
        n=int(label[1]); pairs=list(it.combinations(range(n),2))
    elif label in ("K23","K33"):
        m,n=int(label[1]),int(label[1])+int(label[2])
        pairs=list(it.product(range(m),range(m,n)))
    else:
        n=6
        pairs=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
    edge_set=set(pairs)
    group=[p for p in it.permutations(range(n))
           if {tuple(sorted((p[i],p[j]))) for i,j in pairs}==edge_set]
    return n,[(i,j,t) for t,(i,j) in enumerate(pairs)],group,False

def check(label):
    n,edges,group,cyclic=network(label); sites=range(n)
    gens=fmpz_mpoly_ctx.get(tuple("v"+str(i) for i in range(max(h for _,_,h in edges)+1))).gens()
    weight={s:math.prod(1+gens[h] for i,j,h in edges if not ((s>>i^s>>j)&1))
            for s in range(0,1<<n,2)}
    @cache
    def moment(mask):
        return sum((-1 if (s&mask).bit_count()%2 else 1)*v for s,v in weight.items())
    @cache
    def cov(p,q):
        return moment(0)*moment(p^q)-moment(p)*moment(q)
    def pair(p,q):return (1<<p)^(1<<q)
    total=Counter()
    for j in ([0] if cyclic else sites):
        for i,k in it.combinations((v for v in sites if v!=j),2):
            images=[(p[j],*sorted((p[i],p[k]))) for p in group]
            if images and (j,i,k)!=min(images):continue
            fixed=[p for p in group if p[j]==j and {p[i],p[k]}=={i,k}]
            for src in it.combinations_with_replacement(sites,3):
                if cyclic:
                    if len({i,j,k,*src})!=n:continue
                elif src[0]==src[2] or src!=min(tuple(sorted(p[v] for v in src)) for p in fixed):
                    continue
                val=0
                for a,b,c in set(it.permutations(src)):
                    s=pair(a,b)
                    for h,l,o,sign in [(i,j,k,1),(j,k,i,1),(i,k,j,-1)]:
                        val+=sign*moment(pair(o,c))*cov(pair(h,l),s)
                coeff=val.coeffs() if val else []
                assert all(t>0 for t in coeff),(label,j,i,k,src)
                total["marked"]+=1;total["positive"]+=len(coeff)
    return tuple(total[k] for k in ("marked","positive"))

cases=["cycle3","cycle4","cycle5","cycle6","K4","K5","K23","K33","prism","cube","contact"]
expected=[(10,134),(30,1871),(30,8050),(10,10980),(10,12404),(13,3893118),
          (96,122483),(73,6902239),(256,23219859),(452,641514),(4824,20716785)]
if __name__=="__main__":
    import sys
    for case in (sys.argv[1:] or cases):
        got=check(case);assert got==expected[cases.index(case)];print(case,got,flush=True)
~~~

下一段只需 Python 标准库，命令 `uv run python <脚本> 3 all` 重做真实三维自由盒。将最后一参改为 `local` 只检查以两条原近邻边为角的三根情形。

~~~python
import itertools as it,sys,time
from functools import lru_cache
from collections import Counter
def run(L,kind):
 n=L**3;sites=range(n);w=L*L;M=3*L*L*(L-1)
 co=lambda s:(s%L,s//L%L,s//w)
 num=lambda c:c[0]+L*c[1]+w*c[2]
 sym=[]
 for perm in it.permutations(range(3)):
  for flip in it.product((0,1),repeat=3):
   sym.append(tuple(num([L-1-co(s)[a] if f else co(s)[a] for a,f in zip(perm,flip)]) for s in sites))
 s_small=n+3;B=1<<s_small
 stride=8*((3*(n+M)+14)//8);A=1<<stride
 ones=sum(A**k for k in range(3*M+1));H=ones*(A//2);bump=ones*((A//2)-1)
 powers=[(1+A)**k for k in range(M+1)]
 ns=1<<w;h=[sum((s>>i^s>>j)&1 for i in range(w) for j in (i+1,i+L) if j<w and (j==i+L or i%L!=L-1)) for s in range(ns)]
 def moment(mask):
  v=[1]*ns
  for z in range(L):
   if z:
    for bit in range(w):
     step=1<<bit
     for c in range(0,ns,2*step):
      for a in range(c,c+step):
       b=a+step;l,r=v[a],v[b];v[a]=l+(r<<s_small);v[b]=r+(l<<s_small)
   mark=mask>>(w*z)
   v=[(-x if (s&mark).bit_count()%2 else x)<<(s_small*h[s]) for s,x in enumerate(v)]
  value=sum(v);hist=[]
  for j in range(M+1):
   t=value&(B-1);t=t-B if t>=B//2 else t;hist.append(t);value=(value-t)>>s_small
  assert value==0 and sum(map(abs,hist))<=1<<n
  return sum(c*powers[M-j] for j,c in enumerate(hist))
 ids={};Z=[]
 for k in (0,2,4):
  for t in it.combinations(sites,k):
   mask=sum(1<<j for j in t)
   if mask not in ids:
    index=len(Z);Z.append(moment(mask))
    for g in sym:ids[sum(1<<g[j] for j in t)]=index
 pair=[[1<<i^1<<j for j in sites] for i in sites]
 @lru_cache(None)
 def z4(a,b):return Z[0]*Z[a]*Z[b]
 @lru_cache(None)
 def z3(a,b,c):return Z[a]*Z[b]*Z[c]
 def piece(a,b,t):
  # 't' is the spare two-point mask.
  return z4(ids[t],ids[a^b])-z3(*sorted((ids[t],ids[a],ids[b])))
 seen=set();count=Counter();bad=0;first=None;t0=time.monotonic()
 for j in sites:
  for i,k in it.combinations((v for v in sites if v!=j),2):
   if kind=='local' and any(sum(abs(a-b) for a,b in zip(co(v),co(j)))!=1 for v in (i,k)):continue
   if (j,i,k) in seen:continue
   for g in sym:seen.add((g[j],*sorted((g[i],g[k]))))
   fixing=[g for g in sym if g[j]==j and {g[i],g[k]}=={i,k}]
   count['root_orbits']+=1;srcseen=set()
   for a,b,c in it.combinations_with_replacement(sites,3):
    if a==c or (a,b,c) in srcseen:continue
    for g in fixing:srcseen.add(tuple(sorted((g[a],g[b],g[c]))))
    value=0
    for l,m,o in {(a,b,c),(a,c,b),(b,c,a)}:
     if l==m:continue
     lm=pair[l][m]
     value+=piece(pair[i][j],lm,pair[k][o])+piece(pair[j][k],lm,pair[i][o])-piece(pair[i][k],lm,pair[j][o])
    count['polynomials']+=1;count['identical_zero']+=value==0
    if value<0 or value&H:
     bad+=1
     if first is None:first=(j,i,k,a,b,c)
    elif value:count['positive_monomials']+=((value+bump)&H).bit_count()
 assert bad==0,first
 if L==3:
  expected=(254,678187,463,101572855) if kind=='all' else (9,13883,11,2057659)
  assert tuple(count[k] for k in ('root_orbits','polynomials','identical_zero','positive_monomials'))==expected
 print(L,kind,'moments',len(ids),'orbits',len(Z),count,'bad',bad,'sec',time.monotonic()-t0,flush=True)
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2])
~~~
