# 消去两磁根合并读数所需的质量谱改进

在[规范两磁应力](canonical-compact-magnetic-pair.md)上作标量改进。$y\ne z$ 时写
$$
 T^\sigma_{ij}=B_{ij}
       +(\delta_{ij}\Delta_x-\partial_i\partial_j)
           \int G_m(x-y)G_m(x-z)\,d\sigma(m).
                                                                         \tag{1}
$$
这里 $B$ 已包含真实二点 $C=K+c\delta$ 的白压力接触；改进用待定的有号测度。取 $\int(1+m^2)^{-1}d|\sigma|(m)<\infty$。未求导的乘积在独立相对坐标 $(x-y,x-z)$ 上局部可积并可按质量绝对积分，因为每条腿在固定球内的积分为 $O((1+m^2)^{-1})$。因此可在整个配置空间求分布导数，改进的散度恒零，原两磁接触全部保留。

要求在 $x\ne b$ 时 $T^\sigma_{ij}(x;b,b)=0$，即两磁根合并到应力以外时去掉此前[反射实验](magnetic-collision-shear-spectrum.md)检出的常数项。在 (1) 这个改进类中解唯一：
$$
 d\sigma=\tfrac12\left[d\rho-\int_1^\infty v^{-3}(m\mapsto vm)_*d\rho\,dv\right].          \tag{2}
$$
它在非零质量端具有显式形式
$$
 d\sigma(m)=\tfrac12d\rho(m)
       -\frac{1}{2m^3}\left(\int_{(0,m]}s^2\,d\rho(s)\right)dm,\qquad
 \sigma(\{0\})=\rho(\{0\})/4 .                                         \tag{3}
$$
例如只要 $\rho$ 纯离散且含正质量，就无法仅在现有质量上重新加权来消去这项读数。式 (2) 本身容许使用原谱支撑以外的 Yukawa 核。对允许的任意 $\sigma=e(m)\rho$，能否使用原质量重新加权，以 (3) 对 $\rho$ 绝对连续为充要条件。这里的改进只限制为单个共同质量、无附加梯度的标量双腿，未分类一般改进。

## 求解径向方程

先令两外根都等于 $b$，记 $L=|x-b|>0$、$n=(x-b)/L$。裸核中 $n_i n_j$ 的系数是 $2\int (G'_m)^2d\rho$。所加改进的对应系数为 $-(\partial_L^2-L^{-1}\partial_L)\int G_m(L)^2d\sigma$。使两者相消后，总张量只剩径向标量乘 $\delta_{ij}$；外区无散度迫使该标量恒定，在 $L\to\infty$ 时为零。因此一条径向方程足以给出所有分量的消去。

写 $t=2L$，$F(t)=\int e^{-tm}d\rho(m)$，$J(t)=\int e^{-tm}d\sigma(m)$，$D=t\partial_t$。将公共因子 $(16\pi^2 L^4)^{-1}$ 约去，所得等式为
$$
         (D-4)(D-2)J=\tfrac12(D-4)(D-1)F .                            \tag{4}
$$
确实裸系数逐质量给 $2(1+mL)^2$，被微分的平方腿给 $4(mL)^2+10mL+8$。$F,J$ 及其任意有限阶 Euler 导数在 $t\ge1$ 上有界，这排除两步求解的齐次项 $t^4,t^2$。于是
$$
 J(t)=\tfrac12[F(t)-(2-D)^{-1}F(t)],\qquad
 (2-D)^{-1}F(t)=\int_1^\infty v^{-3}F(vt)dv .
$$
正测度的推前积分保留所需加权可积性，因为 $v\ge1$，$\int_1^\infty v^{-3}dv=1/2$。Laplace 唯一性给 (2)，对 $s>0$ 换元 $m=vs$ 即得 (3)。独立白噪声接触与传播谱的 $m=0$ 原子分别处理，前者在 $x\ne b$ 不出现。

## 纯幂磁二点与留下的二次角向读数

若真实分离二点 $K(L)=kL^{-2\Delta}$，$1/2<\Delta<1$，则 $d\rho(m)$ 正比于 $m^{2\Delta-2}dm$，(2) 化为
$$
                     d\sigma=\frac{\Delta}{2\Delta+1}\,d\rho.
                                                                         \tag{5}
$$
无质量 Coulomb 的系数由 (3) 直接得 $1/4$；以两条外腿的 Wick 收缩数换算，对应三维自由标量在 $\phi^2$ 上的改进系数 $1/8$。在 (5) 分支，(1) 真正在原模型的各种[分离紧支子球](canonical-compact-magnetic-pair.md)中可制备：在该稿单质量分离腿的有限秩近似中加入 $\partial_i\partial_j[(G_m* f)(G_m*g)]$ 的乘积法则各项即可。缓冲侧为每次附加的质量幂提供指数阻尼，非缓冲侧可把有限阶导数移到体磁窗；对应力作光滑测试也可把整个二阶导数移至应力窗。内部单命中及远侧质量辨认完全用同一原磁数据。

这个最优的融合常数消去并未消去下一项。令 $w=x-b=L e_3$，外根取 $b\pm\xi$，取 $12$ 剪切。记 $f=G_m(L)$、$a=f'/L$、$b_m=(f''-f'/L)/L^2$，$e=\Delta/(2\Delta+1)>0$。在 $\xi=0$ 有
$$
 \tfrac12\partial_{\xi_1}\partial_{\xi_2}T^\sigma_{12}
       =-\int [a^2+e(fb_m-a^2)]\,d\rho(m)<0.                           \tag{6}
$$
裸项是 $2(w_1w_2-\xi_1\xi_2)\int a_m(|w-\xi|)a_m(|w+\xi|)d\rho$。改进项只需展开 $G_m(w-\xi)G_m(w+\xi)$，其二次系数张量为 $f\partial_{ij}f-\partial_i f\partial_j f$。在竖轴对 $12$ 系数再求 $\partial_{w_1}\partial_{w_2}$ 得 $fb_m-a^2=(mL+2)f^2/L^4>0$。固定在 $x$ 附近的足够小的非负应力窗保留 (6) 的严格符号。

若再有[真实四点的正、局部有限幺正共形展开](magnetic-collision-shear-spectrum.md)，在同一镜面有界反射范数下，(6) 迫使磁对 OPE 在维 $2\Delta+2$ 有正的自旋二初级权。这里 $y=z$ 时的读数已经对每个 $b$ 恒零，故维 $2\Delta$ 标量的二阶后裔也给零；其余低于二次的非整数幂无法供给解析的二次系数。于是即使选择了 (5)，这条自旋二条件仍然存在。另一个[在外区无迹的两磁构造](fusion-regular-magnetic-ward.md)用 $r^{3-2\Delta}$ 的融合幂次承担剪切，给出的混合分布与 (1) 有同样的 Ward 散度。要在真实四磁谱上区分这两种开面校准，须保留这些不同的合并幂次。
