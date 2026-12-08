# 正场压差强迫一段低质量转移谱承载磁化率

沿[均匀磁压的有界联合记录](pressure-escape.md)，在本稿的二分结论中设 $p'(0+)=\widehat p'(0+)$。固定 $h>0$，$H=hb_r$，记 $s_r=r^3b_r^2$、$\chi_r=\sum_{|z|_\infty\le r} C_0(z)$。下列估计始终测原无限均匀 $H$ 态。

在[弱化单面的几何](field-length.md)记该面一枚竖键 $e$ 的磁场能量增量为 $\delta_e(s,H)=\langle\sigma_x\sigma_y\rangle_{s,H}-\langle\sigma_x\sigma_y\rangle_{s,0}$。其真表面自由能增量为
$$
 \tau(H):=\int_0^{\beta_c}\delta_e(s,H)ds
     =\lim_{n\to\infty}\frac n3\big[P(H)-P_n^{\rm f}(H)\big],\qquad
 \frac{H^2}{6}\sum_z |z|_1 C_H(z)\le\tau(H)\le T(H).                \tag{1}
$$
在严格压差分支，每个正 $h$ 都满足 $r_i^2\tau(hb_{r_i})\to\infty$。即使从端点磁化乘积中扣除磁场造成的局部截断协方差损失，单面真能量仍需出现这一发散。

为证 (1)，在周期胞网中取距其它被切平面至少 $D$ 的一枚典型面键。它周围半宽 $D$ 的格图只含本张弱面；网格自由态的各两点分别夹在此有限弱面自由盒与无限单弱面图之间，由扩大自由图和恢复键的 GKS 单调性。于两个磁场分别取此界，先 $n\to\infty$，再用包含该键的弱面自由盒耗尽单弱面图。与另一张弱面距离 $<D$ 的面键比例为 $O(D/n)$。故前稿 (3) 中的 $e_n(s,H)$ 逐 $s$ 趋于 $\delta_e(s,H)$，有界支配给极限公式。前稿 (2) 左端乘 $n$ 后用 Fatou 得所述空间矩，$\tau\le T$ 仍由 GHS。严格压差且尖点相同时，前引磁化率判据 (4) 给 $s_r\sum_{|z|_\infty>Ar}C_H(z)$ 的下极限在每个足够大的固定 $A$ 均至少 $c_h>0$。于是 $\liminf_i r_i^2\tau(hb_{r_i})\ge c_h h^2 A/6$，再送 $A\to\infty$。

## 轴向磁化率的精确谱权

对每个真实 $H>0$，写 $a_H(n)=\sum_{z_2,z_3}C_H(n,z_2,z_3)$。存在正有限测度 $\mu_H(d\lambda)$，$0<\lambda\le\infty$，使
$$
 \begin{split}
 \mu_H((0,\infty])&=\chi(H)=P''(H),\\
 \widehat C_H(k e_1)
 &=\int \frac{4\sinh^2(\lambda/2)}
              {4\sinh^2(\lambda/2)+4\sin^2(k/2)}\,d\mu_H,\\
 2\sum_{j\ge n}a_H(j)
 &=\int \frac{2 e^{-n\lambda}}{1+e^{-\lambda}}\,d\mu_H\qquad(n\ge1),\\
 \sum_z |z_1| C_H(z)&=\int \frac{d\mu_H}{\sinh\lambda}
                         \le 2\tau(H)/H^2 .                         \tag{2}
 \end{split}
$$
无限质量按连续极限取值。这是按每个转移模对**总磁化率**的贡献加权的测度。构造时，在一枚横向方窗取中心化层磁化和并除以面积平方根。沿轴向的层相关为一份正测度的 $e^{-|n|\lambda}$ 矩。具体可先在沿轴无限、横向有限自由截面的柱上，用对称转移矩阵：相邻层间的矩阵是 $\bigl(e^{\beta_c ab}\bigr)_{a,b=\pm1}$ 的张量积，两侧乘包含层内键与恒场的正对角矩阵，故除以首本征值后的谱在 $[0,1]$。扣均值去掉首态。固定横窗先穷尽柱截面到正场全空间；再扩大横窗，以可和的 $C_H$ 及重叠三角权得到 $a_H(n)$。各步有限测度在 $[0,1]$ 可弱抽取，因总质量为层窗方差、后一极限不大于 $\chi(H)$。最后的矩测度记作 $\nu_H(d\lambda)$（谱坐标 $e^{-\lambda}$）。由正项求和，$\sum_n a_H(n)<\infty$ 排除零质量，并给 $d\mu_H=\coth(\lambda/2)d\nu_H$。求几何级数、对其求一次矩分别得 (2)；末式用立方对称及 (1)。

若 $g=\widehat p-p$ 严格为正，则存在 $d_h,c_h>0$，使对每个固定 $\epsilon>0$ 和一切充分晚 $i$ 有
$$
 s_{r_i}\,\mu_{hb_{r_i}}\big([c_h/\chi_{r_i},\ \epsilon/r_i]\big)\ge d_h.           \tag{3}
$$
这比证明存在一枚小质量模多出对其总响应的正下界。事实上 $s_r\chi(H)=K_r''(h)$ 一致有界。由前述空间逃逸及立方对称，第一个坐标超出 $Ar$ 的归一质量至少有全部盒外质量的三分之一。取固定 $A$ 足够大，使 $2e^{-A\epsilon}s_r\chi(H)$ 小于这一共同下界的一半。用 (2) 中尾和公式即得 $\lambda\le\epsilon/r$ 中有固定量，与 $\epsilon$ 无关。另一方面 (1)–(2) 给
$$
 s_r\int (\sinh\lambda)^{-1}d\mu_H
 \le 2r^3\tau(H)/h^2\le C_h\chi_r ,
$$
末步用有界原磁压及[单面磁化上盖](field-length.md)。所以 $\lambda<c_h/\chi_r$ 的归一质量至多 $C'_h c_h$，取足够小即得 (3)。更精确地下端可取 $c'_h/[r^3\tau(H)]$；严格压差下该分母趋于无穷，由 (1) 的发散结论可知。

## 两个非零动量的判别

在同一批带场原格上，取 $k_-(r)=1/(\chi_r\log(2+r))$，$k_+(r,A)=1/(Ar)$。共同尖点下，$g=0$ 当且仅当在某个 $h>0$ 有
$$
 \lim_{A\to\infty}\liminf_i s_{r_i}
 \big[\widehat C_{h b_{r_i}}(k_-(r_i)e_1)
       -\widehat C_{h b_{r_i}}(k_+(r_i,A)e_1)\big]=0.               \tag{4}
$$
在匹配分支内层亦可取上极限，所有正 $h$ 均可。由 $|1-\cos t|\le |t|$ 和 (2)，低动量那项与 $s_r\chi(H)$ 相差 $O_h(1/\log r)$。若匹配，正场磁化率在物理空间紧，将 $|1-\cos(z_1/(Ar))|$ 于固定球及球外分开估计，即得 (4)。若有严格压差，在 (3) 取 $\epsilon=1/(2A)$，其中每份质量在 $k_+$ 处丢失的比例由 (2) 的乘子给出，至少为固定正常数（对每个 $A\ge1$ 及其充分晚的 $i$）。于是 (4) 的双极限严格为正。这里各实际动量都非零；$\chi_r$ 是零场固定半径磁化率而非带场全空间磁化率。模型究竟在哪个分支仍待选择。
