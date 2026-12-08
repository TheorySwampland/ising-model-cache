# 用实测温差上盖首次转折

写 $v=\chi(\beta)$，$\beta(x)$ 是零场磁化率的反函数，$B_\gamma=1+\sum_zG_\gamma(z)^2$。令 $s$ 为 $f_\beta(s)=v/2$ 的实场，$h_b=\sqrt{6v/D}$，并置 $N=1+\lceil\log_2(4s/h_b)\rceil$。对平方边际分支的所有充分近临界温度，有绝对常数 $c,C>0$ 使
$$
 H_1(\beta)\le C\sqrt{N/v}
       \int_{\beta(cv/N)}^{\beta(v)}\sqrt{B_\gamma}\,d\gamma .       \tag{1}
$$
已有的实测温差界对 $s$ 只需从 $v/4$ 积到 $v$。首次转折允许同一差分连续缓慢增大；(1) 对此只需把温区下端放宽到 $cv/N$。在正则对数分支 $N=O(1+\log\log r)$。这里的 $\beta$ 导数一律固定无量纲场。[半值场的实测温差界 (1)](../../critical-3d-ising-yang-mills-transfer/work/bulk-field-temperature-match.md) · [首次转折前的差分预算](first-turn.md)

## 在差分小于剩余响应时保留热导数

固定磁化率为 $v$ 的目标温度和场 $h$，记 $w=f_\beta(h)$、$d=D_{f_\beta}(h)$。若 $w$ 充分大且 $d\le w/8$，则
$$
       h w\le C\sqrt d\int_{\beta(w/2)}^{\beta(v)}
                                    \sqrt{B_\gamma}\,d\gamma .        \tag{2}
$$
从较高温度向目标温度增加耦合，取 $f_{\gamma_0}(h)=w/2$，由 $f_\gamma(h)\le\chi(\gamma)$ 知 $\gamma_0\ge\beta(w/2)$。在 $[\gamma_0,\beta]$ 上，[逐键单调性 (1)](free-cube-turn.md)保证 $D_{f_\gamma}(h)\le d$，故 GHS 凹性给
$$
 m'_\gamma(h)\ge [m_\gamma(2h)-m_\gamma(h)]/h
      = f_\gamma(h)-2D_{f_\gamma}(h)\ge w/4 .
$$
在 $h/2\le y\le h$ 仍有 $m'_\gamma(y)\ge w/4$，且 $m_\gamma(y)\le2yw$。令 $a_\gamma=\partial_\gamma f_\gamma(h)$；同一逐键单调性给 $\partial_\gamma m_\gamma(y)\ge y a_\gamma$。热 GHS 界 $\partial_\gamma m_\gamma(h)\le6m_\gamma(h)m'_\gamma(h)$ 还给 $0\le a_\gamma\le6w^2$。

Aizenman–Fernández 抽键式在取任意充分小的密度 $p$ 时有
$$
 -m''_\gamma(y)\ge T_{\gamma,y}
   [p\gamma\,\partial_\gamma m_\gamma(y)
       -C p^2\gamma^2 B_\gamma m_\gamma(y)^2/y],\qquad
 T_{\gamma,y}\ge m'_\gamma(y)^2.
$$
取 $p=c_0a_\gamma/(w^2B_\gamma)$，$c_0>0$ 足够小；括号非负并给 $-m''_\gamma(y)\ge c y a_\gamma^2/B_\gamma$。$a_\gamma=0$ 时直接用 GHS。各常数在上述温区统一，因为 $w$ 大。[原抽键式 (5.41)–(5.51)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf#page=46) · [无量纲场下保留一次热导的版本](../../critical-3d-ising-yang-mills-transfer/work/bulk-field-temperature-match.md)

在同一读数区间内，曲率消耗由**目标温度的一个差分**支付。事实上
$$
 2hD_{f_\gamma}(h)=\int_0^h y[-m''_\gamma(y)]dy+
              \int_h^{2h}(2h-y)[-m''_\gamma(y)]dy .
$$
因此 $\int_{h/2}^h -m''_\gamma(y)dy\le4d$。结合前式得 $h a_\gamma\le C\sqrt{B_\gamma d}$。沿 $\gamma_0\le\gamma\le\beta$ 积分，$\int a_\gamma d\gamma=w/2$，即得 (2)。

## 选择首次转折前的实场

Lee–Yang 核的 Jensen 界给 $f_\beta(h_b/2)\ge4v/5$、$s\ge h_b$。若 $H_1\le 2^{11}s$，用开头引用的半值场估计 $s\le C v^{-1/2}\int_{\beta(v/4)}^{\beta(v)}\sqrt{B_\gamma}\,d\gamma$ 即得 (1)。

其余情形取 $h=2^{-10}H_1>2s$。在 $h$ 到 $H_1$ 的十个二幂区间，差分都至少为 $d=D_{f_\beta}(h)$，故 $w=f_\beta(h)\ge10d$。从与 $h$ 同一二幂网格中落在 $(h_b/4,h_b/2]$ 的点出发，直到首次到达 $[s,2s)$。这些步均在 $h$ 以前，每步的差分至多为 $d$。至多 $N+1$ 步总共产生至少 $3v/10$ 的损失，故 $d\ge c v/N$。端点幂次保证 $v/N\to\infty$（也可用 $s\lesssim (B_\beta/v)^{3/2}$、$D\lesssim v^4$ 得 $N\lesssim1+\log B_\beta$）。现在 (2) 适用；$\sqrt d/w\le C\sqrt{N/v}$，$w/2\ge c v/N$。乘回固定倍数得到 (1)。论证只使用严格在首次转折以前的二幂比较。

例如沿一列，若零场测出的温差满足 $v[\beta(v)-\beta(cv/N)]\le K N B_\beta^\theta$，$0\le\theta\le1$，则
$$
 H_1\le C K N^{3/2}B_\beta^{1/2+\theta}v^{-3/2}.
$$
一般热微分下界只保证 $\theta=1$。在 $G_c(ne_1)\asymp n^{-3/2}(\log n)^a$、$a\ge0$ 下，用 $z\gtrsim(\log r)^{-3a/2}$，上式给 $H_1/h_0\lesssim K(1+\log\log r)^{3/2}(\log r)^{3a+1/2+(2a+1)\theta}$。任何实测的 $\theta<1$ 都减少原上盖的对数幂；目前仍无保证目标常数振幅的温差上界。
