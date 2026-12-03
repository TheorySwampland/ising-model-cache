# 真实镜面接缝的磁模剂量

将两张镜像的自由半格或有限自由半盒沿对应面站用最近邻原键接回。体磁窗在分离几何上获得固定的正方差增益，一条接缝所实现的体磁等效强度也有严格小于一的上盖。与此同时，接缝两侧紧邻格层的面磁模在真临界模型中彼此锁定，且与宏观体磁源有正常数的归一投影。以下读数都在已缝态与已剪态的各自零场配分函数下归一，并给出自然大磁场上同、反源的实际端口赔率。

## 真空归一的同向与反向场

固定有限镜像几何，半边自由态为 $\mu$。对应窗 $Y,Y'$ 的源系数相同且非负，先按已缝后单窗方差规范为一。记 $c=\mathbb E_{\rm sew}YY'$，$v_0=\mathbb E_\mu Y^2$，$Z_H(h)=\mathbb E_\mu e^{hY}$。接回一组对应边 $I$，耦合 $k_z\in[0,\beta_c]$，令 $q_z=\tanh k_z$。实际拼缝对相对于两独立半图磁压的增量为
$$
 R_\pm(h)=\frac{\mathbb E_{\rm sew} e^{h(Y\pm Y')}}{Z_H(h)^2}
   =\frac{\sum_{B\subset I}(\pm1)^{|B|}q_B
                \langle\sigma_B\rangle_{H,h}^2}
          {\sum_{B\subset I}q_B\langle\sigma_B\rangle_{H,0}^2},
                 \qquad q_B=\prod_{z\in B}q_z.                         \tag{1}
$$
分子取实际单边磁场 $hY$ 的归一矩；分母是真实接缝零场的全部偶端口和。逐缝键的 $\cosh k_z$ 在此比内消去。正实场的奇、偶权均非负，反向分子为其差。[同一接缝的虚场端口公式](block-zero-selection.md)

在两半没有外场时，以相同的半格坐标记重叠 $q(x)=\sigma_x\sigma'_x$。真接缝相对两独立半态只将重叠律乘以 $\exp(\sum_{z\in I}k_zq(z))$。该律满足 FKG。给重叠后，$(\sigma-\sigma')/2$ 在分歧域上是自由零场 $2\beta_c$ 铁磁场，故任何非负源的条件方差随分歧域增大而增大。接缝使这个域随机缩小，另一方面同层的零场协方差由 GKS 增加。准确得到
$$
  1-c\le v_0\le1,\qquad
 \frac{c}{1+c}\le
      \alpha_{\rm bulk}:=1-\frac{v_0}{1+c}\le \frac{2c}{1+c}.
                                                                        \tag{2}
$$
$\alpha_{\rm bulk}$ 以单个秩一高斯方差因子 $(1-\alpha)^{-1}$ 配准真实对称磁模的方差增益，只用作可测的剂量。它没有预设四阶按同一规则输运。

令 $d=-\kappa_{4,\rm sew}(Y)$。若取同形镜像窗，四槽 Hölder 给 $-\kappa_{4,\rm sew}(Y+Y')\le16d$。实际真空归一的压力满足
$$
 \log R_\pm(h)=(1\pm c-v_0)h^2+O(dh^4),\qquad
 0\le 2ch^2-\log\frac{R_+(h)}{R_-(h)}\le Cdh^4 .                    \tag{3}
$$
对正向源，标量 Lee–Yang 乘积给 $0\le h^2\operatorname{Var}B/2-\log\mathbb E e^{hB}\le h^4[-\kappa_4(B)]/24$。剪缝前的负四阶不大于接回后的相同磁源，由 Ursell 的增键单调性。反向场须另外处理。由真实两源压力在矩形上的混合微分，
$$
 \log R_+(h)-\log R_-(h)
    =\tfrac12\int_{-h}^h\int_{-h}^h
         \operatorname{Cov}_{sY+tY'}(Y,Y')\,ds\,dt .
$$
DSS 给被积核至多 $c$。对 $g=h(Y+Y')\ge |sY+tY'|$ 逐点成立（取 $h\ge0$）；[混场分歧域随机支配](ym-matching-overlap.md#普通方向的分歧域四阶比较)给任意非负磁源对在此混场的截断二点至少为 $g$ 场的截断二点。因为给分歧域后的对应两点随域增大，亦可直接用于 $Y,Y'$ 两个不同的正源。零场到 $g$ 的每项协方差损失非负，总和由 $Y+Y'$ 的 Lee–Yang 方差损失 $Cdh^2$ 支付。积分即得 (3)。[DSS 任意实场比较](https://arxiv.org/abs/2107.09243) · [Ursell 增键单调性的勘误](https://arxiv.org/abs/2611.09151)

在原格磁腿增长记录上，选体窗边长 $\ell$、镜像间距为一个充分大的固定倍数 $K\ell$，全部放入记录的固定正跨腿范围。MMS 与记录壳差给 $c\ge c_K>0$，滑动红外给 $c\le C/K$。可固定 $K$ 使 $c\le1/2$。令两个自由半盒先耗尽，接回的是真无限临界格，$v_0$ 仍为真实剪平面的半空间量。由 (2)，这些窗的单缝方差增益有固定正下盖，$\alpha_{\rm bulk}\le2/3$。沿 $d\to0$ 在 $h=s d^{-1/4}$（$s>0$ 固定）读 (1)，其奇、偶端口总权之比为
$$
          \tanh\!\left(ch^2+O_s(1)\right).
$$
这给整个真实端口和的强场精度。单个奇端口与一个无源面压强上界不能代替这两份带源总权。

## 全强度镜面端口的自避阈值

记 $H(z)=\langle\sigma_{(0,0)}\sigma_{(z,0)}\rangle_{\rm half}$，$z\in\mathbb Z^2$，为临界自由半空间的表面二点，$q=\tanh\beta_c$。若 $\sum_zH(z)<\infty$，实际端口必满足
$$
    \left[q\sum_{z\ne0}H(z)\right]^2
              \ge 1+q^2\sum_{z\ne0}H(z)^2\ge 1+4q^4.               \tag{4}
$$
若面行和无限，则正端口谱半径无界，当然也越过一。即使去除同点回跳，再用真实不得重走的接缝键计价，长波正端口仍有严格谱超额。

用原随机电流的有序奇边骨架。取邻边次序使每个端口的法向缝键排在首位。若一条缝键在某次真实穿越时为奇，骨架在该半边首次到它的端点时就选该键；此前已穿越的缝键不会重走。故按穿越顺序切下的每个半图前缀均在首次到所选退出端口时停止。一条固定跨边的骨架权至多其单边自由图权 $\tanh k$；将同半图各容许前缀求和时，用骨架的乘积式及子图比较，再在剩余子图用 GKS，至多为完整自由半图在两端的 $G_H$。对固定穿越序列可从后向前给剩余片一致上盖；首末片容许零长度。这个过程保留每条实际骨架的配分权。[Duminil-Copin–Tassion，骨架 P1–P3](https://arxiv.org/pdf/1502.03050#page=12)

从真缝一侧的固定面站出发，对两侧面终点求和。若 $s_H=\sum H<\infty$，首末两片的行和均至多 $s_H$。两个连续穿越之间的自由行核为 $h(z)=qH(z)\mathbf1_{z\ne0}$。所有穿越过的缝位置互不相同，故特别禁止第二步直接返回初点。两步成一组，只付组内约束而放开组间约束，每组的行和至多 $(\sum h)^2-\sum h^2$。若此量严格小于一，几何级数将整个真缝面的二点总和上盖为有限数。齐次全格在临界处的面二点和发散：由原轴慢衰减指数 $p_*\le3/2$ 并在该列的二维内接正交象限用 MMS，已有 $\gtrsim R^{1/2-o(1)}$ 的面质量。因此得到 (4)。四个面内最近邻各有 $H(e)\ge q$。证明可全程先在有限自由耗尽，半图用无穷自由半空间统一上盖。[三维临界磁腿下界](https://arxiv.org/abs/2404.05700)

定量限制也适用于有限面板。令 $H_I$ 为实际剪面后匹配端口的单层二点矩阵，$\Lambda=\|H_I\|$，只将这些对应端口以强度 $k$ 接起。正 Perron 方向的对称磁方差相对于剪面方差的增益至多
$$
    1+\frac{(\tanh k)\Lambda}{1-(\tanh k)(\Lambda-1)}
       =\frac{1+\tanh k}{1-(\tanh k)(\Lambda-1)}
       \quad\text{当 }(\tanh k)(\Lambda-1)<1.                       \tag{5}
$$
这里对首末两片用 $H_I$，中间改用 $H_I-I$，放弃两步以上的自避限制。任一 Perron 向量在两矩阵的本征值分别为 $\Lambda$ 和 $\Lambda-1$。若按两层裸二点解的极点取 $k=1/\Lambda$，真实增益仍至多 $\Lambda+1$。若从 $U_z=(\sigma_z+\sigma'_z)/\sqrt2$ 的正平方写法出发，$k\sum\sigma_z\sigma'_z=k\sum U_z^2-k|I|$，其形式单层平方极点是 $k=1/(2\Lambda)$。此时真实增益甚至至多二：两层正磁二点的 Lebowitz 键微分上解给 $(I-k H_I)^{-1}$。这在原格上确定了把每个正平方直接当作已制备粗磁模会损失的份额。[两层正传播](translation-invariant-block-source.md#两层真实-ursell-函数的传播)

若 $s_H$ 有限，越来越大的自由面板及其自由半盒可取到趋近 $s_H$ 的 Perron 根：先取一个固定正方形上单位二范数的常数向量，其 Rayleigh 商随方形扩大趋 $s_H$，再将该方形装在足够大的真正自由半盒上，由 GKS 耗尽即可。$s_H=\infty$ 时同证谱根无界。故 (4) 在实际大面板有可见的严格余量。若 $s_H<\infty$，同一个面板还能放任意固定个趋于穷大的相隔正方形，在横向距离趋于穷大时交叉矩阵元由 $H$ 的可和尾控制；极小极大原理给相应数量的特征值都趋 $s_H$。在这个分支不能给裸的长波面模式假设一个体积一致的单模谱隙。

## 贴着真缝的磁模及外部体源

令 $S_j(w)=\sum_{z\in\mathbb Z^2}w_z\sigma_{(z,j)}$，$w$ 是任意实有限支撑面权。对已全强接回的临界全格态有
$$
  \operatorname{sech}^2(6\beta_c)\|w\|_2^2
      \ \le\ \operatorname{Var}[S_0(w)-S_1(w)]
      \ \le\ C_{\beta_c}\|w\|_2^2 .                                   \tag{6}
$$
给定全格一个奇偶子格的自旋后，另一子格的自旋互相独立，单点条件方差至少为 $\operatorname{sech}^2(6\beta_c)$。每条法向边在未揭子格中恰有一个端点，其系数平方是 $w_z^2$，得到下界。上界对横向 Fourier 动量逐个成立：法向差分的平方模是 $2(1-\cos k_3)$，原红外上盖的分母至少为 $c(1-\cos k_3)$，再对 $k_3$ 积分即可。在偶环面使用红外界再作耗尽时，零动量由差分精确消掉，临界唯一态识别出无限自由态。[原铁磁格的红外界，命题 1.3](https://arxiv.org/abs/1311.1937)

取一个真实增长记录，使 $u_s=\sum_{Q_s}G\le C(s/R)^a u_R$ 于 $1\le s\le R$，$1<a<3/2$ 固定，且记录壳差给跨距在固定比例 $R$ 内的每枚磁腿至少 $c u_R/R^3$。此类记录由 $\limsup\log u_R/\log R\ge3/2$ 选择。取 $w$ 为边长固定比例 $R$ 的面正方形指标，$N=\sum w_z^2\asymp R^2$，定义
$$
 V=\operatorname{Var}S_0(w),\quad s_\Sigma=V/N,\qquad
 V_\pm=\tfrac12\operatorname{Var}(S_0(w)\pm S_1(w)),\quad
 H_R=\operatorname{Var}_{\rm half}S_0(w).
$$
有 $s_\Sigma\asymp u_R/R$。下盖由跨腿与内部正面积得到。上盖将面上的半径 $s$ 的二幂壳以 $C u_s/s$ 支付：MMS 轴比较给每站至多 $C u_s/s^3$，面壳含 $O(s^2)$ 站。上述 $a>1$ 使壳和由最后一层控制。于是
$$
 \frac{\operatorname{Cov}(S_0(w),S_1(w))}{V}
        =1-\Theta_{\beta_c}(1/s_\Sigma),\qquad
 \max\!\left\{\frac{V_+}{H_R},\frac{H_R}{V_-}\right\}
        \ge\sqrt{\frac{V_+}{V_-}}\ge c\sqrt{s_\Sigma}.               \tag{7}
$$
这里 $\Theta_{\beta_c}$ 的两侧常数来自 (6)。真实面磁度量迫使接缝的正方差增益或反方差压制有一项发散。在 $s_H<\infty$ 时 $H_R/N\le s_H$，明确由正增益承担。任意一枚与该面方形相距固定比例 $R$ 的、在记录下盖内的同阶三维体窗，其总磁化方差与 $R^3u_R$ 可比，和 $S_0(w)$ 的协方差至少 $cR^2u_R$。因此真实锁定的面模与每枚这样的归一体磁窗有正常数投影。[增长记录的选择](shell-thermal-response.md)

面模也是原三维磁场的 $L^2$ 迹。对 $1\le h\le R$，
$$
 \frac{\operatorname{Var}(S_0(w)-S_h(w))}{V}
                          \le C(h/R)^{a-1}.                           \tag{8}
$$
对每个横向动量固定。法向 $|k_3|\le1/R$ 用滑动谱上盖 $C u_R[1+(R|k_3|)^{-2}]$，乘 $|1-e^{ihk_3}|^2\le h^2 k_3^2$ 后，积分至多 $C(u_R/R)(h/R)^2$。其余法向动量用 $C u_R(R|k_3|)^{-a}$，来自在 $s\asymp1/|k_3|$ 的原谱上盖与记录条件；有界离零动量用同一记录的 $u_R\ge c R^a$ 即可。乘 $\min(4,h^2 k_3^2)$ 积分得到 $C(u_R/R)(h/R)^{a-1}$。由横向 Parseval 及 $V\asymp N u_R/R$ 得式。因此以厚 $\delta R$ 的层平均逼近面磁化的归一均方误差至多 $C\delta^{a-1}$；面方形指标可先以平滑权逼近，面协方差行和上盖为 $Cs_\Sigma$，支付平滑边沿的面积。先取格尺度极限，再令 $\delta\downarrow0$。若所有原体磁切向均 Gaussian，按自身方差归一的已锁定面模也为 Gaussian，固定矩由零场 Wick 上盖传递。[滑动磁谱上盖的原格推导](ym-block-input.md)

## 强场端口的最少阶数

在同、反场比 (1) 的实际接缝内，选一块有 $N_{\rm port}\asymp R^2$ 枚原法向键的完整方形子面板 $J$，其余面键仍可全部接回。零场分母 $D_0$ 已有 $\exp(c_\beta N_{\rm port})$ 下盖：配出 $cN_{\rm port}$ 对互不相交的面内最近邻端口，仅在 (1) 取若干整对之并，GKS 及自由面的最近邻磁腿至少 $\tanh\beta_c$，给 $D_0\ge(1+\tanh^4\!\beta_c)^{cN_{\rm port}}$。

实际分子中也可只数 $|B\cap J|$。把同向场的非负端口权归一。对 $J$ 内的一对近邻端口 $u,v$，给定其余 $B$，两端都入选的权至少为空的 $\tanh^4\beta_c$ 倍：GKS 给 $\langle\sigma_{B\cup\{u,v\}}\rangle_h\ge\langle\sigma_B\rangle_h\langle\sigma_u\sigma_v\rangle_h$，其中 $h\ge0$ 且最后一项至少 $\tanh\beta_c$。故至少有一端入选的全条件概率具有固定正下盖，即使空的权为零亦然。对不交的近邻对逐次耦合得到固定密度的独立 Bernoulli 下盖，在真空与同向总和中舍去 $|B\cap J|\le\delta N_{\rm port}$ 均只付 $e^{-c_\beta N_{\rm port}}$ 相对误差，$\delta>0$ 充分小。反向总和各项绝对值等于同向权；由 (3) 的精确单侧界，反向总和至少为同向总和的 $e^{-2ch^2}$ 倍。因此当 $h^2=o(N_{\rm port})$ 时，反向总和中同一舍弃也只有 $e^{-c'_\beta N_{\rm port}}$ 相对误差。该界对更大的外面板一致。

这一强场条件对体窗和面窗分别成立，无须将体四点下界用于面测试。事实上，任一方差一的有限支撑正源 $B=\sum f_x\sigma_x$，记 $g_x=\langle B\sigma_x\rangle$、$d_B=-\kappa_4(B)$。条件于一枚 $\sigma_x=+$，由翻转对称及全矩公式
$$
 -U_4(B,B,B,\sigma_x)=2g_x^3-\kappa_3(B\mid\sigma_x=+)\ge 2g_x^3 .
$$
被钉态在剩余铁磁图上只有非负场，GHS 给最后的符号。按 $f_x$ 求和，以 $\sum f_x g_x=1$ 作 Jensen，再用 $\sum f_x^2\le1$，得到 $d_B\ge 2/(\sum f_x)^2\ge 2/|\operatorname{supp} f|$。所以在 $h=s d_B^{-1/4}$，体窗支撑 $O(R^3)$ 给 $h^2=O_s(R^{3/2})$，面窗支撑 $O(R^2)$ 给 $h^2=O_s(R)$。两者各以自己的未扰缺口规范，均为 $o(N_{\rm port})$。[GHS 原始结果](https://doi.org/10.1063/1.1665211)

已锁定的面磁模拥有强的真实接缝二点通道，体窗也能看到它。式 (7) 的相关系数趋一只比较正、反通道的两个方差；要将[临界分块磁模的正常数四点](critical-block-magnetic-mode.md)转回全格，还需按实际剪面先验的四阶缺口匹配临界层宽，并控制致密表面端口对该阶的改变。上述表面积指数与正谱超额尚未给出这项四阶比较。
