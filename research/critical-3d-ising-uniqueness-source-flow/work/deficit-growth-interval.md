# 四阶缺口在两个实半径之间的累计代价

设 $d_r=3-E X_{1/r}(\psi)^4$。对全部 $S\ge R\ge R_0$，可以在同一对半径上同时估计
$$
 c\exp\!\left(c\int_R^S d_r^{\,2/3}\frac{dr}{r}\right)
 \ \le\ \frac{\chi_S}{\chi_R}\
 \le C_\delta(S/R)^2\exp\!\left[-c_\delta
         \int_R^S {\bf1}_{d_r\ge\delta}\frac{dr}{r}\right],            \tag{1}
$$
其中 $\delta>0$ 任意固定。这里不采用反泡四点下界。两个方向分别使用白噪声及库仑端点的原格比较。由[两枚分离源的格键下界](linear-two-source.md)，左侧可把 $d_r$ 替换为在一个固定小 $h$ 处的 $h^{-2}\|J_r(hF)-J_r(hF/2)\|_{L^2(\Omega)}$，只变常数，右侧指标的阈值相应调整。故同一个原弱磁源实验在整段上的累计信号，限制磁化率在该段实际能增长多少。

令 $H(r)=\sum_zG(z)e^{-|z|^2/r^2}$，$u(r)=H(r)^{-1}\sum_z |z/r|^2 G(z)e^{-|z|^2/r^2}$。实际热窗满足 $H(r)\asymp\chi_r$、$\partial_{\log r}\log H(r)=2u(r)$。相邻单元的[白噪声端点误差](../../critical-3d-ising-uniqueness-scale-path/work/white-endpoint.md)在固定参考窗上给真实四阶缺口 $d_r\le C(\sqrt{u(r)}+r^{-1})^3$。该稿用 $r^3H(r)$ 作方差规范，改为实际 $b_r$ 只需两侧统一的因子。将 $d_r^{2/3}\le C(u(r)+r^{-2})$ 积分，$r^{-2}$ 的积分一致有界，即得 (1) 左侧。

另一端取轴谱的 Stieltjes 函数 $S_0(u)$，$\mathcal H(r)=S_0(r^{-2})\asymp\chi_r$。有限 $r$ 导数公式精确为
$$
 \partial_{\log r}\log\mathcal H(r)=
 2\int(1+m^2)^{-1}\,dP_r(m)=\alpha(r),\quad 0\le\alpha(r)\le2 ,
$$
其中 $P_r$ 是原轴概率在 $m=r\sqrt y$ 上的推前，常项在无穷取被积函数零。如果有 $r_i\to\infty$ 且 $\alpha(r_i)\to2$，则 $P_{r_i}\Rightarrow\delta_0$。由[径向协方差与单质量刚性](relative-momentum-profile.md)，任何同列实际切线都是定标的库仑高斯场，故 $d_{r_i}\to0$。给定 $\delta>0$，在全部充分晚的 $d_r\ge\delta$ 半径上遂有 $2-\alpha(r)\ge c_\delta>0$。对任意两实半径积分，有限初段计入常数，即得右界。对一个固定的 $\delta$，源测区可以任意预先选定。

例如在一列区间 $[R_i,S_i]$ 上若 $\log(S_i/R_i)\to\infty$ 且 $\log(\chi_{S_i}/\chi_{R_i})/\log(S_i/R_i)\to2$，则每个固定正阈值的缺口占比趋零。在增长率趋零的区间上，同样还有实际缺口的 $2/3$ 次平均趋零。在这两种情形，用普通的对数时间均匀抽半径时，原场的任意抽样极限都集中在高斯切线上。更具体，在第二种情形 $u(r)$ 的平均趋零，二点趋白噪声；在第一种情形 $2-\alpha(r)$ 的平均趋零，二点趋库仑。因此两种情形分别以概率选中单一的完整高斯端点。对数抽样上的陈述并不能控制零密度的真实半径。反过来，若某段中至少 $\eta$ 比例有 $d_r\ge\delta$，则其增长比夹在 $c(S/R)^{c\eta\delta^{2/3}}$ 与 $C_\delta(S/R)^{2-c_\delta\eta}$ 之间。这些结论允许其余时段有不同的二点和高阶响应。
