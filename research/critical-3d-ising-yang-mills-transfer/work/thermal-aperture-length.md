# 一个真实热长度与远体层的磁传递

取三维最近邻单位耦合，$c=\beta_c$，$q_c(n)=G_c(ne_1)$。记 $u_a=\sum_{Q_a}G_c$、$h_a=u_a/a^3$。在无序温度 $\beta<c$，$\xi=\xi_{\rm ax}(\beta)$ 是全格轴向指数长度。在真自由半空间 $\mathbb H=\mathbb Z^2\times\mathbb Z_{\ge0}$ 定义
$$
 T_\beta(j)=\sum_{v\in\mathbb Z^2}G_{\mathbb H,\beta}(0,(v,j)),
 \qquad \overline T_{\beta,a}(n)=a^{-1}\sum_{j=n}^{n+a-1}T_\beta(j).
$$
$V_\beta(r)$ 是底心为原点、横半宽和高度均为 $r$ 的自由半盒通往侧面及顶面的出口和，每枚出边计 $\beta$。$p_\beta^+(l)$ 为全正外围立方的中心磁化。以下对每个充分大的整数 $a$、所有 $\beta\in[c/2,c)$、$r\ge1$、$n\ge r+3$ 同时成立。

令 $B_a=\{0,\ldots,a-1\}^3$，$Y_a$ 是仅给 $B_a$ 施同一虚场时，原临界全格磁化母函数的首零点高度。置 $z_a=Y_a^{-2}/(a^3u_a)$，它与该零点承担的方差份额只差固定倍数。设 $d=d_{Ca}$ 是覆盖此体胞的固定原临界宽窗的方差归一负四阶，则 $z_a\le C\sqrt d$。对 $z_a\le\lambda\le1$、$\lambda>0$，有
$$
 \boxed{\displaystyle
 \frac{a^2\sqrt{h_a}\ p_\beta^+(n-r-2)V_\beta(r)}
      {\overline T_{\beta,a}(n)}
 \ \ge\ \frac{c_1}{\sqrt\lambda}
       \left(\frac{a}{a+\xi\log(e/\lambda)}\right)^2 .}              \tag{1}
