# 横向分离的镜像体窗可以读到整面残差

取[端点选宽稿的 (1)–(4)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/magnetic-plane-residual.md)中的固定正窗 $h(x_\parallel)\psi(x_3)$，其中 $\operatorname{supp}\psi\subset[c,C]\subset(0,\infty)$。以下用该窗自身标准差归一，$E X_R^2=1$。在原宽 $R$ 上记 $M_R=E[X_R\mid\sigma_\Pi]$、$r_R=M_R-P_\Pi X_R$，其中 $P_\Pi$ 投影到整面单站自旋的闭线性张成。只取该稿给出的曲率见证列，因而 $\|r_R\|_2^2\ge\delta>0$（略去有限项）。对 $z\in\mathbb R^2$ 令 $j_R(z)$ 为 $Rz$ 的逐坐标最近整数，$Y_R(z)=\theta\tau_{j_R(z)}X_R$ 是普通负半空间体磁窗。给定 $\eta>0$，读 $Z_R(z)=Y_R(z)+\eta N$，$N$ 为独立标准正态。

对任意预先指定的非空有界开集 $U\subset\mathbb R^2$，都有
$$
 \liminf_R\sup_{z\in U}|E[r_R Z_R(z)]|>0. \tag{1}
$$
因而可在同一见证列的子列上固定一个 $z\in U$，使这一次仪器读数对**整面残差**的最佳线性预测解释正常数方差，即 $|E[r_R Z_R(z)]|^2/(1+\eta^2)\ge c_U>0$。还可以预先固定 $U$ 中的有限个位移，使每个充分晚的见证宽至少有一只仪器达到同一个正下界。$U$ 可以只含与原窗水平支撑分离的位移。远处协方差的符号由实际切线决定。

**证明。** 条件平均与最佳线性投影均与切向平移对易。由反射及 $r_R\perp\operatorname{ran}P_\Pi$，在每个整数位移 $j=j_R(z)$ 精确有
$$
 E[r_R Z_R(z)]=\langle r_R,\tau_j r_R\rangle,qquad
 E[X_R\theta\tau_j X_R]=\langle M_R,\tau_j M_R\rangle .
$$
两个自相关的切向谱测度分别记为 $\nu_R,\mu_R$，频率取物理变量 $k\in[-\pi R,\pi R]^2$。正交分解 $M_R=r_R+P_\Pi X_R$ 在全部平移下仍正交，故 $0\le\nu_R\le\mu_R$。又 $\|R(\tau_{e_i}-1)X_R\|_2\le C_h$，因为横向权差乘 $R$ 后由固定光滑正包络上盖，用原正窗的同尺度方差比较。条件期望收缩给 $\int4R^2\sin^2(k_i/(2R))d\mu_R\le C_h^2$，从而两测度均有一致二阶矩，不会向格频率边缘逸出。

对任一子列再取两测度及原磁协方差均收敛的子列。极限满足 $0\le\nu\le\mu$、$\nu(\mathbb R^2)\ge\delta$。原镜像窗具有正法向缓冲，选宽稿的 Stieltjes 质量表示给出以下测度，式中吸收了共同的正归一因子
$$
 d\mu(k)=|\widehat h(k)|^2\!\int\omega(E)^2\frac{\rho(dm)}{2E}\,d^2 k,
 \quad E=\sqrt{|k|^2+m},\quad \omega(E)=\int\psi(t)e^{-tE}dt .
$$
接触项因支撑分离消失。此识别也可先对每个固定平移取普通镜像协方差的极限，再由 Fourier 变换唯一性得到。对 $0<b<2c$ 把两窗各向面移 $b/2$，其有限反射范数将上式积分中的 $\omega(E)^2$ 换成 $e^{bE}\omega(E)^2$。故 $\int e^{b|k|}d\nu\le\int e^{b|k|}d\mu<\infty$。于是 $D(z)=\int e^{ik\cdot z}d\nu(k)$ 实解析，且 $D(0)\ge\delta$。若 (1) 失效，沿失败列作上述抽取。取整造成的 Fourier 相位误差由一致一阶矩控制，故 $D=0$ 于 $U$，与实解析唯一性矛盾。在任一已抽取的谱子列上，选 $U$ 中一个 $D(z)\ne0$ 的固定点即可。为得到有限组仪器，在 $U$ 中取一个闭包仍含于 $U$ 的开球，对此球使用 (1)。一致一阶谱矩使读数协方差对位移的增量至多为 $C(|z-z'|+R^{-1})$。取足够细的固定有限网即可保留一半下界。此时把位移取整的格窗换成固定光滑位移的采样只有 $O(R^{-1})$ 的均方根误差。

式 (1) 的预测对象是 $r_R$。单元所需的对象是 $X_R$，且还要扣去 $|E[X_R Y_R(z)]|^2/(1+\eta^2)$。高斯体场的线性回归本身也能携带上述残差相关。横向传播给出了可放置仪器的位置，超过这个两点基准的预测方差仍须从原模型的高阶响应取得。
