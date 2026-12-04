# 两道格镜下的键能与分离磁片的剪切响应

取三维最近邻单位耦合、精确临界、零场的无限自由 Ising 态。写 $p=0$、$q=ne_3$、$g(l)=G(0,\lfloor l\rfloor e_3)$，定义
$$
 \Phi_x=(\sigma_{x+e_1}+\sigma_{x-e_1}-\sigma_{x+e_2}-\sigma_{x-e_2})/2,
 \qquad D_x=\sigma_x\Phi_x,\qquad C_D(n)=\langle D_pD_q\rangle .
$$
已有上盖为 $C_D(n)\le C n^{-2}g(cn)^2$。同协方差的磁 Wick 配对至多为 $C n^{-4}g(n/2)^2$。下文在原格找出能承担差额的两种磁颜色，再用一档有限的真键剪切，检验这笔有号热权能否传到彼此分离的磁片。[中心无迹键能的原上盖 (2)](anisotropic-bond-channel.md)

## 双镜的正权分解

令 $V$ 为镜面 $x_1=x_2$、$x_1=-x_2$ 生成的四元群，在闭腔 $x_1\ge|x_2|$ 选轨道代表。以 $0,u,v,d=u+v$ 标字符，$u,v$ 各只对一道镜为奇。令 $S_i(x)=\tfrac14\sum_{g'\in V}(-1)^{i(g')}\sigma_{g'x}$、$r_i=|S_i|$。对四站轨道，原四旋乘积为正时恰有一色幅度为一，为负时四色幅度均为 $1/2$，其符号乘积为负。对 $d$ 色统一翻号后，四色轨道的符号乘积恒为正。二站与一站轨道均只激活一色，中轴上为 $0$ 色。

有限双镜对称自由盒中，每个边轨道的两端可取同腔代表。若轨道含 $m$ 枚原键，其能量为 $m\sum_iS_i(x)S_i(y)$。给定振幅，各色是正耦合 $j=\beta_c m r_i(x)r_i(y)$。在同色同号端间以 $1-e^{-2j}$ 开键。给每枚单色分量一个二元基向量，在每个四色轨道 $w$ 上加关系 $e_0(w)+e_u(w)+e_v(w)+e_d(w)=0$。以 $\lambda_i(x)$ 记分量在该商空间中的像。给定振幅和开边，可行符号均匀分布于商空间的所有二元线性泛函，因此符号乘积的均值是其总字符为零的指标。以下式子先在有限盒证明，再作自由耗尽。[字符与开边分量](../../critical-3d-ising-lorentzian/work/four-color-charge.md)

置 $a=p+e_1,b=q+e_1$，$s=\lambda_0(p)+\lambda_0(q)$、$t'=\lambda_d(a)+\lambda_d(b)$。不活跃的端点按零振幅计。由 $D_p=2\sigma_p S_d(a)$ 得
$$
 C_D(n)=4E[r_d(a)r_d(b)\mathbf1_{s=t'}],\qquad
 4E[r_d(a)r_d(b)\mathbf1_{s=t'=0}]
      \le\langle\Phi_p\Phi_q\rangle\le C n^{-4}g(n/2).             \tag{1}
$$
第一处上盖只保留 $t'=0$。末式用原单磁正转移的横动量 $k$ 和能量 $H$。两端乘子为 $|\cos k_1-\cos k_2|^2\le C|k|^4$，格点谱锥 $|k|\le C H$ 使半程时间足以支付 $n^{-4}$。轴上另外两项 Wick 配对均由反射消去。[原磁动量谱锥 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md)

在 $s=t'\ne0$ 的正事件，必有非空偶数枚四色轨道 $W$ 和四组真开边 $P_i$，使
$$
 \partial P_0=\{p,q\}\triangle W,\qquad
 \partial P_d=\{a,b\}\triangle W,\qquad \partial P_u=\partial P_v=W. \tag{2}
$$
选出表示字符关系的四色站后，各单色分量中的剩余端点数为偶，可在该分量中配通。$W$ 为空会使两对分别可解。每个中间时间截面的奇穿越颜色因而是 $0,d$ 或 $u,v$，改变色对的层含奇数枚所选四色轨道。在平方边际，(1) 的 $s=t'=0$ 项至多为 $n^{-11/2+o(1)}$。

这两种传输可在完整原格以固定局部费用换端。写 $A_{2,x}=\sigma_{x+e_1}\sigma_{x-e_1}-\sigma_{x+e_2}\sigma_{x-e_2}$。精确有 $A_{2,p}=8S_0(a)S_d(a)=-8S_u(a)S_v(a)$，且对 $n\ge3$，
$$
            c\langle A_{2,p}A_{2,q}\rangle\le C_D(n)
                                 \le C\langle A_{2,p}A_{2,q}\rangle . \tag{3}
$$
在 (1) 的有权报告中将 $a,b$ 改为四色型，保留原开边，在 $pa,qb$ 各开 $0$ 色，新增的其它色边置闭。旧字符等式仍成立，$\lambda_0(p)=\lambda_0(a)$，故 $A_2$ 的端点也可解。反向从 $A_2$ 报告只须开同样的两条 $0$ 色边。权重中每枚活跃边给 $e^{-j}$，开时再乘 $e^{2j}-1$，符号求和给 $2^{\dim}$。每端改动固定个站、边和关系，正 $j$ 介于 $\beta_c/4$ 与 $4\beta_c$ 之间，逆像数有统一上界。

## 四条角链的删域检验

在 $x_3=0,n$ 各保留完整 $3\times3$ 平面方格，四个对应角以四根各长 $n$ 的纵向最近邻链连接。取任一相同的 $\beta>0$。两端中心仍为 $p,q$，但在这张对称删域上
$$
            G(\Phi_p,\Phi_q)=0,\qquad C_D(n)\asymp_\beta(\tanh\beta)^{2n}>0 . \tag{4}
$$
事实上给定每端四角，若任一对相反角取同号，交换该对的镜面固定角字、翻转 $\Phi$。若两对角均反号，双镜合成在四角等于整体翻号，而 $\Phi$ 对前者偶、对后者奇。故每个角字下 $\Phi$ 的条件均值都为零。

东两角正、西两角负的角字记为 $c_*$。再固定中心为正，东、西、北、南边中点的条件均值依次为 $\tanh(3\beta),-\tanh\beta,\tanh\beta,\tanh\beta$。中心为负给相同的 $D$ 条件均值 $f=[\tanh(3\beta)-3\tanh\beta]/2\ne0$。令 $Z(c)$ 为固定四角的一端配分，$A,A'$ 与 $B,B'$ 为两对相反角，各取东角在前。两种换角对称给 $Z(c)E[D\mid c]=Z(c_*)f(c_A-c_{A'})(c_B-c_{B'})/4$。四条独立链使这个二次角函数每步乘 $(\tanh\beta)^2$，两端归一分母夹在正的 $\beta$ 常数之间，得到 (4)。这包括按 $\beta_c$ 给保留键赋权的情形。因而任意对称删域中的双奇单磁腿可以耗尽，仍留下两枚单奇角口承载的热传播。完整临界格上这笔联合权须由 (2) 或 (3) 另行估计。

## 单档有限剪切的分离磁片

取半宽 $\lfloor c_0R\rfloor$、居中的第零层方片 $S_R$，固定 $0<c_0<1/8$ 并使之位于体窗的平台内。置 $V_R=\operatorname{Var}(\sum_{S_R}\sigma)$、$X=V_R^{-1/2}\sum_{S_R}\sigma$、$v_R=V_R/|S_R|^2$ 和 $d_{\Pi,R}=-\kappa_4(X)$。对 $j=1,2$ 取
$$
 Y_j=(\tau_{jRe_1}+\tau_{-jRe_1}-\tau_{jRe_2}-\tau_{-jRe_2})X,
                         \qquad Q_j=XY_j .                            \tag{5}
$$
每枚外磁片均与中央磁片分离。$X$ 在四轨道展开中是 $0$ 色的非负和，$Y_j$ 是东翼上 $d$ 色的非负和。因此 $\langle D_p\tau_{ne_3}Q_j\rangle\ge0$，它按正权读取近端 $0+d$ 商类与远端两个相隔 $jR$ 的磁片所携商类相等。活跃时这个类因一道横镜将乘积翻号而非零。

固定 $0<t<2\beta_c$，在原点加 $tD_p$，仅将四枚最近邻键分别改为 $\beta_c\pm t/2$。定义这个实应变后的两点读数和两星配分比
$$
 U_j=\langle\tau_{ne_3}Q_j\rangle_{+tD_p},\qquad Z_1=\langle e^{tD_p}\rangle,
 \qquad \Delta_t(n)=\frac{\langle e^{tD_p+tD_q}\rangle-\langle e^{tD_p-tD_q}\rangle}{2Z_1^2}.
$$
令 $T_t=\sinh(tD_p)$。换轴及平移给 $Z_1 U_j=\langle T_t\tau_{ne_3}Q_j\rangle$、$Z_1^2\Delta_t=\langle T_t\tau_{ne_3}T_t\rangle$。在 (1) 的正图中每个 $T_t$ 和 $D_p$ 的字符相同，仅将端权乘 $\sinh(2tr)/(2r)$，$r=1/2$ 或 $1$。故 $U_j\ge0$ 且
$$
 (\sinh t)^2 C_D(n)\le Z_1^2\Delta_t(n)\le [\sinh(2t)/2]^2 C_D(n). \tag{6}
$$
全部整数 $n\ge4R$ 上，有有限半径的原磁四阶检验
$$
 \frac{U_1^2}{\Delta_t(n)}\le C(R/n)^4[g(n/2)/v_R]^2+16d_{\Pi,R},\qquad
 \frac{(U_2-4U_1)^2}{\Delta_t(n)}\le C(R/n)^8[g(n/2)/v_R]^2+400d_{\Pi,R}. \tag{7}
$$
若 $\Delta_t=0$，两个分子均为零，约定比值为零。为证取 $Y=Y_1$ 或 $Y_2-4Y_1$，中途反射将对应比值上盖于 $\langle XY\,\tau_{ne_3}(XY)\rangle$。换轴使 Wick 配对只留 $\langle X\tau_{ne_3}X\rangle\langle Y\tau_{ne_3}Y\rangle$。$Y_j$ 的磁乘子 $M_j=2[\cos(jRk_1)-\cos(jRk_2)]$ 满足 $|M_1|\le C R^2|k|^2$、$|M_2-4M_1|\le C R^4|k|^4$。用一半时间支付乘子平方，其余片磁腿各由 MMS 上盖为 $g(n/2)/v_R$。每个连通项都含四枚平移的单位方差正片，四槽 Hölder 给其绝对值至多 $d_{\Pi,R}$，两种平移系数的绝对和平方给 $16,400$。[原四磁槽的 Hölder 界 (3)](../../critical-3d-ising-lorentzian/work/first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

例如 $g(l)\asymp l^{-3/2}[\log(2+l)]^a$、$a>0$ 时，$v_R\asymp R^{-3}\sum_{Q_R}G$，全部大半径有 $d_R\ge c d_{\Pi,R}^7$。置 $n=LR$，先固定任意整数 $L\ge4$ 再令 $R\to\infty$。全高斯要求 (7) 的两个比值上极限分别至多为 $C L^{-7}$ 和 $C L^{-11}$，常数与 $L$ 无关。若对任意大的固定 $L$ 都能在一列 $R\to\infty$ 上测到 $U_1^2/\Delta_t\ge cL^{-7}$、$|U_2/U_1-4|\ge\eta$，其中 $c,\eta>0$ 固定，选择一个充分大的 $L$ 即使 (7) 给同列 $d_R\ge c_L>0$。这读出的都是有限档剪切后的普通磁二点和实配分比。原完整格能否把局部 $C_D$ 所携的权重按此强度送往两枚分离磁片，仍待证明。[尖格层四阶回到体窗 (1)](magnetic-plane-isotherm.md#尖格层的四阶怎样送回体窗) · [原场的非高斯子列](bubble-four-point-bound.md)
