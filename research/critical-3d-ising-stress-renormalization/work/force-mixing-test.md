# 守恒奇流要求一个真实的磁三槽反射混合下界

沿[维一平移余量](endpoint-force-flow.md)的任一端点积聚律，设 $\langle E_i(x)E_j(0)\rangle=c I_{ij}(x)/|x|^4$。在此律的原磁子列上记每腿单位为 $u_R=\sqrt{V_R}/R^3$，$G$ 为未归一的原格二点。以下给出 $c>0$ 对真实六磁点的必要条件。测试减掉了局部磁偶极，其效应对于这一级精度是必要的。

取格点真反射 $\Theta:x_3\mapsto-x_3$，在 $x=x_R=(0,0,\lfloor R/2\rfloor)$ 置根，用穿根镜 $S:x_1\mapsto-x_1$ 取沿面的奇分量。写 $(H,L)_\Theta=\langle (\Theta H)L\rangle$。固定 $\rho\ll1$，令 $s=\rho^{1+\eta}$。$A=\{x,a,b\}$ 遍历球平移壳上的格点三槽，$(a+b)/2$ 的根距在 $[c_0\rho R,C_0\rho R]$，$|a-b|$ 在 $[c_N sR,C_NsR]$。此处 $N$ 为固定滤波阶。置
$$
 U_A=(\sigma_A-\sigma_{SA})/2,\qquad
 d=\sigma_{x+\lfloor\rho R\rfloor e_1}-\sigma_{x-\lfloor\rho R\rfloor e_1},
 \qquad w_A=\sum_{i<j\in A}G(i,j).
$$
在正半空间定义归一化 Schur 余量
$$
 D_R(A)=\frac{(U_A,U_A)_\Theta-(U_A,d)_\Theta^2/(d,d)_\Theta}
                    {G(x,\Theta x)w_A^2}\ \ge 0.                         \tag{1}
$$
只涉及原态的六、四、二磁点。固定几何后，$G(x,\Theta x)/u_R^2\to C_\sigma$，而 $(d,d)_\Theta/u_R^2\to 2C_\sigma[1-(1+4\rho^2)^{-1}]>0$。在三槽上 $w_A/u_R^2\asymp_N s^{-2}$，常数对缩小的 $\rho$ 一致，此处先逐个固定阶段取原格极限。真实的 $\langle\sigma_A\sigma_{\Theta x}\rangle$ 亦与 $w_A G(x,\Theta x)$ 同阶，由 GKS 下界及四点 Wick 上界得出。固定 $\rho$ 的所有极限均沿实现该端点律的同一子列。格点取整保留两张实际镜面。

对每个足够小的固定 $\eta>0$ 可取固定 $N=N(\eta)$，使所有充分小的 $\rho$ 均有
$$
        \liminf_{R\to\infty}\ \sup_A D_R(A)
                   \ \ge b_N c\, s^6/\rho^4=b_N c\,\rho^{2+6\eta}.       \tag{2}
$$
这里 $b_N>0$ 不依赖 $\rho$。特别地，非零守恒端要求对每个 $\epsilon>0$ 可见 $\gtrsim_\epsilon\rho^{2+\epsilon}$ 的真实三槽余量。反向地，若沿一个小尺度端点有某个 $\tau>0$ 使式 (1) 的上极限在这些壳中一致为 $O_N(\rho^{2+\tau})$，其中可选一个足够小的 $\eta<\tau/6$ 和对应的足够高固定 $N$，则 $c=0$，原子列得全阶 Ward。只在大尺度端点测得同一条件时，结论是该端点的 Ward。

取 [双根同阶逼近](rooted-fk-charge.md)中 $Q^t_{P_1}\Phi$ 的平滑球力。它在 $S$ 下为奇。每个固定阶段可把格点近似反对称化成
$$
 F_R=\sum_A \alpha_A u_R^{-3} U_A, \qquad
                  \sum_A|\alpha_A|\le C_N\rho^2s^{-1}.
$$
两磁分裂对均值扣除乘根 $\sigma_x$ 的一磁项在此反对称化时恰消失。取反对称化只用原格穿根镜及极限球力的真实奇性。上界由球面积和 $s^{2\Delta-3}$ 得到。固定阶段的球力保持全部角权和径向滤波系数。令 $P_d$ 为真实平面内积下在 $d$ 上的正交投影。沿面 $E_1$ 的反射范数平方为 $c$，且与每个单磁探针及 $\partial_1\Phi$ 正交。所以 $Q^t_{P_1}\Phi=E_1-\partial_1\Phi$ 在该投影以外的范数至少为 $\sqrt c$。具体可将连续 $E_1$ 用作单位测试，在固定几何先取 Schur 公式的原格极限，再用双根相邻壳误差。测试 $d/(u_R\rho)$ 的范数一致有界，由上面的显式二点即得。故对 $c>0$ 及所有充分小 $\rho$，$\liminf_R\|(1-P_d)F_R\|_\Theta\ge\sqrt c/2$。相邻壳估计的剩余幂为 $C_N\rho^{-p}(s/\rho)^{\alpha N-p}$，故可按 $\eta$ 选一次固定 $N$。没有令格点模板固定而使外点先走至无限远。

由 (1) 及平面范数三角不等式，
$$
 \|(1-P_d)F_R\|_\Theta\le
 \frac{\sqrt{G(x,\Theta x)}}{u_R}
 \sum_A |\alpha_A|\,\frac{w_A}{u_R^2}\sqrt{D_R(A)}
 \ \le (C_N+o_R(1))\rho^2s^{-3}\sup_A\sqrt{D_R(A)} .
$$
合并两式即得 (2)。在第一步对加权和用 Cauchy，不取上确界，也得 $|\alpha_A|w_A$ 加权平均的同阶必要下界。可选择具正宽度的平滑分裂角窗，或先取球壳有限求积而后精化；固定缓冲阶段的磁核与二点上界都在相应紧集上一致。

减偶极避免把已有的磁导数误认作新流。在连续二点的反射范数中，对 $|z|\le C\rho$，$[\Phi(x+z)-\Phi(S(x+z))]/2=z_1\partial_1\Phi(x)+O(\rho^2)$，同时 $d/(2\rho u_R)$ 的连续极限为 $\partial_1\Phi(x)+O(\rho^2)$。两式只须在正间距的显式二点上作 Taylor 展开。减投影后这种单磁位移平方至多 $O(\rho^4)$，故不自发给出 (2) 在小 $\eta$ 时要求的二次级见证。

[原格奇块混合](odd-block-mixing.md)对固定局部奇多项式 $U,L$ 给远分离的 $\langle U L_y\rangle/G(y)\to c(U)c(L)$。穿根镜保持 IIC 磁系数，故固定三槽的 $c(U_A)=0$，固定模板在 (1) 的归一化余量确实趋零。式 (2) 的模板直径却为 $\rho R$，内部两磁距离也为 $sR$；固定模板结论没有给出这两个比例下的收敛阶。为原格混合付清一个超过二次的投影余量界，便足以排除相应端点。当前固定模板定理以及单根荷的消失均未给出该界。
