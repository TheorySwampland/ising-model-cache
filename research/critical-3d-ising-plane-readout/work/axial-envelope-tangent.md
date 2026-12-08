# 在实际峰宽与谷宽夹住临界幂核

令 $q(k)=\langle\sigma_0\sigma_{ke_1}\rangle$、$R=e^y$，取入口的 $p_*=3/2$，固定原窗及[全宽镜像比较](record-scale-pairing.md)所给的足够大噪声。记 $d_R=3-E X_R^4$。有两枚分别由实际宽列取得的场切线 $z_{\rm p},z_{\rm v}$。令 $K_z(r)$ 为各自的正距离径向协方差，均再除以本身的 $K_z(1)>0$。它们同时在全部 $r>0$ 满足
\[
          K_{z_{\rm p}}(r)\ \le r^{-3/2}\ \le K_{z_{\rm v}}(r),\qquad
          K_{z_{\rm p}}(1)=K_{z_{\rm v}}(1)=1.                      \tag{1}
\]
容许两枚为同一个场。若固定噪声的增益没有正常数子列，则 $d_R\to0$，这两枚场也必均为高斯。峰宽可取原四阶缺口至少为 $c/\log R$ 且整面非线性残差有正常数下界。谷宽给相反方向的全距离核界。这里选择实际半径，不对切线分布取平均。

## 两列实际宽度的选择

为回避取整跳跃，取 $\log q(k)$ 在各正整数之间的分段线性插值 $\log Q(r)$。实际轴核相对误差在原半径趋于无穷时为 $o(1)$。确实 $\log q(k)$ 凸且非增，单步比有极限；若该极限小于一，$q$ 将指数衰减，与临界二点多项式下界矛盾。记
\[
 U(y)=e^{3y/2}Q(e^y),\quad g(y)=\log U(y),\quad
 B(y)=1+\int_0^y U(s)^2ds,\qquad y\ge0.
\]
[原格折叠及平面删键](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)给 $U(y)\to\infty$。同壳原反泡下界给 $U(y)^2/B(y)\le C d_{\lfloor e^y\rfloor}$，这里替换插值后的 $B$ 只改变一致常数，见[真实平方泡与单宽参照](bubble-clock-spectrum.md)。入口端点给 $q(r)\le r^{-3/2+o(1)}$，结合 $U(y)\to\infty$ 便有 $g(y)=o(y)$。在 $d_R\to0$ 分支，也可由 $(\log B)'\to0$ 及 $U^2\le C B$ 直接得到这一增长界。

给定 $0<\epsilon<1$，在 $[0,\infty)$ 取 $g(y)-\epsilon y$ 的任一最大点 $y_\epsilon$。因 $g=o(y)$ 最大点存在，又因 $g\to\infty$，当 $\epsilon\downarrow0$ 时它们必趋于无穷。对全部 $s\ge0$ 同时有
\[
 U(s)\le U(y_\epsilon)e^{\epsilon(s-y_\epsilon)}.
\]
取 $R=\lfloor e^{y_\epsilon}\rfloor$。在 $[0,y_\epsilon]$ 积分平方上盖得 $B(y_\epsilon)\le1+U(y_\epsilon)^2\min(y_\epsilon,1/(2\epsilon))$，故沿峰宽
\[
 d_R\ge c\max\{\epsilon,1/\log R\}.                                 \tag{2}
\]
对固定 $a>0$，最大点式还给 $U(y_\epsilon+\log a)/U(y_\epsilon)\le a^\epsilon$。轴核局部一致收敛传到同一场子极限，得 (1) 左式。平面删键排除真正的体接触项并迫使质量谱触及零；(1) 左式的远尾还排除了无质量极点。因而峰切线谱支撑多于一点。对固定正乘积窗，严格的[整面投影方差公式](aligned-scale.md)给峰宽上的整面残差有正下界，否则可取残差趋零的子列再抽上述切线，得到矛盾。式 (2) 同时转为所固定噪声的 $G_\eta(R)\gtrsim\max\{\epsilon,1/\log R\}^2$。

对下盖，取任意 $\epsilon_j\downarrow0$，再选 $Y_j\to\infty$ 使 $g(Y_j)\le\epsilon_jY_j/2$ 且 $\epsilon_jY_j\to\infty$。令 $y_j$ 为 $g(s)+\epsilon_j|s-Y_j|$ 的最小点。$g\to\infty$ 保证最小点存在；每个固定有界区间的函数值比在 $Y_j$ 处至少多 $\epsilon_j Y_j/2-O(1)$，故 $y_j\to\infty$。对全部 $s\ge0$ 有 $g(s)\ge g(y_j)-\epsilon_j|s-y_j|$，取子极限得 (1) 右式。

## 单个原场的轴向质量

记 $\rho_z$ 为径向 Yukawa 质量谱，$\pi_z(dm)=e^{-m}\rho_z(dm)/\int e^{-m}\rho_z(dm)$。有 $rK_z(r)=\int e^{-(r-1)m}\pi_z(dm)$。两切线在 $r=1$ 与 $r^{-1/2}$ 相切，由一、二阶导数分别得到
\[
 E_{\pi_{\rm p}}m=E_{\pi_{\rm v}}m=1/2,\qquad
 \operatorname{Var}_{\pi_{\rm p}}m\le 1/2\le\operatorname{Var}_{\pi_{\rm v}}m .      \tag{3}
\]
对所有正距离均有有限轴谱，所以在 $1$ 的邻域可由指数矩支配求导。峰宽还有显式低质量累计上盖：在 $r=1/t$ 用 $e^{-rm}\ge e^{-1}$ 于 $m\le t$，从 (1) 得
\[
       \rho_{\rm p}([0,t])\le e\sqrt t\int_0^\infty e^{-m}\rho_{\rm p}(dm)
                  \qquad(t>0).                                        \tag{4}
\]
若全部高斯场切线的原轴谱均违反 (1) 的某一侧，则对应的包络宽列有非高斯聚点，预定镜像在子列上便有正常数增益。此处 (1) 左右的宽可分别选择，均为原模型宽度。
