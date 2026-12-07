# 有限铁磁斜缝的精确轴键通量

令 $t=x_2+x_3$，$H=\{t=0\}$，$w=e_2-e_3$ 为整切向一步。以下用中央层的一枚自旋作几何调节。从头至尾所有交互都是有限强度的正铁磁键。两个端点消元后严格是同一个三维最近邻临界自由 Ising 模型；受控模型中的**真实最近邻轴键差**
$$
 S_H=\sum_{x\in H}\sigma_x(\sigma_{x+e_2}+\sigma_{x-e_2}
                              -\sigma_{x+e_3}-\sigma_{x-e_3})
$$
是唯一路径得分的未中心化部分。其有号积分对普通的磁窗精确给出上半体平移一步的原磁响应。另一个身份把路径两端的局部得分在同一原格上合成真正的原最近邻牵引。下文先用切向周期、法向自由的有限盒定义整壁，避免将无限壁和先当作普通随机变量。

## 两个精确端点

取在 $e_1,w$ 两向周期、在层 $t=-N,\ldots,N$ 有自由端帽的斜格盒。各层横向周期足够大；可把周期与高度一同送向无穷。记 $\beta=\beta_c$，选择唯一的固定 $j>0$ 使 $\tanh^2(2j)=\tanh\beta$。保留 $t\ne0$ 各层内的 $e_1$ 键与不涉中央层的原邻键，强度均为 $\beta$。去掉 $t=0$ 层内的 $e_1$ 键。对每个 $y$ 在 $t=-1$ 添加 $y$ 到 $y+e_2+e_3$ 的固定强度 $\beta$ 键。最后在中央每点 $x$ 连接 $x\pm e_2$ 与 $x\pm e_3$，对应强度 $j+\lambda$ 和 $j-\lambda$，$-j\le\lambda\le j$。新增固定键跨度为两个原格步；如要求只用单位边，可沿一条长度二的格路设置独立的中间辅助位，两段均取 $2j$，有限消元给同一固定强度 $\beta$。

给定两外层，所有中央自旋独立。令
$$
 A_x=\sigma_{x-e_2}+\sigma_{x+e_2},\qquad
 B_x=\sigma_{x-e_3}+\sigma_{x+e_3}.
$$
删去中央层后每点给正因子 $2\cosh[(j+\lambda)A_x+(j-\lambda)B_x]$，未中心化得分变为
$$
 d_x(\lambda)=(A_x-B_x)\tanh[(j+\lambda)A_x+(j-\lambda)B_x].        \tag{1}
$$
故即使把全部磁读数只留在一份外侧物理自旋上，每项也只看四个邻点。两个端点中，中央自旋恰好只连一对相反的邻点；求和得到一条强度 $\operatorname{arctanh}(\tanh^2(2j))=\beta$ 的有效键和一个自旋无关的常数。于是 $-1,+1$ 两层之间的有效键是固定的 $e_2+e_3$ 及另一套 $2e_\alpha$，其中正端 $\alpha=2$、负端 $\alpha=3$。保持下半体不动，将整个上半体按 $z\mapsto z-e_\alpha$ 重标：固定键变成另一个坐标方向的原邻键，$2e_\alpha$ 变成 $e_\alpha$ 键。两套无遗漏、无重数，余下各键原样。缩短一层后的整个有限盒就是**同一**均匀 $\beta$ Ising 盒，且两个重标在上半体相差 $w$。没有强锁、稀有构形或不可控的面自由能。

## 普通磁源上的真实有号壳通量

设 $\mathcal F$ 为远离中央层的任意有限乘积磁源；两侧的源组可以分别包含几个重叠窗。令 $\mathcal F^+,\mathcal F^-$ 为两种映射在同一原盒上产生的测试，$M(\lambda)=\langle\mathcal F\rangle_\lambda$。有限盒逐式有
$$
 \int_{-j}^j\operatorname{Cov}_\lambda(S_H,\mathcal F)\,d\lambda
   =M(j)-M(-j)=\langle\mathcal F^+\rangle_{\rm orig}
                       -\langle\mathcal F^-\rangle_{\rm orig}.          \tag{2}
