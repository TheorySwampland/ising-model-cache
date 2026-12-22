# 短时间面对角剪切的反射界

令 $u$ 为每邻点复制率一的微观时间，$p_u$ 为单祖先热核，$b=\sqrt{1+u}$，$U_R=\chi_R/A_R$。取 $i\ne j$，$c_0=(e_i+e_j)/2$。沿用[面对角剪切的精确消元](plaquette-shear.md)，记 $\mathcal F=\prod_{s=1}^n X_0(f_s)$，允许光滑磁源重叠。以任意固定 $h\in C_c^\infty$ 测试剪切，得到
$$
 \left|\sum_x h((x+c_0)/R)
 \operatorname{Cov}\!\left(\eta_u(x)\eta_u(x+e_i+e_j)
       -\eta_u(x+e_i)\eta_u(x+e_j),\mathcal F\right)\right|
 \le C_{h,\boldsymbol f}\frac{\chi_R}{R b},\qquad 1\le b\le R.       \tag{1}
$$
应变在格面中心取样。在固定 Coulomb 归一化下，只要 $b\gg\chi_R/R$，此响应趋零。不带反射的界为 $C\chi_R/b^2$。若 $\chi_R=o(R^2)$，则 $(\chi_R/R)^2\ll u\ll\chi_R$ 是保留单副本磁矩、而该剪切已经丢失非零接触的一段时间。这里的式 (1) 测试原磁腿；同时测试终端磁腿时需沿用已证明的分离回传或副本条件。

## 真实核的绝对矩

令 $M=p_u*\sigma$，$\nabla_i^+M_x=M_{x+e_i}-M_x$。逐初值条件消元后的局部剪切等于
$$
 M_x\nabla_i^+\nabla_j^+M_x-(\nabla_i^+M_x)(\nabla_j^+M_x).
$$
记 $c(r,s)=c(s,r)$ 为这个二次式在 $\sigma_{x+r}\sigma_{x+s}$ 上对称化的系数；它也等于原两条热平滑对角线之差的对称化系数。对 $k=0,1,2$，
$$
 \sum_{r,s}(1+|r|+|s|)^k |c(r,s)|\le C_k b^{k-2}.                  \tag{2}
$$
热核按坐标因子化。单坐标核非负、关于零对称，在非负半轴单调（例如非负半轴上的相邻质量差满足保正的离散热方程，初值非负）。故 $\|\nabla p_u^{(1)}\|_1=2p_u^{(1)}(0)\le C/b$；对 $k=1,2$ 加权求和分部给 $\sum_n|n|^k|\nabla p_u^{(1)}(n)|\le C_k b^{k-1}$，用到总质量一和 $\mathbb E|Y_u|\le Cb$。普通热核的二阶矩为 $O(b^2)$。因 $i,j$ 不同，上述乘积表达给 (2)。

设
$$
 m(y,v)=\operatorname{Cov}(\sigma_y\sigma_{y+v},\mathcal F).