$$
常数不随 $n/\xi$ 改变。特别对任一 $\beta\uparrow c$ 可直接选 $a=\lceil\xi\rceil$，而 $n/\xi$ 可任意趋于无穷。若全高斯，则 (1) 右侧至少为 $c d^{-1/4}/[\log(e/d)]^2$。当实测 $z_a\le C d$ 时，它至少为 $c d^{-1/2}/[\log(e/d)]^2$。两种情况都没有让随温度变化的 Ornstein–Zernike 常数参与比较。与按固定比例体窗半值选温的出发式相比，(1) 保留的是同温、同一远带里未改键两点的实际总量。[固定半值温带的原两臂比较 (10)](localized-magnetic-defect.md#任意强度的内盒改变能从外面看多远)

## 在一张远体层上铺稀疏磁胞

取 $R=\lceil 4a+C_0\xi\log(e/\lambda)\rceil$。在高度 $n,\ldots,n+a-1$ 的水平体带内，以 $R\mathbb Z^2$ 作横向格网，各放一枚边长 $a$ 的正体胞。先只取有限多个胞。$B_i$ 也指该胞自旋之和。令 $S=\sum_i B_i$、$\Phi=G_{\mathbb H,\beta}(\sigma_0,S)$、$U=-\kappa_4(\sigma_0,S,S,S)$。在同一暖自由图上有
$$
              U\le C\lambda\, a^3u_a\,\Phi .                         \tag{2}
$$
整个估计与磁胞数无关。

先看三个源端落在同一胞的项。单端混合 Lee–Yang 表示给
$$
    -\kappa_4(\sigma_0,B_i,B_i,B_i)
         \le 6Y_a^{-2}G_{\mathbb H,\beta}(\sigma_0,B_i).
$$
确实 $m_0(tB_i)/t$ 是非负权的 Stieltjes 组合，极点只来自 $B_i$ 的 Lee–Yang 零点，在 $t=0$ 比较二次项即可。暖图、删域图该胞首零点高度均至少为 $Y_a$：有符号偶阶累积量逐键单调，将零点倒数偶次幂和开相应次方后令阶数趋于无穷。对固定倍数 $M$，MMS 的壳比较给 $u_{Ma}\le C_Mu_a$，故原胞方差与 $a^3u_a$ 可比，覆盖平台方差由同一量级上盖。原胞的四次零点和为 $-\kappa_4(B_a^4)/12$，而体胞未归一负四阶受覆盖平台上盖，给开头的 $z_a\le C\sqrt d$。也可直接以同温全格该体胞的首零点定义 $\lambda$ 的下端。[单端混合正谱](wall-seam-clock.md) · [首零点的增键次序](../../critical-3d-ising-lorentzian/work/dominant-magnetic-zero.md) · [偶阶 Ursell 函数的耦合单调定理](https://arxiv.org/abs/2207.12247) · [该定理证明的勘误](https://arxiv.org/abs/2611.09151)

对跨胞三元组 $y,z,w$，三种交叉配对各给 $D(0,y,z,w)=-\kappa_4(\sigma_0,\sigma_y,\sigma_z,\sigma_w)\le2G(0,y)G(z,w)$ 及置换。取三式几何平均，再对三条带壁根的腿取算术平均，得
$$
 D(0,y,z,w)\le
 \tfrac23[G(0,y)+G(0,z)+G(0,w)]
                 [G(y,z)G(y,w)G(z,w)]^{1/3}.                       \tag{3}
$$
最后三个核由同温全格上盖。同胞内 $\sup_y\sum_{z\in B_i}G(y,z)^{1/3}\le C a^3h_a^{1/3}$，由 Jensen 及局部行和给出。相异胞地址 $i,k$ 上每一条腿至多
$$
 C h_a\exp[-c_2 R|i-k|_\infty/\xi].
$$
这里 MMS 以轴向核上盖，轴向正转移使 $q_\beta(m)\le q_c(\lfloor m/2\rfloor)e^{-m/(2\xi)}$，而这些格距至少为 $R-a\ge3a$。对 $m\ge3a$，MMS 在 $Q_a$ 内的一个正比例体块给 $q_c(\lfloor m/2\rfloor)\le C u_a/a^3$。此处允许各半径的磁振幅振荡。在 (3) 固定 $y\in B_i$。若 $z,w$ 当中两站和 $y$ 分属两个胞，先求唯一同胞腿的三分之一次方和，再求跨胞指数。若三胞各异，则三条腿都带指数。两维粗地址的几何求和合计至多 $C a^6h_a e^{-c_3 R/\xi}$。因 $a^6h_a=a^3u_a$，取 $C_0$ 足够大即得跨胞项至多 $C\lambda a^3u_a\Phi$。结合单胞项得 (2)。

在这些胞上一起开真正场 $t=(\lambda a^3u_a)^{-1/2}$。单端路的磁功下盖和 (2) 给
$$
       m_{0,\beta,tS}\ge t\Phi e^{-t^2 U/(6\Phi)}
                   \ge c_4\frac{\Phi}{\sqrt{\lambda a^3u_a}} .      \tag{4}
$$
从壁站在上述半盒切去通往这个场源的一枚磁腿。半盒内部没有场，每个真实出边后端的高度至多 $r+1$，它周围半宽 $n-r-2$ 的立方不碰场源。先增域至全格，再以这枚立方的正外围上盖该端磁化，故 $m_{0,\beta,tS}\le V_\beta(r)p_\beta^+(n-r-2)$。固定 $a,\beta,n$ 后耗尽横向磁胞，将粗网原点在 $[0,R-1]^2$ 平均。远体带内每站恰有 $(a/R)^2$ 的被选份额，因此 $E_{\rm 平移}\Phi=(a/R)^2 a\,\overline T_{\beta,a}(n)$。代入 (4) 并用 $a^2\sqrt{h_a}=a^{1/2}\sqrt{u_a}$ 即得 (1)。有限宿主、有限源和横向耗尽只涉及非负实磁量，次序可先固定所有长度再取热力学极限。此处两点、四点及实际磁场都属于同一温度，只有单胞首零点的上界取自临界原型。[真实单端磁功界 (9)–(10)](nested-face-return.md)

## 同一真实质量的整层比较

令 $A_\beta(j)=\sum_{v\in\mathbb Z^2}G_\beta(0,(v,j))$ 为全格零横动量的真平面磁核。无序态中 $A_\beta(0)<\infty$，对 $j,k\ge0$ 有
$$
 A_\beta(j+k)\le A_\beta(j)A_\beta(k)
               \le A_\beta(0)A_\beta(j+k),\qquad
 \frac{A_\beta(j+1)}{\beta A_\beta(0)}
                   \le T_\beta(j)\le A_\beta(j).                    \tag{5}
$$
第一界来自一份从原点到第 $j+k$ 层的两源电流加真空。源分量必触第 $j$ 层，对这一层的实际访站数用一访换源并对远端求和。另一向用平面零横动量的正转移，$A_\beta(j)/A_\beta(0)$ 是 $[0,1]$ 上概率的 $j$ 次矩。可先在横向周期截面平均，再由真实无序两点的指数可和性取极限。最后从第 $j$ 层的固定体端向全格第 $-1$ 层切一次，近岸为整个真自由半空间。各穿面后端至所求远平面的行和均为 $A_\beta(0)$，故 $A_\beta(j+1)\le\beta T_\beta(j)A_\beta(0)$。反向单纯由增域得出。

对每个固定 $\beta<c$，$A_\beta(j)$ 的指数率恰为 $1/\xi$。一侧用 $q_\beta(j)\le A_\beta(j)$。另一侧在横距 $\le j$ 只计多项式多个轴腿，外横距按 $q_\beta(l)\le e^{-l/\xi}$ 求和。次乘与归一超乘于是给所有距离的夹逼
$$
 e^{-j/\xi}\le A_\beta(j)\le A_\beta(0)e^{-j/\xi},\qquad
 \frac{e^{-(j+1)/\xi}}{\beta A_\beta(0)}
             \le T_\beta(j)\le A_\beta(0)e^{-j/\xi}.                 \tag{6}
$$
特别 $T_\beta(j)$ 的指数率严格等于全格轴质量。各端的 $\beta$ 依赖前因子在 (6) 逐项列明。$T_\beta$ 自身在层序上未用正谱或对数凸性。半盒出口也有相同率：$V_\beta(r)\le5\beta A_\beta(r)$，又从壁站在这个半盒切到完整第 $r+1$ 层，得 $T_\beta(r+1)\le V_\beta(r)A_\beta(0)$。立方的 $p_\beta^+(r)$ 从下支配一枚距离 $r+1$ 的正钉所得 $q_\beta(r+1)$，从上受六个面的磁腿和 $C A_\beta(r-O(1))$ 控制。故把距离分给这两项时，两指数相乘只还原了同一段真实长度。(1) 给出的比较另保留磁化胞的发散振幅。

另在 $q_c(b)\asymp b^{-3/2}[\log(2+b)]^\alpha$、$\alpha>0$ 的分支，旧的固定比例半方差温带不能使 $b/\xi$ 发散。该带保住固定份额的 $u_b$，故 $\chi(\beta)\gtrsim u_b$，另一方面 $\chi(\beta)\le C u_{\lceil\xi\rceil}$。正对数幂遂给 $b/\xi\le C$。按 $a=\lceil\xi\rceil$ 及远带 $n$ 分别选尺度，(1) 在每一枚暖温度都保留所写因子，仍须从真实有线磁化和半盒出口取得相应的反向振幅。[真实相关长度与局部磁量 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)
