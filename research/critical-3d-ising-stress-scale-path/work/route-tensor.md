# 由原双电流路由测得的两磁源张量与质量分辨

取一条实际原磁矩收敛子列，令 $K$ 为其协方差位移核，$U_f=K*f$，$U_R^2=\chi_R/R^3$。在单位有向键 $ab=(x,x+e_i)$ 上，四个原源 $a,b,y,z$ 的两种不同跨配线路 $ay|bz$ 与 $az|by$ 按各自双电流原权相减，再按真实磁窗 $f,g$ 积分。所得 $J_{ab}(f,g)$ 由[原四源切换分解](plaquette-route.md)精确等于
$$
 J_{ab}(f,g)=a_f(a)a_g(b)-a_g(a)a_f(b),\qquad
 a_f(x)=\langle\sigma_x X_R(f)\rangle .
$$
对外源与插入分离，此式是两个实际不交连线事件之差。在重叠区域，用右侧定义其接触延拓；也可继续使用带重复标号的源切换，按模二合并同点源后以连线的切换指标之差定义，此时不再把它解释为四个不同标号的两个不交配线事件。

以同一原磁两窗及其普通导数构造一个对源交换对称的响应。令 $D^R_\nu g(s)=R[g(s+e_\nu/R)-g(s-e_\nu/R)]/2$；以紧支光滑应变 $h_{i\nu}$ 测量
$$
 \frac R{\chi_R}\sum_x h_{i\nu}(x/R)
  \big[J_{x,x+e_i}(f,D^R_\nu g)+J_{x,x+e_i}(g,D^R_\nu f)\big].          \tag{1}
$$
也可在格上先取 $i,\nu$ 的对称部分。单根剖面的固定阶导数可全移到光滑外窗，沿原子列在物理紧集内一致收敛。定向键差再取一次导数，$R^3U_R^2=\chi_R$ 付清体积，故 (1) 的极限为 $\int h_{i\nu} L_{i\nu}$，其中
$$
 L_{i\nu}=U_f\partial_i\partial_\nu U_g
          +U_g\partial_i\partial_\nu U_f
          -\partial_iU_f\partial_\nu U_g-\partial_iU_g\partial_\nu U_f.
                                                                         \tag{2}
$$
源对称化后它也关于两个张量指标对称。式 (1) 的输入都来自同一个原 Ising 模型，线性延拓允许有符号窗。判断哪种路由发生仍需观察整条连线；(1) 是可量测的两源核，尚未给全部磁阶定义同一局部自旋插入。

## 单传播质量与一般位移

若 $K=cY_m$，$c>0,m\ge0$，则 $(-\Delta+m^2)U_f=cf$。固定归一并加一个纯迹接触：
$$
 T^J_{i\nu}(f,g)=-\frac{L_{i\nu}}{2c}
                 -\frac{\delta_{i\nu}}2(f U_g+g U_f).
$$
这个响应等于
$$
 \frac1c\left[\partial_iU_f\partial_\nu U_g+\partial_iU_g\partial_\nu U_f
   -\delta_{i\nu}(\nabla U_f\cdot\nabla U_g+m^2 U_fU_g)\right]
 -\frac1{2c}(\partial_i\partial_\nu-\delta_{i\nu}\Delta)(U_fU_g).
$$
由局部方程与第二项恒为零的散度，任意紧支位移、任意光滑磁窗（包括重叠）均有
$$
                \partial_i T^J_{i\nu}=-f\partial_\nu U_g-g\partial_\nu U_f.   \tag{3}
$$
尤其在一对分离正球上只平移其中一窗的无散度测试给非零接触。若 $K=cY_m+\gamma\delta_0$，可在 (2) 和上述纯迹中显式取 $U_f^{\rm prop}=U_f-\gamma f$，再添 $-\gamma\delta_{i\nu}fg$。这是从 (1) 减去展开中至少有一个 $\gamma f$ 或 $\gamma g$ 及其导数的已知接触项，散度仍正好是包含原 $K$ 的 (3)。这里用的是两点谱，未假定原高阶截断磁矩为零。

## 多质量在三个分离开集上的检验

设 $K=\gamma\delta_0+\int Y_m\,\rho(dm)$，传播谱有至少两个质量。应力锚与两磁窗全部正距离分离时，接触原子及任何支撑在外磁窗上的补偿均无贡献。在该区域写 $V_f=\Delta U_f$，直接从 (2) 有
$$
 -\partial_i L_{i\nu}
 = V_f\partial_\nu U_g+V_g\partial_\nu U_f
   -U_f\partial_\nu V_g-U_g\partial_\nu V_f .                          \tag{4}
$$
若传播谱总质量为有限 $c>0$ 且无原点接触，完整测试也可用 $V_f=(\Delta K+c\delta_0)*f$；此时把单质量的归一与纯迹代入，超过 (3) 的项恰为右侧上述反对称导数组合乘 $1/(2c)$。以下三开集检验对传播谱总质量不设有限性前提。

应力锚 $x$ 与点磁窗 $y,z$ 取非共线，令 $r=|x-y|,s=|x-z|$。在离源处写
$$
 k(r)=\int e^{-mr}\rho(dm)/(4\pi r),\qquad
 k_2(r)=\int m^2 e^{-mr}\rho(dm)/(4\pi r).
$$
(4) 的外微分在这三点等于
$$
 2k'(r)k'(s)
 \left[\frac{k_2'(r)}{k'(r)}-\frac{k_2'(s)}{k'(s)}\right]dr\wedge ds .
$$
比值是 $m^2$ 在概率权 $(1+mr)e^{-mr}\rho(dm)$ 下的均值（按总量归一）。其关于 $r>0$ 的导数是 $m^2$ 与 $-m^2r/(1+mr)$ 在同一权下的协方差；多于一个质量时严格为负。各导数只在正距离取值，由 Yukawa 的指数衰减及原正距离核有限性控制。故只要 $r\ne s$，该外微分非零。把两个点窗换为足够小的固定非负光滑球，某一旋度分量在第三个互不相交的应力球保持严格号。取该球中的光滑紧支向量势、其旋度为无散度位移，通过分部即可在 (4) 中测得非零值。真正的平移 Ward 在这个三开集几何上应给零，因为位移支撑与两个磁窗均分离。

因此这个可从原电流精确读出的、未分质量的非零路由主部，对于多质量谱不能靠整体系数、纯迹项或散度为零的改进修复全部分离测试。这个结论约束 (1) 的源路由；物理面对角的两路由之和还包含另一个原四点响应，未被 (2) 求出。
