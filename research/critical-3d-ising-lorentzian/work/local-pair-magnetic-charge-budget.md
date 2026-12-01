# 一枚短无色读数上非零根荷与已闭合四根的准确预算

取同一个非负软磁窗 $f$ 作四个外源，记单副本磁量为 $X=M(f)$、$v=EX^2$、$\Delta=3v^2-EX^4$，四旋转色乘积 $F=\prod_{i=1}^4Y_i(f)$。在实际振幅和四色焊边报告 $\mathcal G$ 后，以 $C_l$ 表 $F$ 的非负字符系数：它是四份真实软磁标签的卷积，$C_0=E_\chi F\ge0$，$E C_0=\Delta/4$。令 $B(z)=Y_1(z)Y_2(z)=Y_3(z)Y_4(z)$，它在负站等于 $\chi(t_1(z))$，其余为零。给两枚实际格点 $u,v'$（为区分方差，下列 $v'$ 为点）定义
$$
 E_{uv'}=\sigma_u\sigma_{v'},\quad g=G(u,v'),\quad
 a=G(X,u),\quad b=G(X,v'),\quad
 H=\operatorname{Cov}(X^2,E_{uv'}).
$$
则有限图中有
$$
 E[F B(u)B(v')]=
  \frac{\Delta g^2}{8}+\frac{g\,\partial_{J_{uv'}}\Delta}{16}
                 +\frac{H^2}{16}+\frac{a^2 b^2}{4}.                \tag{1}
$$
这里可在原图中临时加入强度从零出发的一根 $uv'$ 铁磁键，重复点时导数为零。$\partial_{J_{uv'}}\Delta\ge0$ 取原铁磁有号四阶的单调性。所有项均依真实磁矩给出。特别在两点距磁窗约 $R$ 时，最后一项一直为 $h^2$ 的正常数倍，包括真正最近邻和同点。[分离磁端的原四阶字符质量](four-color-charge.md) · [有号 Ursell 耦合单调性与勘误](https://arxiv.org/abs/2611.09151)

为证记 $X_i$ 是四个物理副本的同一磁量。真实定号给
$$
 16 F=-\sum_i X_i^4+2\sum_{i<j}X_i^2X_j^2-8X_1X_2X_3X_4 .
$$
$4B(u)B(v')$ 含 $E_1E_2+E_3E_4$ 以及两个取负号的全奇字；$E_i$ 是本副本的 $E_{uv'}$。全奇字只留 $-8X_1X_2X_3X_4$，合给 $a^2b^2/4$。对 $E_1E_2$，根的其余项用 $E[X^2 E_{uv'}]=vg+H$、$E[X^4 E_{uv'}]=(EX^4)g+H_4$，其中 $H_4=\operatorname{Cov}(X^4,E_{uv'})$。两份能量乘积求和后剩下 $\Delta g^2/8+g(6vH-H_4)/16+H^2/16$。磁键导数 $\partial\Delta=6vH-H_4$ 给 (1)。这一步没有对两份物理局部能量作独立近似。

用 $Z_{uv'}=\mathbf1_{P_u=P_{v'}=-,\ t_1(u)=t_1(v')}$ 表根总荷为零时可能读到的中性格对，并置
$$
 Y_{uv'}=\mathbf1_{P_u=P_{v'}=-,\ t_1(u)\ne t_1(v')}
                              C_{\,t_1(u)+t_1(v')}.
$$
在同一真实图上，$E_\chi[F B(u)B(v')]=Y_{uv'}+C_0 Z_{uv'}$，$E Z_{uv'}=g^2/2$。故
$$
        E Y_{uv'}+\operatorname{Cov}(C_0,Z_{uv'})
              =\frac{a^2 b^2}{4}
                +\frac{H^2+g\,\partial_{J_{uv'}}\Delta}{16}.       \tag{2}
$$
这把近距磁信号中由四根本早已闭合而产生的部分精确列出。比如在 $u=v'$，$Y$ 必为零，$\operatorname{Cov}(C_0,\mathbf1_{P_u=-})=a^4/4$ 正好支付全额；因此单独使用 (1) 的正常数信号会在格点重合时误判。

## 在实际磁源偏置下选择缩短的格对

在与外窗分离的宏观内部区域，用每站至多 $C/V$ 的平滑概率选 $u$，独立取 $v'$ 在三维格环 $r\le|v'-u|<2r$，$1\le r\le cR$；固定最近邻方向也可。上横线表示这份几何平均。取 $q(s)=s^{-p}\ell(s)$、$1<p<3/2$。有
$$
 \|\overline Z-E\overline Z\|_2\le C h q(r),\qquad
 E\overline Y\ge c h^2-C h q(r)\sqrt\Delta\,[1+\log_+(1/\Delta)] .
                                                                    \tag{3}
$$
确实 $\overline Z$ 是 $\overline{B(u)B(v')}$ 的同图公平字符条件均值。对于两个独立位置查询 $xy,zw$，同一两副本能量项的中心二访由 $C[g_{xy}g_{zw}\Gamma+\Gamma^2]$ 上盖，其中 $\Gamma=G(x,z)G(y,w)+G(x,w)G(y,z)$，来自 GKS 与 Lebowitz。全奇字的二访仅有四条跨腿，同样以 $C\Gamma^2$ 支付；不同且不匹配的物理副本奇偶项消失。将 $\Gamma$ 按格点求和，得 $C h^2$：四个位置的边际密度至多 $C/V$，两份查询独立，对两条腿用平方核与 Cauchy–Schwarz。$\Gamma^2$ 在中心距 $>8r$ 时按 $Cq(d)^4$ 求和；其余区域按两种配对分别以 $Cr^3q(r)^4/V$ 支付，正是[分裂磁腿的环内平方行和](nearby-triangle-charge-descent.md#同图全标签的均方误差)。由 $3-2p>0$，此项亦至多 $C h^2 q(r)^2$。证明首式。

对固定非负软 $f$，$Y_i(f)$ 的通常次 Gaussian 矩及 Hölder 给 $\|F\|_k\le C k^2$。条件 Jensen 因此使 $C_0$ 的上尾至多 $C e^{-c\sqrt t}$。用 $C_0\ge0$、$EC_0=\Delta/4$，在 $t=C'[1+\log_+(1/\Delta)]^2$ 截开二矩，得 $\|C_0\|_2\le C\sqrt\Delta[1+\log_+(1/\Delta)]$。对 (2) 中协方差使用首式，舍去两个非负项即为次式。这个估计只付一次原闭合四根的偏置。

若 $q(r)/h$ 小于相应误差的倒数，(3) 给具有非零原四磁总荷的一枚真正局部二色比较；它仍允许两枚端的二色标签同时平移同一个非零元素。更深的半径上，如果这一非零真根荷份额 $E\overline Y<c h^2$（把 $c$ 取为 (2) 确定主项的一半），则已闭合四根与同标签近对的实际协方差必须至少为 $c h^2$。把这项偏置对任意 $r=R^\gamma$ 或最近邻一律除去，仍缺相对估计。高尾上给定的两枚主类能否在同一近端格对实现，也不由此磁源总荷等式单独确定。