$$
原态两条跨对估计给 $\sup_{y,v}|m(y,v)|\le C U_R^2$。[立方反射估计](https://github.com/TheorySwampland/ising-model-cache/blob/deafe5f7b0b51769aa9e094d157434fba8469ee9/research/critical-3d-ising-stress-renormalization/work/reflected-shear.md)给出，$y/R$ 在固定紧集、$O$ 为立方群元素时，
$$
 |m(y,v)-m(y,Ov)|\le C U_R^2\min(1,|v|/R).
$$
这里 $|v|\le cR$ 可直接照引文原证明使用：反射包络的支撑、平移后的二点行和在固定物理紧集上一致。更大位移用原配对界。上述两式都适用于任意固定磁阶。

锚定在 $y=x+r$，先将 $h((y+c_0-r)/R)$ 改成 $h(y/R)$。光滑紧支测试的格点绝对和位移代价至多 $CR^3\min\{1,(1+|r|)/R\}$，由 (2) 得总误差 $C\chi_R/(Rb)$。同时将 $r,s$ 的第 $i$ 坐标反射成 $1-r_i,1-s_i$，交换两条面上对角线，故 $c$ 变号，$v=s-r$ 变为其过零的第 $i$ 坐标反射。应用上式、(2) 及 $R^3 U_R^2=\chi_R$ 即证 (1)。在两个探针时，四点累积量自身也可用同一反射比较，因为去掉的两个交叉二点乘积满足该界。

## 接近临界时间时的有符号量

当 $b\asymp\chi_R/R$，锚定的一阶误差可能与目标同阶。利用面中心的精确对称性可再节省一个 $b/R$。固定 $v=s-r$，变换 $(r,s)\mapsto(2c_0-s,2c_0-r)$ 保持 $v$ 和 $c$ 不变。将两测试权平均，把锚点测试改到 $h((y+v/2)/R)$，其绝对和误差至多 $CR^3(1+|r+s-2c_0|)^2/R^2$。对任意位移，包括远热尾，该绝对和 Taylor 估计成立：用沿线位移积分的二阶导数，各个平移格上的导数绝对和一致为 $O(R^3)$。此时相对核只剩
$$
 c_{\rm rel}(v)=\sum_r c(r,r+v)
 =\tfrac12\,[p_{2u}(v-e_i-e_j)+p_{2u}(v+e_i+e_j)
             -p_{2u}(v-e_i+e_j)-p_{2u}(v+e_i-e_j)]
 =2 D_i D_j p_{2u}(v),
$$
$D_i=(\tau_{e_i}-\tau_{-e_i})/2$ 为微观中心差分。核关于 $v\mapsto-v$ 为偶。将中点测试改成两个端点测试的均值，再用 $m(y,v)=m(y+v,-v)$，两个端点的总和相等。两次二阶移动合计代价由 (2) 控制为 $C\chi_R/R^2$。因此原有符号量为
$$
 \sum_{y,v}h(y/R)\,2D_iD_j p_{2u}(v)\,m(y,v)+O_{h,\boldsymbol f}(\chi_R/R^2). \tag{3}
$$
这在 $\chi_R=o(R^2)$ 分支给出趋零误差。因 $c_{\rm rel}$ 在各相关坐标反射下为奇，(3) 只读取 $m$ 偏离立方轨道均值的部分。两探针的交叉 Wick 响应为 $O(\chi_R/R^2)$：直接在 $M\nabla_i\nabla_j M-\nabla_iM\nabla_jM$ 中把差分平移到光滑磁腿即可。于是 $u\asymp(\chi_R/R)^2$ 的待证矩可在 (3) 中用确切的数据 $\kappa_4(\sigma_y,\sigma_{y+v},X_0(f),X_0(g))$ 代替 $m$。此处没有非零下界；低于此时间的候选仍需计算原律的方向差。

## 含面对角跳步的真实单副本

六分量几何校准需要面对角与双轴跳步。零几何源下，这些速率空间齐次且立方对称。对于一个或有限个连续的这种基线层，设总微观时间为 $t$，每层有统一有界的有限跳程、统一正的轴向速率下界。以 $p_{l,t}$ 记单祖先从终端逆行到时刻 $l$ 的卷积核。面对角的逐构形相遇消元此时不必成立，但对原磁腿 $\mathcal F$，以单祖先热平均二次式替代真实面对角后的测试误差至多 $C_{h,\boldsymbol f}\chi_R/R^2$，一致于 $t$。

为证此点，令 $C_l(x,y)=\operatorname{Cov}(\eta_l(x)\eta_l(y),\mathcal F)$。其对角为零，离对角用独立生成元 $L_l^x+L_l^y$ 演化。把方程延至全格，则在对角上加源 $q_l(y)=-(L_l^x+L_l^y)C_l(y,y)$，此处意指先作用再限制到对角。独立热传播之外的修正恰是
$$
 \int_0^t\sum_z p_{l,t}(x-z)p_{l,t}(y-z)\,q_l(z)\,dl.
$$
双祖先若合流则终端乘积为一，对 $\mathcal F$ 的协方差为零；未合流则回到原初态的双自旋协方差。因此 $|C_l|\le C U_R^2$，同样 $|q_l|\le C U_R^2$。平移两个祖先起点等价于在原态反向平移全部光滑磁窗。对每个相对位移，这给中心锚一个光滑延拓，锚的二阶微观导数均至多 $C U_R^2/R^2$，包括 $q_l$ 的延拓。证明是逐腿求导，用同一两跨估计；不冻结任何构形上的磁源。

令 $p=p_{l,t}$。两个面上对角线相减后，对角注入权是 $d(r)=p(r)p(r-e_i-e_j)-p(r-e_i)p(r-e_j)$，其中 $r=z-x$（所有热核为偶）。它关于 $r_i=1/2$ 与 $r_j=1/2$ 的两个反射分别为奇，故求和消去任一仿射函数。将 $q_l$ 在面中心展开到一次，只剩二阶余项。设 $b_l=\sqrt{1+t-l}$，则
$$
                  \sum_r |r-c_0|^2 |d(r)|\le C b_l^{-3}.
$$
事实上，用一个核乘二阶差分、再减两个一阶差分的乘积重写 $d$。轴向正热核可从总卷积中分出固定比例的轴向简单游走时间，其余核有 $O(b_l^2)$ 二阶矩。用 (2) 的一维差分矩及卷积得到 $\|p\|_\infty\le Cb_l^{-3}$、$\|\nabla p\|_\infty\le Cb_l^{-4}$，并有 $\sum(1+|r|)^2|\nabla p(r)|\le C b_l$，$\sum(1+|r|)^2|\nabla_i\nabla_j p(r)|\le C$。这些界也适于相邻格移位。时间积分 $\int_0^t b_l^{-3}dl\le2$，求和 $h(x/R)$ 后总误差至多 $C\chi_R/R^2$。

对独立热核部分，式 (1)–(3) 的对称化、中点 Taylor 及立方反射仍成立，以 $p_{0,t}*p_{0,t}$ 替代 $p_{2u}$，$b$ 替为 $\sqrt{1+t}$。所以在 $\sqrt{1+t}\le R$ 时，真实单副本面剪切与**原初始磁腿**的总响应上盖为
$$
 C_{h,\boldsymbol f}\left(\frac{\chi_R}{R\sqrt{1+t}}+\frac{\chi_R}{R^2}\right).
$$
例如在 $\chi_R=o(R^2)$ 的尺度序列，第一段用 $u=\gamma R$，第二段时间可自适应取 $w=[\chi_R\max(R^{1+\varepsilon},(\chi_R/R)^2)]^{1/2}$，其中 $0<\varepsilon<1/3$。由 $\chi_R\gtrsim R^{4/3}$ 得 $R\ll w\ll\chi_R$、$(\chi_R/R)^2\ll w\ll R^2$。此时双层基线 $t=u+w$ 的完整面对角响应趋零；宏观磁矩保持，近场比较可取足够慢增长的窗口。固定幂次 $w=R^{1+\alpha}$ 并不在所有异常尺度满足上述比较。这一估计没有将同一副本的终端磁腿替换为原磁腿。
