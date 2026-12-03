# 正边界环带中截断能量的热响应与磁化端点费用

保持同一张有限图的全正边界，单调减弱一组实际近邻键。其热能方差中含一条长程磁腿的部分，可以用这次实际降耦中各键两端磁化乘积的减少支付。截断能量自身的单向热响应由同温、同图的零场真实热响应上盖。下述不等式允许不同键取不同的降耦权。

## 正场截断两点的逐键导数

有限铁磁图 $H$ 上所有外场 $h_x\ge0$。冻结的全正边界可删除，并把相应键记为非负外场；本节变化的键在未钉站之间。用 $m_i=\langle\sigma_i\rangle_h$、$C_h(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j)$；$G_0$ 指同一张物理图和同一组键在撤去全部外场后的二点。对于任一实际键 $kl$，有

$$
 \partial_{J_{kl}} C_h(i,j)
       \le \partial_{J_{kl}}G_0(i,j)
       \le G_0(i,k)G_0(j,l)+G_0(i,l)G_0(j,k).                        \tag{1}
$$

这是一侧估计，沿途 $h$ 固定。在任意图上引入一枚自由幽灵点 $g$，耦合 $J_{xg}=h_x$。其零场扩展图的偶矩即原正场偶矩，$m_i=G(i,g)$，原三点矩等于扩展图加一枚 $g$ 的四点矩。以下 $G$ 指扩展图的二点。

