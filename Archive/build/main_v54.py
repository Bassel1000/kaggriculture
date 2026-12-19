"""v54 High-Yield Market Agent — Stanislav 11C/4S economic engine + dynamic race-market controller + continuous clone detection + revenue slot ranking + front-run debt tracking + safe endgame liquidation."""
import base64, copy, json, math, zlib

_SCHED_B85 = "c-rk<TW_0La{MoP=ELwJ*~y#7=4Oobj11XcVq*w{0kT1WVDm7^Taf=A+2Z9RySl2n&nL}g=Sc)bemwWnU0q%M`G2qe{imP*{<oj6{`vFO`&S=6T-`6O{^O_r`nUgnc;n&a-+%h~KmYbW53fI8ef#OJKfb@aee>z{$E(HF?z`=)hrgTq#pkQ<-rjAm&R%@^?1%04&BF)3-@d#3;cD^X;_dzSuMcm(`r+;OuiicU<HL8`?fWkezW=|)S>xWm{`05z(+`{)`uS?N{qXVYFaL0R_wl={`)Sj&2c5cLJ}4c7i(mNm)7y7%eta0skDtDd$K>(*r+N*2_v-cb*x|FsJpAj2kH^9F9`~m&1ApGvS0A@`U%!3vJo1#+uktSKpGUrZ`0QX;$N+cxL<ah}9CY8}_#RsDxK6%4<?G{0!y7xae_U;tKiqz@XNe4NoUQ$Xo5S1a99YNxB*pQKlcale7);m`{q=o&@$9G-0)D$QDZkk*w0$K8=<*hucIa{Xo0o%e6<p(6Zh0>{dj9BmpQ4L3d-i1)mh^tJ&RcLQ9Vhkt1$)TtyLa2yAAkJQ_U_}`cW?jo>y(VP44ib0rp0v^+VJZcr(V;@&3oEg`>o@gAJm%g9|O+g!<UaQ<c?P(79ZI<;^SlFaS~5@@DR}Y(T2$(11D{G$eX*{_w*r;zrr8#_~QJ0`>=iY#nPX2_{$-M4!5;B+}4>Xdf0C0_u<jKy8Nlf?(+?E`oZ`+HMb)(g!~~~Uku@gk9V(j-)`^j{t7M$(7D5mUGC#JcFqs*?mFwlZ?XRn|9a2vVBZ)mxq9B6UGQ?rRaCms)TMn~ER$E^hI6+ZxTJcw9lM>vtHBHXi3YLbOV48Z91ft#_MV<g7jL)55cJnD6~ri>e5eW{L0!4igE~&#=~$}c0PL2p44QM#H$aJwMOC-b^z8L4kdjT|nKbZxtK7Qt++hP2*ydn9gl??wf1Oux!Q8Q~X}J%c*Rw7(%yz8{mzH@KH!c`-{LeK~`Zlt?Yi7_GSMkNSn`X<z!AP!Uwa>ikcX)}NZr^YZ*RDDAAU&-NQa!zrgGH@@{bgf3hTOWWG3oica4#5gQ^N@~`a-T)e?ZJDc7L%vnKzg~56^SKu79Q0z*F7J$B6Fh+nseKAAfoOg_0k`?`H7d`Mv2Gk=@G0$o#;{&B!jFnJ(%|pzgWG>M{`au!>*Z{bev_^)(juWf`CK`uN}!Qagr`<e2V%wiiNGgS-E^$qC<bq$hV>hMbnJ^d3$E8aAEbQzPN@bb|by8DUo1e7olIQBJ6U8n?B*LVb!(AU+x==v>gxp?y4V0s{ove+h1a!gDU~tLyX<-WwXzdkxqg*Z7)tUL-E|dISkym@a8Q++YIei{?e{n*;Q%r*P?;T`IZz-A*y;&Qs0I{Jrqu{G-)Ptd-{EOb=dw41;sIIYYH@K)mwP56l%gI2tSAz&G!7HJ`_G`}iX9rQ-*sw-t??<9Cl19zrt4Fb(va*!aSI1%Bi5+wxU|vtYIUxIV^16zR~!Ifos(ysk?j`)KPN;gVA;z*{~kq=(YLcfeRzcpsZSR<iK;Fo~H|u)~T?fFqL3{oLJ;OrFb?xO&2#521rL<kX20^~jpB!7FUhJ|`7qF<SttYA{Lb<z$O+{DK=v<96A}P>7ZhdaDt1z-HGjwZxh>Sz>>1hii!T63n&*iz7Lg4O|rm=xld;`*1kjWPQ1WrNo7Ecv_W^uy0JbukzR)Cx@md(T$0jgIEj#wt?GmT>HoWC19i#AUT_*<thVoqFX|PPzD$FVoG0TEt@u9HV>nL;T37e3eVrBhEg1lL}JWZ2G*oe&U8lO0vM0E>mlrm(@rkM-o6gtwQ5xyGRe|;a7*7@6|Eh*$;fQULojaW%#G+hpJe%vAIgthBLnC$>Op^~1}PNY?oun_K{Xd$l(II|w(173DVhy_dbib^hwjtO^BC;OF}u3&W%vTOV`^G#!`T}?-{AnpEf0){*owhipVQZmM<y~2FOPuX1VVIj(sSmqd7X0x7(1wo$&Qq%JdDSdnKcPzI=TbJ9H4m4#07)U(C1l1Nw?+9S}W>g$l_l?4boYk#+pi8uH2)mPb*tu;B1iGz)t!d@@PneyAVev2Oo3D3n(<b_qb0CvaSNgQ@@DWir!wr{4Bfd)X@I<7@rR!CxF`*j_`R8NoWBjP3;|tG!oH1gIUN!o`qnYBOl7knxdrDl<{#s;KH<l`2q#i2xjiekfF>&&6hmLX_OO^8ZYZ6<rgiBda~`g#l2F5kdWHZv&4z;zzY+!0$@4ut*<@X``RW5xJfPXdICmH49>O;bQ8xzcd_|73Cfe*O3i0*XLK};!d5NVR|@^Ec<i3?!$6Fp&)f$Ql4vxvIvtnaaaN~TC~&A+SuNn_>={fxnZ#K}l#TMlA7Knn+v3no(k&3dOyF=aleLkH72GLg<kJH|8l-V$&#>2{G1JiE0EQ5Fut)zX{V=#t9JsfWgbY|jz#2O>1Di)ab>xt{f!5f`)yeVu3Tu~#Q<9|<BVm^Wp&BcRYOQtRU6{o)rYaVfS;TxVNksGD&gbsUf@H#R)s{kM0Rsggy=F>Yv*Y|HeJ)jN&&eLVoShGzMfleDLy20O47!0Igm2m|!F8(gLb1^3tQ=3Z)Js4?68)RNArYPde6tnaiyICYg}`v3{zB()^|>#{;qt#S5>O>nn*~X!DiXA{^@yf-YNI0T-e&C(3(~jVk6(H7_FtfZSzCwrN6;|ni+P;1PGxxvlxZnwTh?ZcX-M%XiUeukRr<MI)&YSN6o7wG!4x<R&t~sSSEDc(QG-;a46w)tI95BUaSRYA+@p#`?))e?6RDxvN${i`R(KdX1fmvXV;_b-g-I)r+f>+$DsLpYI5d?<_Sf2oSSU|vN*=l(A40s?p2fIisV4ylhU;<@F2-kB$^+qv*3$P`CU>>p+|1P96sRuD6Y@N#zObjCTss&u!OoKoMd*Zs+}i;}5S@<TXUM#?5-ZlY21J(+%Xm?=Q#onEOH48+u!9FIH7CKz>~LT8OnTHRnprAMS1;i<FqylMGBImt2w{=fkS*8Q&ME}s&fBeETPKyLhbAlI0OcY2ge_nzS|`>1oVjuAjbL_xAv*SgD3&HkQOu=}?e%!Ab|Mf99R?nOO_1qi`LOgdfE;AhT%(y=y01qfvts+&FcTO*G|Z<(x8=KgHzd3QoG&<rr}>HvqYIzKP|_Xnn4PhZJK6^ZBdDQ4o~^c_$Of57`8r+;CbySOPrh|Z7J_mTqc;>~w&bcNW6l~c*AB~Wq_<HJ_F_Z<ggVkL4_FY<%z;)y+zM#TgM-M*vYc+^%%FCHX#_|_V|r{QJJ8S<0qBHMHj{%&Z|VAN&2mpnV7kVv98NnhwkF*B5C{kHSVh(xm-GNVz_#nz&X-aXd`3o%S9Ubg><dex!bsJVCzfV7t}g;Igo{pIL?Cm7K=NEjP#N#JPC2mX>LMt~@fqQ0ZUI0ZPvBva?ruNsze{R>;_9Lu$zBO0G5m<0W#o)jgX~fe3YX_vU!DSZqU*;t(a5L_*_nVkR!R~kYLJVvXkSBoPQ`poF^yL5zzmFQs3^nVw7v4Ew$)pEM!?+(4ueWgi0?bnsjbY3vn{H5ZoxX(&!XNAvDoP3%d>6{?v<4Xx|z~%>re|y$!WY0&PlGLGo{DyuryP=WSlV`E=3*C@E#huzxLHuiXSUjY%8@dV&l<xPTBz8f@_H5jh(wr@s(r4P*-@CE^`jSAOtPu)+8;vIn}IB{B+>k9`x7;h>d6zH?PPAKivzdhJO;YAY~i7aFQ2+WjX4=Ld<fFoA5OSha%sA@kF5_)L1J^R5O(B6Pf`A8L)Zs(!LF*FR}L{HXYh<x~ueEnbja|r~fltRv$m4Ib>z|<$<jdjxkb6={`<^N4NGcQ{a`{T0`onI>0SqV&Ea=`8JNOsu<%s47GVaLXw+$;1iGp&S#?~c5ZbJQyKN7<BDdNAL~X@^)+v`gLeU;u}1m_C+Jj#Wj%lj%6`VnoaNV>KA`3ml|%it>zu`HU6I{RWFKYWD1*cFriUCHwzDWh4EtIm)w@m>6WSrndxWW1+V!dm;i@G?)2bA;ZC6QG_W_Wzln!MB2wpxi;q78d1H3ivGkgB%7#+u?65u(`?D9E)h~mWv{1h<3Jw+$x{IRSVg<fkd0~a1Q_5vNfb3isP1=2Nr3;WZ`;PEAC86?j<94;N@`W!t~6rMxT$mVyXd_7B$u>)8!kli*Fp77KM#z;QA)JVz$-RJ}n%kMpQ(Uv+`bZffC*@#{vnT%4o+3(-J`!isWh#IkQIO_v%Im1<LW7{K&10TmbwvePth3TKK@b52}fb@j?6B>Ee8pnnt!mKP0;<#t%btgD5K*(qhXx&XWYTmGzGuKB$v6znbz(@qyEcr54sAZHq!Gl|jpAJm3Aw#SV3^15xrff8p)#8#&=BkI|uRPu!Gd|ef$HVjm%G9BY!_1Iqa1*@WkDtoDn>iT=Y<IA{>mEO)&LfyJmb)zuUXckvQBo@+>NnMk;xpDKYmb7RX3GGfGC)>aW8kq9$Fwo=+Cc6+fN^HMJ|(F{#2fPriJnv?x%+{;1x7Fh1-fI#^UqPxIafR(g>&alDk39F8fc56Jmu(0unX1ri5HHqH0Z=~K;D>~-x04`%6i;9pI1GTM&w2-ovZu}p&A}R4fLOtC!o%TB9v_cLv+&###>i$1p%1vj2Q{a*J9dU%7QV8FWSOU$jA1SOC0Y_PKuKdUW!Nd{oI1+zHO{i|C<=(-23)Xd_NTDZA|WeH|W#0J*;*cb$BSe;YTt_WJw6`)4U!t;6ID=$a5Qn7(QOT=OIo)_NbczBvF~Vx|yVY0Zj5)3U2w~Lr@12Q!WP4TQ1qi+wv7o6f!BrE0W(hIju@bDw!jzdRSy>mZ$(H3Zya#*cZ*u8KG@cIJg<B1^DFo&R`y1vWMpp-l5eoyn=|J?KP4LQ|Y!4HwF}#@q*^f<3k;cflh-|{0L9htPdv9E8Ay!)o2;MHV%hF&|WvmE;@?BiqnBnqtgi*<<NeTU4B!NGvz~wJYCROlj=kn6}I#v;T|4eM5)v0Z$>qeT;U>OE^#72?KW^X<~*0v`v*0L<^8WDjbTRhRFS-ppd}taGYG<*Ey%TvL#@-99wk>${vzF^4lvbV1K1L)D2;=}>RQ^FJkNo_r^+vKgl_Acq;Bd%B&1i<#gqQBQ~7iRE$DmYBaDOzv}bE8-_}G;)5a3GwC2W7%K*4*FUNMI1GaRJB$Bt`@;$slxCJH6O18#SwC2*4Ck_B@^Z5)}%Vseb_zOG&<mE3bWEX{dF{k%&I9G-(lkOo#f;x-vqPr!!3$%v!7`coPqdM*pf5lX?OLsEM*phdI1UR>vJRjG{;hlLdKmbB8O_bBZIN!)+B(>!9$GWjJe~hmUw#Kdcr<70yoJ_HXsN6qN6U-4>X*fKt9pfejCw{T)5bG$$7BjSw?29Gn8+&KiCtOO5c&!9#>3ka+;mXe^_N0xnLj7`ZKpYC7(J)krfG4lQWC_=c6o4hpPcc|VeR>Es=S*gTC>+%=VhBdAeVU74sq*VD-YF&XAb1~=5F(gFaY1xZOIl!@iOA(8$xz%l08V`8_W3<)Z9sHot>LP*iD;2xri)O*g}sw3b%zfG)@qjzWWaDwEW=SHOq5|C1(?KBX!`Bzakfy5U_<MU#!$xU#~Q34Mp7=D%Pt^4P8G84WcWc(<fTBGmvvDx1dyrR(TY^_qn?6Bv^Aic^UjqWS-&^}Gt4;R?TT930N*#^NV##Gg<%0b!;s6T!(j7-;-OIZw(c#W3=Il6`M`qLEA1&--X5ul$}Vgd!X*%T4LPshTj-}V=fxCPSF4BJ&)uTfegzUR{8@h!XQx9y1dGEf>!RutM#QAJVrIGM&~n-qXc^VGM1=czJwa-draCaC%8mBUv*|kpc^&TJHpJvrE1B>L4`HS5Ot+LVMWihC6dV-TYA7n20LeK<xj>*UUTC$Eb~mgF#Kmc1<EXeOBTUqxukQHeD8MPQm40M&gnxT#C`1gWDt=nkMS-a>iyU>Ct>7|UvR;0)Qx!+V8Hzcc4MtEo>4#%59%;}Ky|6gWwSLU1c;S}qpt)>CLd;^++>kl7(xl^9O5LGuiL|6@I<~e0m7IOzWsJuLOI_B1iGoRg1`S&4npOrW);d2!P*#?^J*!-?RE=e{q->5-CpS^gk~EEIkAY!UF?9-uIew-QaV@bPXrT?NsDrl&ez%d#5H~RQAT5@i;EPlvpi8}pnF+>>7vR5{k(O15Hel>bCW7UuAQb=_b->6Z3lH#!@(?Z)ASt3)5!fh*zp$n=`3shJ?GR&~WOoYsBTM1fOwbuqdRlhq#xT({3J?wcfR=iU27@VB574h<#w}|v^{g5Jp(uBXc)PmN4mA|bNI{l&%gISMny%EPO{^{K(5jJ~D`1pv*f?ELG1zL)^p?1I)&M0RzrQZ#k1c=A`D24XP>!+YO3EfWvPz1<V=PXM5uC>!KtyBoHI&N}QepLyQAOz<G=xq*m=0h{#@0lKyp80W?9&Kc8V7PKj}nuhoe&_n-j<ZCE+rzvCY6*P?D1;tR4-esImkB1wX;i7n1m-KY+=v}eEnC{6#7q3>v=9UQ@Dni7=*bz`iUU6gBb}SIQasg4qQuSLU9-VgR>{m(DgAcS16j*!ktg;ClVtq5f-+b9Zlw9xI1PIQRy)V5wQY2OjOHF``fgslz4T}yspFQ2BV(QWk%~KlVrnq+CY_&N);=vEm2^}02YkAHtovJHK10dim&cV<QkiSYu-@_pQ<IMWAkm~iAoNri~v@US|fexv)zcYudbZnaHkFa(=2HZG}11V#8~+*q!V1%NvAtfO^uLAV+1M}RxPu>!PfOiJWMkwPpTr9+_esIGtyT?45r9L%)zn>hMA&67AENApRU6gq)+>%3v>L|I7hjJkYpouHH_A?{%0l8DkDe61gpH_l&rjtEnT$oAo6aNsEpcA`P&6Oqrn*Q)b_nJM3u5k);02K4$l`rP=(@5S>n=V^-kQil4`~DIJ>s8_WLN2PpuY7a3v}8CJPFz;R)HOx9C*z)>yWWwO@1shPT`b1;NT-tyk5irIA%t|7tG!9=#6_3*+1n`DF(U8zDXM%_`wLGELI(zHXABpjbGF!YCOw669!UqvuI9pkhoen4ERN&TVb;p_oK(p;TQ`g}h#<-M*&LNm;@0M8|hceBGu;dFgC4t^(V54nKBl49N@M&JY&z#)EmMwyopwqbzv{BK*RxUBIvLxQ>^;?)3nL$}4|s-pyJ#zSJ*+>gzJE2<=`=drNh0eGCu^7KNx015YPnkz2?G#BRE5Ds@@pJ~8vWl{r;ABofe=5U;?DKrR&%#8;-UiQ;Dr;$(;XMj2BER^->Bck!ktfxcEU;ne}Q><qVA0WWqb)Y4LWsz})M1yB|zCh7hRSa24X%CP5I&Nui<>9R@EZ7Pnsl3dMy;wg%sVecFHv5uIFg*Xh?1y(`R43sJO<h87s<$b?`FrHupO>MmtAOY?UlTegXSWi{*YH?>#sP@Xw<J8Hb$S5nAdII-!Lp6(vp`4vSGNq<gI9|vY`N#ujbT9yldkf<HuN3EN+)dF*;Nz>rqtYmnDJjgi1t?DChhAhnhl-feY|lDDYlR6~aq-YZ{evHW?y4n4nbg{EYRXf-76f5=J}9LuT1V@F*tC#N(j4V&;K7;%F{yE_;phf$C9j8}q5w8j&dli%;in$S-lh@p7^|0pqLyED++Ma-v>D{c3=^}s9I2t+s>BkNoN4;S&JlD4AX(;fkVrYjwYXMxvYP=33dWc*+`E-R^d?;}QUD%5GcacmljjMNIUWM057yAMl3IIb`0rV}o5e28vgxEd99DF6x2x6PtY8bza9lp86t`0N$;+$TcTA~bTr|SyTA=`gD9o*iBD3nwh}=JW_=`%`jToY+yj}>ZZynW{TIjH~iz~IOb->&xaAj7d@eN<Kp-rB-kTjx@<V>lh+|6=T>zH%jGJOY#gwTf?se90un<`{wB;6*3eT`kjZ;6!D1cJtU#)r3`&Z{@LrsUcYW_LYLU=*BmEy5Cw*`fsUFkJ+SWyVtyrtiw4bX!B2UDi7Eu-P+Fl~qxpV|72Q^vEP-y^0xzOt0bWX{nJYCqst<p4J(xm8&gLkdHc*{E97AccF1)zu1>wXJMrbe;SoOr67d^fGr4`wHZ%rgxCu)Cngg|O*=vWWf=PQ-R%#Bs@+{z4S4U&D&i|yCu^_4ru1z*YCE`~1397`wWR4v+oU>e3pW_z-n{d=TKFtW3S$Z#M07)6{I8C1gK#f{5J41#sle?nX|rH`U&ywXt|7Wp3qta%MA;<jBx+Kon5l{=w<G4Z9$oNk1swM&I1u94xCOebx&K3|%qa-iM<!!zW!VkkiR_yiuxfO=kykY)KBjRp?rj>Jr@CrHq{T%`t|*J%lfUfctg$$Cop;!(=H4U2xnwL$g`_L(A|L=)DW#BhH;hqJ;V=kEi;78<OgW~ugvh5Z-`u?gYq(}(`9{FVZ;-{`Yc5_x$IrSvax9CTEpi=mq8iOkstJW#;$kzh)_~*5)WTIr1-+-&u}?t*SBg(oV>UTsdwg9%<2*EQON$#AZ$qY(@8p6}w1#of5;9i02}Ba8mT#+juI0)~uupznPs{TI<4|W^5MV}@&k@%=D^p+sP0n%2%{G6>H_KwpA4$&z6A{XRC|6sZ`&cT>wGSv&G~NqzB~rw~i+9eY$8}>Me_rjfX2#b>61o_D4c_~qPT?88h8f8wzi^``8Hn9etui`+Q64{HybWq(Hlr7^qm42Kf9R08nU)(9jgbOfr3$4tbJa!o2GQ>_BKwo)fbO;x49ufZ%~6_B>YK5sV!NJT(Jb}kn}mW?_)om7e-V{4o&Q5D)B<kTBoP(T$wpEWn^I&H!Bw0=nnaRt08lEqzkaz+JySPPux(`_P|>lN5UEo}i1J}J?N1}EtX(3rcqpgP48a{89kKinQ{^BirKP782JSg3*iKbn3b-8ER|J$xc2}ZGWl_+LP;FZ;OqH4B8h&gccS^@7%v*uuyF6u4+#BPLJk8Pd6Xt<WM^K+i-IYOsFb2(<9;ruo+!QVHP5J%VwZs_z0_`v-Pc#8hI^tkfHVAaCBYHZ=vf~<GjQRrb9*5ktb7c@r3X7!&W+{`!ZsdAwgSjox&sR1p;FAQOos}%S<Rgxyx5UD$jEzi+E5;ke1&!7QE?`zQ{s+?X;%R@YPOjj})K@cdBp(^M|CG$^i|5hk+Eob$EH5IujjJwVBSgF??_Fr6WV^VIK8@B$B+l<;ti^((<T>)<zT_n*s$ZR2iYn|Fn6o_s!yMHWLsOJz;z3vA?6`tHm_P6$k&*k1fk!Y<g;8U)f<?dvUkdX33QuOSMh4<){qX5BbW#^*(ZUXx7*d2*5FMkW(7e-r(MC%e%;#sC056*<#jk0Q2-%jbVCQBk(J<}C;~mztk_)fA;5!w0X>bw2tsfVM+7AYWYrMuI0JjX7v97=cxFTwA%v|fyE-LJHZZ<JMmsd@1Xh*QkWM*sEbMLdP`qd!ojBc;upp)}o%5%LK0}XWWm`hcrz^iPpZ-10w?-sQbd~{sEJ|;ni12BRfJ<ND#mq`Z*7%@|rF>?W-4T57}ZL?B|RO4({sCH>`Rl?pdl<MG_2Uas@V@1e}qI^8&W`b<%eD^;g+3uHs;G!4ygjs#MiiU@fGm_J?OnzE)5gtaXuO$O!FWSbP#}{#xkx8y!TQI_zk3{FQA^z_;-sOC;hN^X4Z&_Kll$b<A=A9XgqCR^&(7ECawn`&AN<omG``6z31exZovDCsElVh_y<2Hh39IG3NdlMbKITX!i-WmnBuCR0rk*}wz7fGwfOXyI~iD$7ECW2=YS%-3oI%Ns(TNG3?r?iH{(rjRs(CD$E{4#2}l9ee!BGaQ>SU4r{nEFBU=S2C{Kp2T!#*ozV0eC7%Ig8XUQ5Yb@e_7(9ZW*N7$fQ1xUr8|%U*K-75A8t5;)$2Eq75PAfDbu4_p#A8DSbc_LokC&S=c_amr3V{B7L=tIck1$zHf95a@l*qsT#?~kNInUhGv9FTuoOii-oVVjX_LuAl6MSLGdK(7n2KX)0WSBNp^0nGZHb)>Ci+_>Dimk6dyO+Kb@VI(?c=V5d3{H%zhbotJJ*--g+!fze;4Su8UZga{<mPjKu_-EUm2c;fAte4^E0+Eyd9UK2gglETA=g%;|7z?U$D>L`lnqD{@F}CQFiBerOnUdBPXI(AJrJ2<VPEdi3+^9?6PugcLIA3;(B!FASyQ!Kl7)3@8bP);`FUS>|NuQ3M`@fD4uWaxiN$b3KOGJhd=6LK36EHodZE)+Dyd93?ZkY8cy4U_7+0c_mM0Xqz#_ZqgeM%J3Jc=k*=Ew-U#un#CEWr6Y4!sscQRteH3VN_cX|h)|Q~lr^n3?E;;N=H^_*U!8CO9Kd)2ur<59@5!qn>h>jOU6@L<F0n+zD}3*6A<&(J8^=3^xf&pe&p2;hK9L?<jl`>}gmg92PwGJOoSj{*4d0?HkC8FrFA62H-ex?Xmx-hNA|*3agCIV1YL%(snW{Y07G=8H<uICY6;`W-UcXGT%MCS><<hElxsz2X?G$70qUvt%SUw^vK+ypEU?C7dXat}wul8(Cxp4+O_UhW`KRX-4TNOdNSR=utKt_%z4O)PF4`<OtS1RxJlD}o}M`QK&f23lpUXe+jk*_n2J?3MZ5jkTGSFcF;_DLaM5%jbRw(+Qq)vv)quK2<aF0L(-K5M0iUMbgz$LI3sun+M8&bk68U`hZ>e7<_wSC-31O@j`}ZMe*YT?3XYs@2oBEcRq}P4^4Hf|E^{`W7E?xUO@j1}sb0BXZds6q`S2C4A}_pDAU+>3B}*e8^VZSh-h|nCR3*uTEXop^+M{l+kC^24uch>HHGaS=|yt4KAakIsse!rIvsmslRGUkys_+@;M&I`P~|-!RDcbGc4xmZaxjac2!hX3X~lSvY>o5LF*;=n=?JVGd9k}w`It{uDQxmB!T`JOYXSbDkZgd;2;+ZJ2Fp;Ign=VB;liXI=V8#KBN*W^_3zx66dz&VmNAdi@x+lubir9z?4&CE3Elq<y2Px0Zba<M_W0|*>SPkHjAQCsmD0ZfTM||RAmQx<w{M3$~>1k0*ThBr!+!f27hH1f)CvkQbGS<pfU!kmbjCXcuny`Fk?WxaFQkZ1?GK!cl+kk>yP9*Fe9nOJZs9QOfSirg)@|)Tu#oWSzo3a;CM>1lT6J)kJQ2<X$OXUWUnr(n;79iyU$#ZRp4M$9*2&3f?dv1qtzz?7^p>M$;?x+)frUD5|cDpO2yo|dh|+NA3+#&(ao{GQF@$PuGtYmYNz407?K?5psxz7X;VOq)@GGjXZ$Ffu`(;GRUp_*RMUu;|ENon7PeK3iYS;*17d$GjgB!2p`v7OhbmDsE+9A@SbqMlzK%PkVG@fJj%z&B%)_F_*o#m^_D)7~OM$r?>!E%CO<4x6>>)c2JQ`HUV5K~PlCbpFtorIQz1X^VDgh!IRN<t&ZHaH&$Jo}Ds;&(1b%8NjTSeV5OC!D3EZn&f$eYKmW0i7>^OR%u8=gFzQ^r<Z*4;~+#<;w1(K=0r9s@nWyj*;UhQWCCS1|H%1qxzbvHqM~6wgh@lLxLtGjp`~Ook)`zm|Qj1B*Q}4z)#Ga43Kqml`NUajDWrff&@#NCQXD-X@rbwnh!kg)<C7EX`-xO7F(4rO0w^JsD{+9hMlRPppyI7lN8W0R^XMs==0ip4G<lQ%y-r#_;xoZ3@&h1x;qG4=uS5WfZ5g1$>F<lhX6nR<BQ2y}5)f8v@v1*#hC*9YvnXU$}>6aTaDMz+0kz*{dmOFO!B-XT|R6){HpQg}XqvH5J2y{bY1Ol5*tc5tjU&wO)d)3~B1*(o`Yz@E+x-KY=vmL(4*-D`fP3CP`d0HsRlOcICN+eV8r!TXI$S8Q%tANq!PZFHY{Erl;W#ue^;(zn7&CcMU$4*vE1p0n($-uT?q4ujpy8x)q=|$Nwog$zsZDbtBDryn|02h1}44-xxB2Ij=6}+{zEr1rig7R|ZB<;J+Sz=%t}QjK-~{RlFYoG^De<fJ1s{{c7XL@mUKgli?g)zmCiI#~8N8@c#b+|2!ov"
_SCHED = json.loads(zlib.decompress(base64.b85decode(_SCHED_B85)).decode())
HINGE_GAIN = 8.0
PREMIUM = ("MELON", "STRAWBERRY", "MILK", "WOOL")
DAY_CAP = {"MILK": 16, "STRAWBERRY": 22, "MELON": 12, "WOOL": 18, "FERTILIZER": 16}
FORCED_CAP = {"MILK": 4, "STRAWBERRY": 6, "MELON": 8, "WOOL": 10, "EGG": 16, "FERTILIZER": 30, "TOMATO": 10, "CARROT": 10}
PRESS = 95
FRONT_H = 1
BASE_P = {"MELON": 250, "STRAWBERRY": 120, "MILK": 160, "WOOL": 200}
GLUT = {"MELON": 3.5, "STRAWBERRY": 2.0, "MILK": 2.0, "WOOL": 3.2}