$$
$S_H$ 本身不依赖 $\lambda$。若全部源位于同一个开半空间，右侧逐格距严格为零。若上下各有普通磁窗，右侧是原律下只移动上侧各窗一步 $w$ 的差。具体地，取 $\mathcal F^+$ 为原计划测试，负端的上侧窗支持相对于正端平移 $+w/R$，故按 $T_b f(z)=f(z-b)$ 及上式的定向，沿每条原磁矩收敛子列有
$$
 R\int_{-j}^j\operatorname{Cov}_\lambda(S_H,\mathcal F_R)\,d\lambda
 \longrightarrow
 \sum_{i\text{ 在上侧}}\left\langle
          \Phi(\partial_w f_i)\prod_{k\ne i}\Phi(f_k)\right\rangle .     \tag{3}
$$
可先送外盒到无限，其积分由 (2) 定义；或按每格距选充分大的盒使端点的磁差达到所需精度。原临界态唯一及固定测试磁矩收敛即足够，未交换有号被积函数的热力学极限与 $\lambda$ 积分。两枚分离正窗的中心既在壁两侧又有非零切向间距，则正 Yukawa 核的切向导数在两个足够小的固定窗差集内同号，从而 (3) 严格非零于任何有传播部分的磁切线。任意固定高阶亦用同一几何得分；(3) 量测的是整张锐壁的刚性切移。它并未给每点插入、法向穿壁磁源或基线 $\lambda=0$ 原未经调节的四点等式。

## 对齐两端后得到未经调节的原最近邻牵引

在上面的共同原盒上，以 $y=x-e_2$ 表示下层锚，令 $y_\ell=y+\ell w$，$L_\ell=\sigma_{y_\ell}$，$V_\ell=\sigma_{y_\ell+e_2}$，$\gamma=\tanh(4j)/2$。正端映回原模型的局部式 (1) 与负端分别为
$$
 d_\ell^+=\gamma\{(L_\ell+V_\ell)^2-
                 (L_\ell+V_\ell)(L_{\ell+1}+V_{\ell-1})\},
 \qquad
 d_\ell^-=\gamma\{(L_\ell+V_{\ell+1})(L_{\ell+1}+V_\ell)
                         -(L_{\ell+1}+V_\ell)^2\}.                       \tag{4}
$$
这是 $\tanh(2j(a+b))=\gamma(a+b)$ 对 $a,b=\pm1$ 的直接使用。沿该切向周期逐构形求和，$L_\ell L_{\ell+1}$、相邻上层自旋积及常数彼此消去，只有交叉的两个方向留下。再对全部第一坐标的行求和，
$$
 \mathcal S_++\mathcal S_-=4\gamma\,\mathcal U,\qquad
 \mathcal S_\pm=\sum_\ell d_\ell^\pm,\qquad
 \mathcal U=\sum_{y:\,t=-1}\sigma_y
                   (\sigma_{y+e_2}-\sigma_{y+e_3}).                      \tag{5}
$$
这里和式包括整横截面。$\mathcal U$ 正是[斜面牵引](oblique-traction.md)中的原上缝。把这张缝平移到指定原层，再减去绕该层正交反射的同式，就得到完整原 $\sum_{y\in H}D_y$，因为该反射将 $e_2,e_3$ 分别送到 $-e_3,-e_2$。式 (5) 是共同原构形上的算符恒等式，可配任意测试及取连通部分。若直接比较同一路径两端的导数，必须保留两端的外磁测试差一步；这项不能因测试平移小就无估计删除。

确切地，单一上缝上原端点、中途曲率与壳通量的差由有限盒公式给出
$$
 \begin{split}
 \langle\mathcal F^+\rangle_0-\langle\mathcal F^-\rangle_0
  ={}&4\gamma j\operatorname{Cov}_0(\mathcal U,\mathcal F^+)
      +j\operatorname{Cov}_0(\mathcal S_-,\mathcal F^--\mathcal F^+)\\
   &-\tfrac12\int_{-j}^j(j^2-\lambda^2)
             \kappa_\lambda(\mathcal F,S_H,S_H,S_H)\,d\lambda .         \tag{6}
 \end{split}
$$
下标 $0$ 在此表示两个端点重标得到的**均匀原模型**。证明对 $M'$ 用带积分余项的梯形公式，再用 (4)–(5)。因为未积分的铁磁模型仅有 $\lambda S_H$ 作可变能量，$M'''$ 正是式中所写的联合四阶累积量；若在已经消元的外层计算，须一并保留 (1) 关于 $\lambda$ 的导数。源移位项和曲率均为真模型中的指定读数。非零通量 (3) 已由有限匹配路径支付；将其归给原普通耦合的单一原轴键，仍须控制 (6) 的后两项。