先取四个不同的物理站。对扩展图的两个偶对作真实有源换色，$\operatorname{Cov}_h(\sigma_i\sigma_j,\sigma_k\sigma_l)$ 是两种交叉配对的带权分离概率之和。以配对 $ik,jl$ 为例，其权为 $G(i,k)G(j,l)$ 乘以两份独立有源整数电流在并图中源分量互异的概率。在该事件内，$g$ 可能不在任一带源分量内，也可能只在其中一支。[两有源分支的热微分换色](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

若两支都不含 $g$，同时揭出这两个互异的完整并图分量 $K_1,K_2$，并记录各自内两色的全部整数边。通向补集或另一分量的边在两色均为零。两种颜色的余图都无源，余下归一因子恰为 $[Z_{H^g-K_1-K_2}/Z_{H^g}]^2$。内部记录同无场物理图的同一记录完全相同。这里 $Z$ 指无源电流配分和，$Z_{H^g}/Z_H$ 等于 $\prod_x\cosh h_x$ 乘物理零场偶自旋期望以 $\prod\tanh h_x$ 为权的非负展开。添加物理站和键只会逐项增大，故上述余图因子至多为 $[Z_{H-K_1-K_2}/Z_H]^2$。对两份完整记录求和，得到无场物理图的同一交叉配对且仍须两支分离的权。两个交叉配对相加恰为 $\partial_{J_{kl}}G_0(i,j)$。若再放松分离限制，才得到 (1) 最右侧的两项。

若 $g$ 在 $ik$ 支上，先记下 $jl$ 的完整并图分量 $K$。它不含 $i,k,g$。在一份分量记录内，内部整数边权及 $[Z_{H^g-K}/Z_{H^g}]^2$ 仅依 $K$ 与所选记录。余图中 $ik+0$ 的带权磁腿经过 $g$ 的权由换源恰为 $m_i^{H^g-K}m_k^{H^g-K}$。将第一因子用全图 $m_i$ 上盖，余下 $m_k^{H^g-K}$ 表示余图上一根 $kg$ 磁腿。保留同一份 $jl$ 的完整记录，再允许 $K$ 包含 $i$，其总和遂至多为

$$
 m_i G(j,l)G(k,g)\Pr^{jl,kg}(\text{两个带源分量互异}).
$$

这正是 $m_i\operatorname{Cov}_h(\sigma_j,\sigma_k\sigma_l)$ 的一个交叉项，因为 $\sigma_j$ 在扩展图中由偶对 $jg$ 表示。若 $g$ 在 $jl$ 支，则从该支抽出 $m_j$，保留另一根连接至幽灵点。再处理配对 $il,jk$，所得全部幽灵项至多

$$
             m_i\operatorname{Cov}_h(\sigma_j,\sigma_k\sigma_l)
            +m_j\operatorname{Cov}_h(\sigma_i,\sigma_k\sigma_l).
$$

这两项恰是 $\partial_{J_{kl}}(m_i m_j)$。移项即证 (1)。重合标签可先各增一枚不同的叶站并用正耦合 $L$ 连到原标签。在叶标签间加待微分的零强度键并取右导数；两边的直接微分皆为有限矩。在 $L\to\infty$ 的极限每枚叶等于其原站，故零场的真实热导数和有场的截断导数同时趋到原图所需值。[原电流的换源和带源分量](https://arxiv.org/html/1912.07973v4#S3)

## 在实际降耦路径上积分

令 $0\le j_e\le1$ 支撑于直径 $O(R)$ 的环带 $A$，$E=\sum_{e=uv}j_e\sigma_u\sigma_v$。使 $J_e(s)=J_e(0)-s j_e\ge0$，$0\le s\le\delta$；其余原键和实际正边界不动。写 $P_s$ 为真实冷却律，$m_u(s)=E_{P_s}\sigma_u$，定义

$$
 W(s)=\sum_{e=uv}j_e m_u(s)m_v(s),\qquad
 D_A=\sum_{uv,kl}j_{uv}j_{kl}
          [G_0^*(u,k)G_0^*(v,l)+G_0^*(u,l)G_0^*(v,k)],
$$

其中 $G_0^*$ 可取初始无外场物理图的二点，或上盖它的全格临界自由二点。记 $F_s$ 为在同一物理图上以相同 $J(s)$ 撤去全部外场后的零场律。逐键相加 (1) 并用零场铁磁耦合单调性给

$$
                \operatorname{Var}_{P_s}E\le\operatorname{Var}_{F_s}E-W'(s)
                                  \le D_A-W'(s).                     \tag{2}
$$

事实上 $E_{P_s}E-W(s)=\sum_{uv} j_{uv} C_{h,s}(u,v)$，而 $\frac{d}{ds}E_{P_s}E=-\operatorname{Var}_{P_s}E$。GKS 给各 $m_u$ 非增，故 $-W'\ge0$。最近邻有界度数和 Cauchy–Schwarz 给 $D_A\le C|\{e:j_e>0\}| B_{CR}$，$B_r=\sum_{Q_r}G_c(z)^2$；若权很稀，可直接保留 $D_A$。令 $D(\cdot\Vert\cdot)$ 是相对熵，则

$$
 \begin{aligned}
 D(P_\delta\Vert P_0)&\le D(F_\delta\Vert F_0)+\int_0^\delta s[-W'(s)]\,ds,\\
 D(P_0\Vert P_\delta)&\le D(F_0\Vert F_\delta)+\int_0^\delta (\delta-s)[-W'(s)]\,ds .
 \end{aligned}                                                       \tag{3}
$$

两个方向的精确积分分别以 $s$ 和 $\delta-s$ 乘 $\operatorname{Var}_{P_s}E$。同方向的自由熵可在原有限零场图直接测量，其统一上盖为 $\delta^2D_A/2$；磁积分均至多 $\delta[W(0)-W(\delta)]$。此处没有体积平方乘 $(m^+)^4$，一条长磁腿的 $\chi_R(m^+)^2$ 被尚须支付的端点磁化损失替代。

## 与单臂回返的接合

取原正边界盒内非负磁平均 $X$，使其零场方差 $V_0\le C h_j$，其加边界均值的所需降低量为 $\theta M_j$，$\theta>0$ 固定。这样的应用须在实际使用的盒和磁窗上另给 $E_{P_0}X-E_{P_\delta}X\ge\theta M_j$。对 $P_0$ 中 $X$ 的负向指数倾斜，沿途即使出现不同号外场，Ding–Song–Sun 仍逐点用物理零场二点上盖截断两点；非负的 $X$ 系数给整个倾斜过程的方差上盖 $V_0$（亦可使用全格自由态方差）。熵变分和一元二次优化给

$$
   \frac{(E_{P_0}X-E_{P_\delta}X)^2}{2V_0}
           \le D(P_\delta\Vert P_0)
           \le D(F_\delta\Vert F_0)+\delta[W(0)-W(\delta)].         \tag{4}
$$

若在[回返占比 (6)](arm-scale-return.md)要求的时间比例上实现该降幅，且 (4) 的右边乘 $2V_0/(\theta^2 h_j)$ 后严格小于 $2^{(1-\eta)r(j)}$，就可把这些时刻纳入其低单臂费用事件。具体地，若 $\delta[W(0)-W(\delta)]\le\varepsilon M_j^2/h_j$，其中 $\varepsilon<\theta^2 h_j/(2 V_0)$ 一致留有余量，则端点项可吸收，只需将真实自由熵与该门槛比较。在 $R^3$ 个物理键上把 $W(0)-W(\delta)$ 粗估成局部 $m^2$ 的总和，会得到 $\delta\chi_R$ 倍的原单臂费用，(3) 允许直接测其实际降幅。[任意场的截断二点比较](https://arxiv.org/abs/2107.09243)

把热能直接换为完全中心化的 $\sum j_{uv}(\sigma_u-m_u)(\sigma_v-m_v)$ 不能提供所需的降幅。它与任何非负线性磁源的协方差是正场三阶截断之和，由 GHS 非正；用它作负向降耦得分，在该温度和外场处使磁均值的一阶导数非负。(3) 保留真实无磁补偿的降耦，(4) 中实际传入内窗的均值降低仍须由环带证明。[正场 GHS 不等式](https://doi.org/10.1063/1.1665211)