class SL:
    I0 = 10000; FLOOR = 1
    MP = {
        "WHEAT": {"base": 25, "T": 400, "below": "sqrt", "bt": 0.80, "above": "log", "at": 0.20},
        "CARROT": {"base": 35, "T": 450, "below": "hinge", "bt": 1.00, "above": "sqrt", "at": 0.70},
        "TOMATO": {"base": 60, "T": 200, "below": "hinge", "bt": 0.40, "above": "sqrt", "at": 0.60},
        "STRAWBERRY": {"base": 120, "T": 100, "below": "sqrt", "bt": 0.70, "above": "linear", "at": 1.60},
        "MELON": {"base": 250, "T": 300, "below": "log", "bt": 0.20, "above": "sq", "at": 3.60},
        "EGG": {"base": 50, "T": 332, "below": "hinge", "bt": 0.40, "above": "log", "at": 0.20},
        "MILK": {"base": 160, "T": 122, "below": "sqrt", "bt": 0.60, "above": "linear", "at": 1.60},
        "WOOL": {"base": 200, "T": 105, "below": "log", "bt": 0.20, "above": "sq", "at": 3.20},
        "FERTILIZER": {"base": 100, "T": 200, "below": "linear", "bt": 0.40, "above": "linear", "at": 0.40}
    }
    SHOP = {
        "BAKERY": ("EGG", "WHEAT"),
        "PIZZA_SHOP": ("MILK", "TOMATO", "WHEAT"),
        "BRUNCH_SPOT": ("EGG", "WHEAT", "STRAWBERRY"),
        "YARN_STORE": ("WOOL",),
        "ICE_CREAM_SHOP": ("STRAWBERRY", "MILK", "WHEAT"),
        "PET_CAFE": ("CARROT",),
        "SMOOTHIE_SHOP": ("STRAWBERRY", "MILK"),
        "FARMERS_MARKET": ("WHEAT", "CARROT", "TOMATO", "STRAWBERRY")
    }
    CENTER = tuple(k for k in MP if k != "FERTILIZER")
    SELLABLE = ("STRAWBERRY", "MELON", "MILK", "WOOL", "EGG", "TOMATO", "CARROT", "WHEAT", "FERTILIZER")

    @classmethod
    def shape(cls, f, x, T=None):
        x = max(0.0, float(x))
        if f == "linear": return x
        if f == "sq": return x * x
        if f == "sqrt": return math.sqrt(x)
        if f == "log": return math.log(1.0 + x)
        if f == "log10": return math.log10(1.0 + x)
        if f == "hinge":
            if not T or T <= 0: return x
            u = x / float(T)
            return u + HINGE_GAIN * max(0.0, u - 1.0) ** 2
        return x

    @classmethod
    def price(cls, it, inv):
        if it not in cls.MP: return 1
        p = cls.MP[it]; base = p["base"]; T = p["T"]
        if inv < cls.I0:
            f = p["below"]; amp = p["bt"] * base / max(1e-9, cls.shape(f, T, T))
            v = base + amp * cls.shape(f, cls.I0 - inv, T)
        else:
            f = p["above"]; amp = p["at"] * base / max(1e-9, cls.shape(f, T, T))
            v = base - amp * cls.shape(f, inv - cls.I0, T)
        return max(1, int(round(v)))

    @classmethod
    def drain(cls, it, step, shops, shop_interval=4, center_interval=24):
        if it == "FERTILIZER": return 0.0
        unlocked = set(shops or [])
        live = 0; pend = []
        for n, prods in cls.SHOP.items():
            if it not in prods: continue
            w = 2 if len(prods) == 1 else 1
            if n in unlocked: live += w
            else: pend.append(w)
        pend_sum = sum(pend); n_locked = len(cls.SHOP) - len(unlocked); total = 0.0
        is_center = it in cls.CENTER
        for s in range(step, 720):
            d = s // 24
            if s % shop_interval == 0:
                total += live
                if pend_sum and n_locked > 0:
                    exp = min(n_locked, max(0, d // 3 + 1 - len(unlocked)))
                    total += pend_sum * (exp / n_locked)
            if is_center and s % center_interval == 0:
                if center_interval >= 24: total += 1
                else: total += 4 if d >= 20 else (2 if d >= 10 else 1)
        return total

    @staticmethod
    def parse(obs):
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        step = int(obs.get("step", obs.get("day", 0) * 24 + obs.get("hour", 0)) or 0)
        farms = obs.get("farms", []) or []
        farm = farms[seat] if seat < len(farms) else {}
        opp = farms[1 - seat] if 1 - seat < len(farms) else {}
        priv = obs.get("private", {}) or {}
        market = obs.get("market", {}) or {}
        town = obs.get("town", {}) or {}
        return {
            "seat": seat,
            "step": step,
            "farm": farm,
            "opp": opp,
            "shed": priv.get("shed", {}) or {},
            "seeds": priv.get("seeds", {}) or {},
            "invs": priv.get("inventories", []) or [],
            "inv": market.get("inventory", {}) or {},
            "prices": market.get("prices", {}) or {},
            "shops": town.get("unlocked_shops", []) or [],
            "day": int(obs.get("day", step // 24) or 0)
        }

def cnt(farm, kind, name):
    c = 0
    for row in farm.get("tiles", []) or []:
        for t in row or []:
            if not isinstance(t, dict): continue
            if kind == "animal":
                a = t.get("animal")
                if a and (name is None or a == name): c += 1
            elif t.get("kind") == "PLANT" and t.get("crop") == name: c += 1
    return c

def osc(s, it):
    d = SUPPLY.get(it)
    if not d: return 1.0
    k, n = d
    mine = cnt(s["farm"], k, n); theirs = cnt(s["opp"], k, n)
    if mine <= 0: return 1.0 if theirs > 0 else 0.0
    return max(0.0, min(2.0, theirs / float(mine)))

SUPPLY = {
    "MILK": ("animal", "COW"),
    "WOOL": ("animal", "SHEEP"),
    "EGG": ("animal", "GOOSE"),
    "FERTILIZER": ("animal", None),
    "STRAWBERRY": ("crop", "STRAWBERRY"),
    "MELON": ("crop", "MELON"),
    "WHEAT": ("crop", "WHEAT"),
    "CARROT": ("crop", "CARROT"),
    "TOMATO": ("crop", "TOMATO")
}

def pub_sig(farm):
    counts = {k: 0 for k in ("COW", "SHEEP", "GOOSE", "WHEAT", "CARROT", "TOMATO", "STRAWBERRY", "MELON", "PASTURE", "COOP", "WEED")}
    for row in farm.get("tiles", []) or []:
        for t in row or []:
            if not isinstance(t, dict): continue
            for kk in ("animal", "crop", "kind"):
                v = t.get(kk)
                if v in counts:
                    counts[v] += 1
                    break
    hands_n = len(farm.get("hands", []) or [])
    quads = tuple(sorted(farm.get("unlocked_quadrants", []) or []))
    counts_tuple = tuple(counts[k] for k in sorted(counts))
    return (hands_n, quads, counts_tuple)

def sig_dist(a, b):
    return abs(a[0] - b[0]) + 3 * abs(len(a[1]) - len(b[1])) + sum(abs(x - y) for x, y in zip(a[2], b[2]))

class SeatState:
    def __init__(self):
        self.clone_conf = 0
        self.last_step = -1
        self.day = -1
        self.sold_today = {}
        self.weed_pending = {}
        self.wl_step = -1
        self.wl_day = -1
        self.advanced_debt = {}

_STATES = {0: SeatState(), 1: SeatState()}

def get_seat_state(seat, step):
    st = _STATES[seat]
    if step == 0 or step <= st.last_step:
        st = SeatState()
        _STATES[seat] = st
    st.last_step = step
    return st

def upd_clone(obs, step, seat, st):
    if step not in (4, 12, 24) and not (step >= 24 and step % 8 == 0): return
    farms = obs.get("farms", []) or []
    if len(farms) < 2: return
    dist = sig_dist(pub_sig(farms[seat]), pub_sig(farms[1 - seat]))
    if dist == 0:
        st.clone_conf = min(8, st.clone_conf + 2)
    elif dist <= 1:
        st.clone_conf = min(8, st.clone_conf + 1)
    elif dist <= 3:
        st.clone_conf = max(0, st.clone_conf - 1)
    else:
        st.clone_conf = max(0, st.clone_conf - 2)

def bump_day(st, day):
    if day != st.day:
        st.sold_today = {}
        st.day = day

def room(it, st, already=None):
    cap = DAY_CAP.get(it)
    if cap is None: return 10**9
    used = int(st.sold_today.get(it, 0) or 0) + int((already or {}).get(it, 0) or 0)
    return max(0, cap - used)

def note_orders(orders, st):
    for o in orders:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL":
            it = o[1]; qty = max(0, int(o[2] or 0))
            st.sold_today[it] = st.sold_today.get(it, 0) + qty

def order_revenue(o, inv):
    if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL"): return -1.0
    it = o[1]; qty = int(o[2] or 0)
    if qty <= 0 or it not in SL.MP: return -1.0
    cur = int(inv.get(it, SL.I0) or SL.I0)
    return sum(SL.price(it, cur + i) for i in range(qty))

def need_cash(orders, prices):
    seeds = {"WHEAT": 10, "CARROT": 20, "TOMATO": 50, "STRAWBERRY": 100, "MELON": 80}
    animals = {"GOOSE": 300, "COW": 400, "SHEEP": 500}
    tot = 0
    for o in orders:
        if not isinstance(o, list) or not o: continue
        if o[0] == "BUY_SEED" and len(o) >= 3: tot += seeds.get(o[1], 0) * int(o[2] or 0)
        elif o[0] == "BUY_ANIMAL" and len(o) >= 3: tot += animals.get(o[1], 0) * int(o[2] or 0)
        elif o[0] == "BUY_PRODUCT" and len(o) >= 3: tot += int(prices.get(o[1], 50) or 50) * int(o[2] or 0)
        elif o[0] == "BUY_LAND": tot += 4000
    return tot

def already_map(orders):
    d = {}
    for o in orders:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL":
            d[o[1]] = d.get(o[1], 0) + max(0, int(o[2] or 0))
    return d

def compute_reservation(it, s, shop_interval, center_interval):
    base = SL.MP[it]["base"]
    frac = 0.45 if it in ("MILK", "STRAWBERRY") else 0.40
    step = s["step"]
    if step >= 576:
        frac *= max(0.0, (716 - step) / max(1, 716 - 576))
    drain = SL.drain(it, step, s["shops"], shop_interval=shop_interval, center_interval=center_interval)
    held = int(s["shed"].get(it, 0) or 0)
    stand = 0
    if it in ("MILK", "WOOL", "EGG"):
        a = "COW" if it == "MILK" else ("SHEEP" if it == "WOOL" else "GOOSE")
        stand = cnt(s["farm"], "animal", a) * 5
    elif it in ("STRAWBERRY", "MELON"):
        stand = cnt(s["farm"], "crop", it) * 2
    ahead = (held + stand) * (1.0 + osc(s, it))
    if ahead > 0:
        frac *= min(1.0, drain / max(1.0, ahead))
    return max(base * 0.85, base * frac)

def extra_sells(s, slots, short, shop_interval, center_interval, already, st):
    if slots <= 0: return []
    shed = s["shed"]; inv = s["inv"]
    load = sum(max(0, int(v or 0)) for v in shed.values() if isinstance(v, (int, float)))
    forced = load >= PRESS or short > 0
    need = max(0, load - PRESS + 1) if load >= PRESS else (8 if short > 0 else 0)

    items = ("FERTILIZER", "EGG", "CARROT", "TOMATO", "WOOL", "MELON", "STRAWBERRY", "MILK") if forced else list(SL.SELLABLE)

    cands = []
    for it in items:
        if it == "WHEAT": continue
        held = int(shed.get(it, 0) or 0)
        avail = max(0, held - int(already.get(it, 0) or 0))
        if avail <= 0: continue
        cap_left = room(it, st, already)
        if it in DAY_CAP: avail = min(avail, cap_left)
        if it in FORCED_CAP and forced: avail = min(avail, FORCED_CAP[it])
        if avail <= 0: continue
        cur = int(inv.get(it, SL.I0) or SL.I0)

        if not forced and it in PREMIUM and SL.price(it, cur) < 0.85 * SL.MP[it]["base"]:
            continue

        if forced:
            n = avail
            if need > 0: n = min(n, need)
        else:
            if it not in PREMIUM and it != "FERTILIZER": continue
            if it == "FERTILIZER":
                p = SL.price("FERTILIZER", cur)
                if p < 65 or held < 4: continue
                n = min(avail, 3)
            else:
                drain = SL.drain(it, s["step"], s["shops"], shop_interval=shop_interval, center_interval=center_interval)
                stand = 0
                if it in ("MILK", "WOOL", "EGG"):
                    a = "COW" if it == "MILK" else ("SHEEP" if it == "WOOL" else "GOOSE")
                    stand = cnt(s["farm"], "animal", a) * 5
                elif it in ("STRAWBERRY", "MELON"):
                    stand = cnt(s["farm"], "crop", it) * 2
                ahead = (held + stand) * (1.0 + osc(s, it))
                if ahead > 0 and drain / max(1.0, ahead) >= 1.0: continue
                R = compute_reservation(it, s, shop_interval, center_interval)
                n = 0
                while n < avail and SL.price(it, cur + n) >= R:
                    n += 1
        if n > 0:
            cands.append((order_revenue(["SELL", it, n], inv), it, n))
            if forced and need > 0:
                need = max(0, need - n)
    cands.sort(reverse=True)
    return [["SELL", it, q] for _, it, q in cands[:slots]]

def front_run(action, s, step, seat, st):
    if st.clone_conf < 2: return
    orders = list(action.get("market") or [])
    if len(orders) >= 10: return
    already = already_map(orders)
    planned = {}
    h = 2 if st.clone_conf >= 4 else FRONT_H
    end = min(len(_SCHED), step + h + 1)
    for fs in range(step + 1, end):
        dist = fs - step
        for o in (_SCHED[fs].get("market") or []):
            if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL" and o[1] in PREMIUM): continue
            it = o[1]; qty = max(0, int(o[2] or 0))
            if it not in planned: planned[it] = [dist, qty]
            else: planned[it][1] += qty
    choices = []
    for it, (dist, qty) in planned.items():
        avail = max(0, int(s["shed"].get(it, 0) or 0) - already.get(it, 0))
        qty = min(avail, qty, room(it, st, already))
        if qty <= 0: continue
        if SL.price(it, int(s["inv"].get(it, SL.I0) or SL.I0)) <= 2: continue
        price = float(s["prices"].get(it, BASE_P[it]) or 0)
        prio = price * qty * GLUT[it] + (h + 1 - dist) * BASE_P[it]
        choices.append((prio, it, qty))
    if choices:
        _, it, qty = max(choices)
        orders.append(["SELL", it, qty])
        action["market"] = orders[:10]
        st.advanced_debt[it] = st.advanced_debt.get(it, 0) + qty

def promote_premiums(action, s):
    mkt = [o for o in (action.get("market") or []) if isinstance(o, list) and o]
    if not mkt: return
    inv = s["inv"]
    prom = [o for o in mkt if o[0] == "SELL" and o[1] in PREMIUM]
    rest = [o for o in mkt if not (o[0] == "SELL" and o[1] in PREMIUM)]
    if len(prom) <= 1:
        action["market"] = mkt[:10]
        return
    prom.sort(key=lambda o: -order_revenue(o, inv))
    action["market"] = (prom + rest)[:10]

def wheat_guard(action, s):
    tot = sum(max(0, int(v or 0)) for v in s["shed"].values() if isinstance(v, (int, float)))
    if tot < PRESS: return
    mkt = [o for o in (action.get("market") or []) if isinstance(o, list) and o]
    buys = [o for o in mkt if o[0] in ("BUY_PRODUCT", "BUY_SEED")]
    if not buys: return
    sells = [o for o in mkt if o[0] == "SELL"]
    if not sells: return
    others = [o for o in mkt if o[0] != "SELL" and o not in buys]
    action["market"] = (sells + others + buys)[:10]

def dump_endgame(action, s, st):
    if st.clone_conf >= 2 or s["step"] < 716: return
    shed = s["shed"]; inv = s["inv"]
    rows = []
    for it in PREMIUM + ("EGG", "TOMATO", "CARROT", "FERTILIZER"):
        held = int(shed.get(it, 0) or 0)
        if held <= 0: continue
        rows.append((order_revenue(["SELL", it, held], inv), it, held))
    if not rows: return
    rows.sort(reverse=True)
    action["market"] = [["SELL", it, q] for _, it, q in rows[:10]]

def get_step(obs):
    raw = obs.get("step", None)
    if raw is not None: return int(raw or 0), False
    return int(obs.get("day", 0) * 24 + obs.get("hour", 0)), True

def get_config_intervals(config):
    shop = 4; center = 24
    if config is not None:
        try:
            if isinstance(config, dict):
                if "townShopSellInterval" in config: shop = int(config["townShopSellInterval"])
                if "townCenterSellInterval" in config: center = int(config["townCenterSellInterval"])
            else:
                if hasattr(config, "townShopSellInterval"): shop = int(getattr(config, "townShopSellInterval"))
                if hasattr(config, "townCenterSellInterval"): center = int(getattr(config, "townCenterSellInterval"))
                try:
                    v = config.get("townShopSellInterval", None)
                    if v is not None: shop = int(v)
                except: pass
                try:
                    v = config.get("townCenterSellInterval", None)
                    if v is not None: center = int(v)
                except: pass
        except: pass
    return shop, center

def align(base, n):
    hands = list(base.get("hands") or [])
    if len(hands) < n: hands += [["PASS"]] * (n - len(hands))
    base["hands"] = hands[:n]
    return base

def weed_repair(obs, action, step, seat, st):
    day = int(obs.get("day", step // 24) or 0)
    if step == 0 or step <= st.wl_step or day != st.wl_day:
        st.weed_pending = {}
    st.wl_step = step; st.wl_day = day
    farm = (obs.get("farms", []) or [{}])[seat]
    tiles = farm.get("tiles", []) or []
    pos = [farm.get("farmer", [0, 0]), *list(farm.get("hands", []) or [])]
    ops = [action.get("farmer") or ["PASS"], *(action.get("hands") or [])]
    orig = len(ops)
    ops.extend([["PASS"]] * max(0, len(pos) - len(ops)))
    for ai, p in enumerate(pos):
        sched = ops[ai] if isinstance(ops[ai], list) and ops[ai] else ["PASS"]
        pend = st.weed_pending.get(ai)
        if pend:
            ops[ai] = pend.pop(0)
            if sched[0] != "PASS": pend.append(sched)
            if pend: st.weed_pending[ai] = pend
            else: st.weed_pending.pop(ai, None)
            continue
        if sched[0] in {"BUILD_PASTURE", "BUILD_COOP", "PLANT", "PLACE"}:
            try:
                x, y = int(p[0]), int(p[1])
                tile = tiles[y][x]
                is_weed = isinstance(tile, dict) and tile.get("kind") == "WEED"
            except: is_weed = False
            if is_weed:
                ops[ai] = ["DIG"]
                st.weed_pending[ai] = [sched]
    keep = max(orig, len(pos))
    action["farmer"] = ops[0]; action["hands"] = ops[1:keep]
    return action

def agent(obs, config=None):
    try:
        step, server = get_step(obs)
        seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        st = get_seat_state(seat, step)
        upd_clone(obs, step, seat, st)
        shop_interval, center_interval = get_config_intervals(config)
        s = SL.parse(obs)
        bump_day(st, s["day"])

        idx = min(step + 1 if server else step, len(_SCHED) - 1)
        base = copy.deepcopy(_SCHED[idx] or {})
        if server and step == 0:
            opening = _SCHED[0] or {}
            merged = [list(o) for o in (opening.get("market") or [])]
            for o in (base.get("market") or []):
                if len(merged) >= 10: break
                merged.append(list(o))
            base["market"] = merged[:10]

        farm = s["farm"]; n = len(farm.get("hands", []) or [])
        base = align(base, n)
        base = weed_repair(obs, base, step, seat, st)
        base = align(base, n)

        # Apply debt deduction to scheduled market sells
        scheduled_mkt = list(base.get("market") or [])
        filtered_mkt = []
        for o in scheduled_mkt:
            if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL"):
                filtered_mkt.append(o)
                continue
            it = o[1]; qty = max(0, int(o[2] or 0))
            if it in st.advanced_debt and st.advanced_debt[it] > 0:
                deduct = min(qty, st.advanced_debt[it])
                qty -= deduct
                st.advanced_debt[it] -= deduct
                o[2] = qty
            if qty > 0:
                filtered_mkt.append(o)
        base["market"] = filtered_mkt

        wheat_guard(base, s)
        dump_endgame(base, s, st)

        if s["step"] < 716:
            front_run(base, s, step, seat, st)
            mkt = list(base.get("market") or [])
            already = already_map(mkt)
            buys = [o for o in mkt if isinstance(o, list) and o and o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND", "BUY_PRODUCT")]
            short = max(0, need_cash(buys, s["prices"]) - float(farm.get("money", 0) or 0))
            extra = extra_sells(s, 10 - len(mkt), short, shop_interval, center_interval, already, st)
            base["market"] = (mkt + extra)[:10]
            promote_premiums(base, s)

        note_orders(base.get("market") or [], st)
        return {
            "farmer": list(base.get("farmer") or ["PASS"]),
            "hands": [list(h or ["PASS"]) for h in (base.get("hands") or [])],
            "market": [list(o) for o in (base.get("market") or [])][:10]
        }
    except Exception:
        try:
            seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
            farm = (obs.get("farms", []) or [{}])[seat]
            n = len(farm.get("hands", []) or [])
            return {"farmer": ["PASS"], "hands": [["PASS"]] * n, "market": []}
        except:
            return {"farmer": ["PASS"], "hands": [], "market": []}

def kaggle_submission_agent(obs, config=None):
    return agent(obs, config)
