"""v68b-FORCE sheep-heavy sparring bot (TEST ONLY) - Sheep-Sub (herd-gated last-buy COW->SHEEP) + Shed-Cap Triage + v67 stack

Kaggriculture v3 - scripted season route (8 cow / 4 sheep premium program).

The route is a 720-step action schedule reconstructed from public competition
replays of a top-ranked agent (via boatlee's public notebook). Execution adds
live-state repairs so the open-loop plan survives drift on unseen seeds:
  1. hand alignment - pad/truncate per-unit ops to the live hired-hand count
  2. weed recovery  - DIG a weed blocking a scheduled PLANT/BUILD, then replay
     that unit's schedule shifted by one turn
  3. premium market lead - move part of next turn's MELON/MILK/STRAWBERRY/WOOL
     sale one turn earlier when the town demands nothing of it today; the
     moved quantity is deducted from tomorrow's order (two-turn total constant)
"""
import base64
import copy
import json
import zlib

_ROUTE_B85 = "c-rk<TW_0La{MoP=ELwJ*~y#7=4Oobj11XcVq*w{0kT1WVDm7^Taf=A+2Z9RySl2n&nL}g=Sc)bemwWnU0q%M`G2qe{imP*{<oj6{`vFO`&S=6T-`6O{^O_r`nUgnc;n&a-+%h~KmYbW53fI8ef#OJKfb@aee>z{$E(HF?z`=)hrgTq#pkQ<-rjAm&R%@^?1%04&BF)3-@d#3;cD^X;_dzSuMcm(`r+;OuiicU<HL8`?fWkezW=|)S>xWm{`05z(+`{)`uS?N{qXVYFaL0R_wl={`)Sj&2c5cLJ}4c7i(mNm)7y7%eta0skDtDd$K>(*r+N*2_v-cb*x|FsJpAj2kH^9F9`~m&1ApGvS0A@`U%!3vJo1#+uktSKpGUrZ`0QX;$N+cxL<ah}9CY8}_#RsDxK6%4<?G{0!y7xae_U;tKiqz@XNe4NoUQ$Xo5S1a99YNxB*pQKlcale7);m`{q=o&@$9G-0)D$QDZkk*w0$K8=<*hucIa{Xo0o%e6<p(6Zh0>{dj9BmpQ4L3d-i1)mh^tJ&RcLQ9Vhkt1$)TtyLa2yAAkJQ_U_}`cW?jo>y(VP44ib0rp0v^+VJZcr(V;@&3oEg`>o@gAJm%g9|O+g!<UaQ<c?P(79ZI<;^SlFaS~5@@DR}Y(T2$(11D{G$eX*{_w*r;zrr8#_~QJ0`>=iY#nPX2_{$-M4!5;B+}4>Xdf0C0_u<jKy8Nlf?(+?E`oZ`+HMb)(g!~~~Uku@gk9V(j-)`^j{t7M$(7D5mUGC#JcFqs*?mFwlZ?XRn|9a2vVBZ)mxq9B6UGQ?rRaCms)TMn~ER$E^hI6+ZxTJcw9lM>vtHBHXi3YLbOV48Z91ft#_MV<g7jL)55cJnD6~ri>e5eW{L0!4igE~&#=~$}c0PL2p44QM#H$aJwMOC-b^z8L4kdjT|nKbZxtK7Qt++hP2*ydn9gl??wf1Oux!Q8Q~X}J%c*Rw7(%yz8{mzH@KH!c`-{LeK~`Zlt?Yi7_GSMkNSn`X<z!AP!Uwa>ikcX)}NZr^YZ*RDDAAU&-NQa!zrgGH@@{bgf3hTOWWG3oica4#5gQ^N@~`a-T)e?ZJDc7L%vnKzg~56^SKu79Q0z*F7J$B6Fh+nseKAAfoOg_0k`?`H7d`Mv2Gk=@G0$o#;{&B!jFnJ(%|pzgWG>M{`au!>*Z{bev_^)(juWf`CK`uN}!Qagr`<e2V%wiiNGgS-E^$qC<bq$hV>hMbnJ^d3$E8aAEbQzPN@bb|by8DUo1e7olIQBJ6U8n?B*LVb!(AU+x==v>gxp?y4V0s{ove+h1a!gDU~tLyX<-WwXzdkxqg*Z7)tUL-E|dISkym@a8Q++YIei{?e{n*;Q%r*P?;T`IZz-A*y;&Qs0I{Jrqu{G-)Ptd-{EOb=dw41;sIIYYH@K)mwP56l%gI2tSAz&G!7HJ`_G`}iX9rQ-*sw-t??<9Cl19zrt4Fb(va*!aSI1%Bi5+wxU|vtYIUxIV^16zR~!Ifos(ysk?j`)KPN;gVA;z*{~kq=(YLcfeRzcpsZSR<iK;Fo~H|u)~T?fFqL3{oLJ;OrFb?xO&2#521rL<kX20^~jpB!7FUhJ|`7qF<SttYA{Lb<z$O+{DK=v<96A}P>7ZhdaDt1z-HGjwZxh>Sz>>1hii!T63n&*iz7Lg4O|rm=xld;`*1kjWPQ1WrNo7Ecv_W^uy0JbukzR)Cx@md(T$0jgIEj#wt?GmT>HoWC19i#AUT_*<thVoqFX|PPzD$FVoG0TEt@u9HV>nL;T37e3eVrBhEg1lL}JWZ2G*oe&U8lO0vM0E>mlrm(@rkM-o6gtwQ5xyGRe|;a7*7@6|Eh*$;fQULojaW%#G+hpJe%vAIgthBLnC$>Op^~1}PNY?oun_K{Xd$l(II|w(173DVhy_dbib^hwjtO^BC;OF}u3&W%vTOV`^G#!`T}?-{AnpEf0){*owhipVQZmM<y~2FOPuX1VVIj(sSmqd7X0x7(1wo$&Qq%JdDSdnKcPzI=TbJ9H4m4#07)U(C1l1Nw?+9S}W>g$l_l?4boYk#+pi8uH2)mPb*tu;B1iGz)t!d@@PneyAVev2Oo3D3n(<b_qb0CvaSNgQ@@DWir!wr{4Bfd)X@I<7@rR!CxF`*j_`R8NoWBjP3;|tG!oH1gIUN!o`qnYBOl7knxdrDl<{#s;KH<l`2q#i2xjiekfF>&&6hmLX_OO^8ZYZ6<rgiBda~`g#l2F5kdWHZv&4z;zzY+!0$@4ut*<@X``RW5xJfPXdICmH49>O;bQ8xzcd_|73Cfe*O3i0*XLK};!d5NVR|@^Ec<i3?!$6Fp&)f$Ql4vxvIvtnaaaN~TC~&A+SuNn_>={fxnZ#K}l#TMlA7Knn+v3no(k&3dOyF=aleLkH72GLg<kJH|8l-V$&#>2{G1JiE0EQ5Fut)zX{V=#t9JsfWgbY|jz#2O>1Di)ab>xt{f!5f`)yeVu3Tu~#Q<9|<BVm^Wp&BcRYOQtRU6{o)rYaVfS;TxVNksGD&gbsUf@H#R)s{kM0Rsggy=F>Yv*Y|HeJ)jN&&eLVoShGzMfleDLy20O47!0Igm2m|!F8(gLb1^3tQ=3Z)Js4?68)RNArYPde6tnaiyICYg}`v3{zB()^|>#{;qt#S5>O>nn*~X!DiXA{^@yf-YNI0T-e&C(3(~jVk6(H7_FtfZSzCwrN6;|ni+P;1PGxxvlxZnwTh?ZcX-M%XiUeukRr<MI)&YSN6o7wG!4x<R&t~sSSEDc(QG-;a46w)tI95BUaSRYA+@p#`?))e?6RDxvN${i`R(KdX1fmvXV;_b-g-I)r+f>+$DsLpYI5d?<_Sf2oSSU|vN*=l(A40s?p2fIisV4ylhU;<@F2-kB$^+qv*3$P`CU>>p+|1P96sRuD6Y@N#zObjCTss&u!OoKoMd*Zs+}i;}5S@<TXUM#?5-ZlY21J(+%Xm?=Q#onEOH48+u!9FIH7CKz>~LT8OnTHRnprAMS1;i<FqylMGBImt2w{=fkS*8Q&ME}s&fBeETPKyLhbAlI0OcY2ge_nzS|`>1oVjuAjbL_xAv*SgD3&HkQOu=}?e%!Ab|Mf99R?nOO_1qi`LOgdfE;AhT%(y=y01qfvts+&FcTO*G|Z<(x8=KgHzd3QoG&<rr}>HvqYIzKP|_Xnn4PhZJK6^ZBdDQ4o~^c_$Of57`8r+;CbySOPrh|Z7J_mTqc;>~w&bcNW6l~c*AB~Wq_<HJ_F_Z<ggVkL4_FY<%z;)y+zM#TgM-M*vYc+^%%FCHX#_|_V|r{QJJ8S<0qBHMHj{%&Z|VAN&2mpnV7kVv98NnhwkF*B5C{kHSVh(xm-GNVz_#nz&X-aXd`3o%S9Ubg><dex!bsJVCzfV7t}g;Igo{pIL?Cm7K=NEjP#N#JPC2mX>LMt~@fqQ0ZUI0ZPvBva?ruNsze{R>;_9Lu$zBO0G5m<0W#o)jgX~fe3YX_vU!DSZqU*;t(a5L_*_nVkR!R~kYLJVvXkSBoPQ`poF^yL5zzmFQs3^nVw7v4Ew$)pEM!?+(4ueWgi0?bnsjbY3vn{H5ZoxX(&!XNAvDoP3%d>6{?v<4Xx|z~%>re|y$!WY0&PlGLGo{DyuryP=WSlV`E=3*C@E#huzxLHuiXSUjY%8@dV&l<xPTBz8f@_H5jh(wr@s(r4P*-@CE^`jSAOtPu)+8;vIn}IB{B+>k9`x7;h>d6zH?PPAKivzdhJO;YAY~i7aFQ2+WjX4=Ld<fFoA5OSha%sA@kF5_)L1J^R5O(B6Pf`A8L)Zs(!LF*FR}L{HXYh<x~ueEnbja|r~fltRv$m4Ib>z|<$<jdjxkb6={`<^N4NGcQ{a`{T0`onI>0SqV&Ea=`8JNOsu<%s47GVaLXw+$;1iGp&S#?~c5ZbJQyKN7<BDdNAL~X@^)+v`gLeU;u}1m_C+Jj#Wj%lj%6`VnoaNV>KA`3ml|%it>zu`HU6I{RWFKYWD1*cFriUCHwzDWh4EtIm)w@m>6WSrndxWW1+V!dm;i@G?)2bA;ZC6QG_W_Wzln!MB2wpxi;q78d1H3ivGkgB%7#+u?65u(`?D9E)h~mWv{1h<3Jw+$x{IRSVg<fkd0~a1Q_5vNfb3isP1=2Nr3;WZ`;PEAC86?j<94;N@`W!t~6rMxT$mVyXd_7B$u>)8!kli*Fp77KM#z;QA)JVz$-RJ}n%kMpQ(Uv+`bZffC*@#{vnT%4o+3(-J`!isWh#IkQIO_v%Im1<LW7{K&10TmbwvePth3TKK@b52}fb@j?6B>Ee8pnnt!mKP0;<#t%btgD5K*(qhXx&XWYTmGzGuKB$v6znbz(@qyEcr54sAZHq!Gl|jpAJm3Aw#SV3^15xrff8p)#8#&=BkI|uRPu!Gd|ef$HVjm%G9BY!_1Iqa1*@WkDtoDn>iT=Y<IA{>mEO)&LfyJmb)zuUXckvQBo@+>NnMk;xpDKYmb7RX3GGfGC)>aW8kq9$Fwo=+Cc6+fN^HMJ|(F{#2fPriJnv?x%+{;1x7Fh1-fI#^UqPxIafR(g>&alDk39F8fc56Jmu(0unX1ri5HHqH0Z=~K;D>~-x04`%6i;9pI1GTM&w2-ovZu}p&A}R4fLOtC!o%TB9v_cLv+&###>i$1p%1vj2Q{a*J9dU%7QV8FWSOU$jA1SOC0Y_PKuKdUW!Nd{oI1+zHO{i|C<=(-23)Xd_NTDZA|WeH|W#0J*;*cb$BSe;YTt_WJw6`)4U!t;6ID=$a5Qn7(QOT=OIo)_NbczBvF~Vx|yVY0Zj5)3U2w~Lr@12Q!WP4TQ1qi+wv7o6f!BrE0W(hIju@bDw!jzdRSy>mZ$(H3Zya#*cZ*u8KG@cIJg<B1^DFo&R`y1vWMpp-l5eoyn=|J?KP4LQ|Y!4HwF}#@q*^f<3k;cflh-|{0L9htPdv9E8Ay!)o2;MHV%hF&|WvmE;@?BiqnBnqtgi*<<NeTU4B!NGvz~wJYCROlj=kn6}I#v;T|4eM5)v0Z$>qeT;U>OE^#72?KW^X<~*0v`v*0L<^8WDjbTRhRFS-ppd}taGYG<*Ey%TvL#@-99wk>${vzF^4lvbV1K1L)D2;=}>RQ^FJkNo_r^+vKgl_Acq;Bd%B&1i<#gqQBQ~7iRE$DmYBaDOzv}bE8-_}G;)5a3GwC2W7%K*4*FUNMI1GaRJB$Bt`@;$slxCJH6O18#SwC2*4Ck_B@^Z5)}%Vseb_zOG&<mE3bWEX{dF{k%&I9G-(lkOo#f;x-vqPr!!3$%v!7`coPqdM*pf5lX?OLsEM*phdI1UR>vJRjG{;hlLdKmbB8O_bBZIN!)+B(>!9$GWjJe~hmUw#Kdcr<70yoJ_HXsN6qN6U-4>X*fKt9pfejCw{T)5bG$$7BjSw?29Gn8+&KiCtOO5c&!9#>3ka+;mXe^_N0xnLj7`ZKpYC7(J)krfG4lQWC_=c6o4hpPcc|VeR>Es=S*gTC>+%=VhBdAeVU74sq*VD-YF&XAb1~=5F(gFaY1xZOIl!@iOA(8$xz%l08V`8_W3<)Z9sHot>LP*iD;2xri)O*g}sw3b%zfG)@qjzWWaDwEW=SHOq5|C1(?KBX!`Bzakfy5U_<MU#!$xU#~Q34Mp7=D%Pt^4P8G84WcWc(<fTBGmvvDx1dyrR(TY^_qn?6Bv^Aic^UjqWS-&^}Gt4;R?TT930N*#^NV##Gg<%0b!;s6T!(j7-;-OIZw(c#W3=Il6`M`qLEA1&--X5ul$}Vgd!X*%T4LPshTj-}V=fxCPSF4BJ&)uTfegzUR{8@h!XQx9y1dGEf>!RutM#QAJVrIGM&~n-qXc^VGM1=czJwa-draCaC%8mBUv*|kpc^&TJHpJvrE1B>L4`HS5Ot+LVMWihC6dV-TYA7n20LeK<xj>*UUTC$Eb~mgF#Kmc1<EXeOBTUqxukQHeD8MPQm40M&gnxT#C`1gWDt=nkMS-a>iyU>Ct>7|UvR;0)Qx!+V8Hzcc4MtEo>4#%59%;}Ky|6gWwSLU1c;S}qpt)>CLd;^++>kl7(xl^9O5LGuiL|6@I<~e0m7IOzWsJuLOI_B1iGoRg1`S&4npOrW);d2!P*#?^J*!-?RE=e{q->5-CpS^gk~EEIkAY!UF?9-uIew-QaV@bPXrT?NsDrl&ez%d#5H~RQAT5@i;EPlvpi8}pnF+>>7vR5{k(O15Hel>bCW7UuAQb=_b->6Z3lH#!@(?Z)ASt3)5!fh*zp$n=`3shJ?GR&~WOoYsBTM1fOwbuqdRlhq#xT({3J?wcfR=iU27@VB574h<#w}|v^{g5Jp(uBXc)PmN4mA|bNI{l&%gISMny%EPO{^{K(5jJ~D`1pv*f?ELG1zL)^p?1I)&M0RzrQZ#k1c=A`D24XP>!+YO3EfWvPz1<V=PXM5uC>!KtyBoHI&N}QepLyQAOz<G=xq*m=0h{#@0lKyp80W?9&Kc8V7PKj}nuhoe&_n-j<ZCE+rzvCY6*P?D1;tR4-esImkB1wX;i7n1m-KY+=v}eEnC{6#7q3>v=9UQ@Dni7=*bz`iUU6gBb}SIQasg4qQuSLU9-VgR>{m(DgAcS16j*!ktg;ClVtq5f-+b9Zlw9xI1PIQRy)V5wQY2OjOHF``fgslz4T}yspFQ2BV(QWk%~KlVrnq+CY_&N);=vEm2^}02YkAHtovJHK10dim&cV<QkiSYu-@_pQ<IMWAkm~iAoNri~v@US|fexv)zcYudbZnaHkFa(=2HZG}11V#8~+*q!V1%NvAtfO^uLAV+1M}RxPu>!PfOiJWMkwPpTr9+_esIGtyT?45r9L%)zn>hMA&67AENApRU6gq)+>%3v>L|I7hjJkYpouHH_A?{%0l8DkDe61gpH_l&rjtEnT$oAo6aNsEpcA`P&6Oqrn*Q)b_nJM3u5k);02K4$l`rP=(@5S>n=V^-kQil4`~DIJ>s8_WLN2PpuY7a3v}8CJPFz;R)HOx9C*z)>yWWwO@1shPT`b1;NT-tyk5irIA%t|7tG!9=#6_3*+1n`DF(U8zDXM%_`wLGELI(zHXABpjbGF!YCOw669!UqvuI9pkhoen4ERN&TVb;p_oK(p;TQ`g}h#<-M*&LNm;@0M8|hceBGu;dFgC4t^(V54nKBl49N@M&JY&z#)EmMwyopwqbzv{BK*RxUBIvLxQ>^;?)3nL$}4|s-pyJ#zSJ*+>gzJE2<=`=drNh0eGCu^7KNx015YPnkz2?G#BRE5Ds@@pJ~8vWl{r;ABofe=5U;?DKrR&%#8;-UiQ;Dr;$(;XMj2BER^->Bck!ktfxcEU;ne}Q><qVA0WWqb)Y4LWsz})M1yB|zCh7hRSa24X%CP5I&Nui<>9R@EZ7Pnsl3dMy;wg%sVecFHv5uIFg*Xh?1y(`R43sJO<h87s<$b?`FrHupO>MmtAOY?UlTegXSWi{*YH?>#sP@Xw<J8Hb$S5nAdII-!Lp6(vp`4vSGNq<gI9|vY`N#ujbT9yldkf<HuN3EN+)dF*;Nz>rqtYmnDJjgi1t?DChhAhnhl-feY|lDDYlR6~aq-YZ{evHW?y4n4nbg{EYRXf-76f5=J}9LuT1V@F*tC#N(j4V&;K7;%F{yE_;phf$C9j8}q5w8j&dli%;in$S-lh@p7^|0pqLyED++Ma-v>D{c3=^}s9I2t+s>BkNoN4;S&JlD4AX(;fkVrYjwYXMxvYP=33dWc*+`E-R^d?;}QUD%5GcacmljjMNIUWM057yAMl3IIb`0rV}o5e28vgxEd99DF6x2x6PtY8bza9lp86t`0N$;+$TcTA~bTr|SyTA=`gD9o*iBD3nwh}=JW_=`%`jToY+yj}>ZZynW{TIjH~iz~IOb->&xaAj7d@eN<Kp-rB-kTjx@<V>lh+|6=T>zH%jGJOY#gwTf?se90un<`{wB;6*3eT`kjZ;6!D1cJtU#)r3`&Z{@LrsUcYW_LYLU=*BmEy5Cw*`fsUFkJ+SWyVtyrtiw4bX!B2UDi7Eu-P+Fl~qxpV|72Q^vEP-y^0xzOt0bWX{nJYCqst<p4J(xm8&gLkdHc*{E97AccF1)zu1>wXJMrbe;SoOr67d^fGr4`wHZ%rgxCu)Cngg|O*=vWWf=PQ-R%#Bs@+{z4S4U&D&i|yCu^_4ru1z*YCE`~1397`wWR4v+oU>e3pW_z-n{d=TKFtW3S$Z#M07)6{I8C1gK#f{5J41#sle?nX|rH`U&ywXt|7Wp3qta%MA;<jBx+Kon5l{=w<G4Z9$oNk1swM&I1u94xCOebx&K3|%qa-iM<!!zW!VkkiR_yiuxfO=kykY)KBjRp?rj>Jr@CrHq{T%`t|*J%lfUfctg$$Cop;!(=H4U2xnwL$g`_L(A|L=)DW#BhH;hqJ;V=kEi;78<OgW~ugvh5Z-`u?gYq(}(`9{FVZ;-{`Yc5_x$IrSvax9CTEpi=mq8iOkstJW#;$kzh)_~*5)WTIr1-+-&u}?t*SBg(oV>UTsdwg9%<2*EQON$#AZ$qY(@8p6}w1#of5;9i02}Ba8mT#+juI0)~uupznPs{TI<4|W^5MV}@&k@%=D^p+sP0n%2%{G6>H_KwpA4$&z6A{XRC|6sZ`&cT>wGSv&G~NqzB~rw~i+9eY$8}>Me_rjfX2#b>61o_D4c_~qPT?88h8f8wzi^``8Hn9etui`+Q64{HybWq(Hlr7^qm42Kf9R08nU)(9jgbOfr3$4tbJa!o2GQ>_BKwo)fbO;x49ufZ%~6_B>YK5sV!NJT(Jb}kn}mW?_)om7e-V{4o&Q5D)B<kTBoP(T$wpEWn^I&H!Bw0=nnaRt08lEqzkaz+JySPPux(`_P|>lN5UEo}i1J}J?N1}EtX(3rcqpgP48a{89kKinQ{^BirKP782JSg3*iKbn3b-8ER|J$xc2}ZGWl_+LP;FZ;OqH4B8h&gccS^@7%v*uuyF6u4+#BPLJk8Pd6Xt<WM^K+i-IYOsFb2(<9;ruo+!QVHP5J%VwZs_z0_`v-Pc#8hI^tkfHVAaCBYHZ=vf~<GjQRrb9*5ktb7c@r3X7!&W+{`!ZsdAwgSjox&sR1p;FAQOos}%S<Rgxyx5UD$jEzi+E5;ke1&!7QE?`zQ{s+?X;%R@YPOjj})K@cdBp(^M|CG$^i|5hk+Eob$EH5IujjJwVBSgF??_Fr6WV^VIK8@B$B+l<;ti^((<T>)<zT_n*s$ZR2iYn|Fn6o_s!yMHWLsOJz;z3vA?6`tHm_P6$k&*k1fk!Y<g;8U)f<?dvUkdX33QuOSMh4<){qX5BbW#^*(ZUXx7*d2*5FMkW(7e-r(MC%e%;#sC056*<#jk0Q2-%jbVCQBk(J<}C;~mztk_)fA;5!w0X>bw2tsfVM+7AYWYrMuI0JjX7v97=cxFTwA%v|fyE-LJHZZ<JMmsd@1Xh*QkWM*sEbMLdP`qd!ojBc;upp)}o%5%LK0}XWWm`hcrz^iPpZ-10w?-sQbd~{sEJ|;ni12BRfJ<ND#mq`Z*7%@|rF>?W-4T57}ZL?B|RO4({sCH>`Rl?pdl<MG_2Uas@V@1e}qI^8&W`b<%eD^;g+3uHs;G!4ygjs#MiiU@fGm_J?OnzE)5gtaXuO$O!FWSbP#}{#xkx8y!TQI_zk3{FQA^z_;-sOC;hN^X4Z&_Kll$b<A=A9XgqCR^&(7ECawn`&AN<omG``6z31exZovDCsElVh_y<2Hh39IG3NdlMbKITX!i-WmnBuCR0rk*}wz7fGwfOXyI~iD$7ECW2=YS%-3oI%Ns(TNG3?r?iH{(rjRs(CD$E{4#2}l9ee!BGaQ>SU4r{nEFBU=S2C{Kp2T!#*ozV0eC7%Ig8XUQ5Yb@e_7(9ZW*N7$fQ1xUr8|%U*K-75A8t5;)$2Eq75PAfDbu4_p#A8DSbc_LokC&S=c_amr3V{B7L=tIck1$zHf95a@l*qsT#?~kNInUhGv9FTuoOii-oVVjX_LuAl6MSLGdK(7n2KX)0WSBNp^0nGZHb)>Ci+_>Dimk6dyO+Kb@VI(?c=V5d3{H%zhbotJJ*--g+!fze;4Su8UZga{<mPjKu_-EUm2c;fAte4^E0+Eyd9UK2gglETA=g%;|7z?U$D>L`lnqD{@F}CQFiBerOnUdBPXI(AJrJ2<VPEdi3+^9?6PugcLIA3;(B!FASyQ!Kl7)3@8bP);`FUS>|NuQ3M`@fD4uWaxiN$b3KOGJhd=6LK36EHodZE)+Dyd93?ZkY8cy4U_7+0c_mM0Xqz#_ZqgeM%J3Jc=k*=Ew-U#un#CEWr6Y4!sscQRteH3VN_cX|h)|Q~lr^n3?E;;N=H^_*U!8CO9Kd)2ur<59@5!qn>h>jOU6@L<F0n+zD}3*6A<&(J8^=3^xf&pe&p2;hK9L?<jl`>}gmg92PwGJOoSj{*4d0?HkC8FrFA62H-ex?Xmx-hNA|*3agCIV1YL%(snW{Y07G=8H<uICY6;`W-UcXGT%MCS><<hElxsz2X?G$70qUvt%SUw^vK+ypEU?C7dXat}wul8(Cxp4+O_UhW`KRX-4TNOdNSR=utKt_%z4O)PF4`<OtS1RxJlD}o}M`QK&f23lpUXe+jk*_n2J?3MZ5jkTGSFcF;_DLaM5%jbRw(+Qq)vv)quK2<aF0L(-K5M0iUMbgz$LI3sun+M8&bk68U`hZ>e7<_wSC-31O@j`}ZMe*YT?3XYs@2oBEcRq}P4^4Hf|E^{`W7E?xUO@j1}sb0BXZds6q`S2C4A}_pDAU+>3B}*e8^VZSh-h|nCR3*uTEXop^+M{l+kC^24uch>HHGaS=|yt4KAakIsse!rIvsmslRGUkys_+@;M&I`P~|-!RDcbGc4xmZaxjac2!hX3X~lSvY>o5LF*;=n=?JVGd9k}w`It{uDQxmB!T`JOYXSbDkZgd;2;+ZJ2Fp;Ign=VB;liXI=V8#KBN*W^_3zx66dz&VmNAdi@x+lubir9z?4&CE3Elq<y2Px0Zba<M_W0|*>SPkHjAQCsmD0ZfTM||RAmQx<w{M3$~>1k0*ThBr!+!f27hH1f)CvkQbGS<pfU!kmbjCXcuny`Fk?WxaFQkZ1?GK!cl+kk>yP9*Fe9nOJZs9QOfSirg)@|)Tu#oWSzo3a;CM>1lT6J)kJQ2<X$OXUWUnr(n;79iyU$#ZRp4M$9*2&3f?dv1qtzz?7^p>M$;?x+)frUD5|cDpO2yo|dh|+NA3+#&(ao{GQF@$PuGtYmYNz407?K?5psxz7X;VOq)@GGjXZ$Ffu`(;GRUp_*RMUu;|ENon7PeK3iYS;*17d$GjgB!2p`v7OhbmDsE+9A@SbqMlzK%PkVG@fJj%z&B%)_F_*o#m^_D)7~OM$r?>!E%CO<4x6>>)c2JQ`HUV5K~PlCbpFtorIQz1X^VDgh!IRN<t&ZHaH&$Jo}Ds;&(1b%8NjTSeV5OC!D3EZn&f$eYKmW0i7>^OR%u8=gFzQ^r<Z*4;~+#<;w1(K=0r9s@nWyj*;UhQWCCS1|H%1qxzbvHqM~6wgh@lLxLtGjp`~Ook)`zm|Qj1B*Q}4z)#Ga43Kqml`NUajDWrff&@#NCQXD-X@rbwnh!kg)<C7EX`-xO7F(4rO0w^JsD{+9hMlRPppyI7lN8W0R^XMs==0ip4G<lQ%y-r#_;xoZ3@&h1x;qG4=uS5WfZ5g1$>F<lhX6nR<BQ2y}5)f8v@v1*#hC*9YvnXU$}>6aTaDMz+0kz*{dmOFO!B-XT|R6){HpQg}XqvH5J2y{bY1Ol5*tc5tjU&wO)d)3~B1*(o`Yz@E+x-KY=vmL(4*-D`fP3CP`d0HsRlOcICN+eV8r!TXI$S8Q%tANq!PZFHY{Erl;W#ue^;(zn7&CcMU$4*vE1p0n($-uT?q4ujpy8x)q=|$Nwog$zsZDbtBDryn|02h1}44-xxB2Ij=6}+{zEr1rig7R|ZB<;J+Sz=%t}QjK-~{RlFYoG^De<fJ1s{{c7XL@mUKgli?g)zmCiI#~8N8@c#b+|2!ov"

_ACTIONS = json.loads(zlib.decompress(base64.b85decode(_ROUTE_B85)).decode("utf-8"))

_FR_ITEMS = ("MELON", "MILK", "STRAWBERRY", "WOOL")
_WEED_REPLAY_STEPS = 8

# --- v4 herd overlay knobs ---
_HERD_OVERLAY = False   # cow->sheep conversion proved value-neutral locally
_LIQUIDATE = False      # v37b SERVER verdict (08-25): endgame dump fired every game,
                        # zero mirror ties in 65 eps, 1413 vs v33's 1621-at-same-age.
                        # Tie-bank >> $ salvage. Keep OFF unless tie field dies.
_DRAIN_EVERY_TURN = False  # v34 poison: per-turn _shed_drain broke mirror ties
_WHEAT_GUARD = True     # v38 keeps ONLY this wrapper fix (v37a fix #1): rescues
                        # morning wheat buys lost to full-shed per-unit failures.
                        # Moved OUT of the _LIQUIDATE block so it survives alone.
_WOOL_SPLIT = False     # v37b server verdict: no measurable gain, adds divergence
_WOOL_SPLIT_MIN = 16    # only split sells >= this many units
_LIQUIDATE_FROM = 696   # final day only -- do not preempt scheduled premium sales
_IDLE_COLLECT = False   # extra fert sales cannibalize our own 300-unit program's price
_COW_KEEP = 4
_BASE_COWS = 8
_BASE_SHEEP = 4
_FEED_GUARD = False
_FEED_MIN_MULT = 0.5
_FEED_MAX_BUY = 12
_OVERFLOW_AT = 92
_DRAIN_ITEMS = ("WOOL", "STRAWBERRY", "MELON", "MILK")
_WOOL_RESERVE = 2
_FERT_RESERVE = 2       # sell shed fertilizer above this every emission
_FERT_PX_GATE = 55      # stop extra fertilizer sales below this price
_FERT_EXTRA_CAP = 400   # max extra (beyond scheduled program) units to sell

# --- v35 expansion layer (appended crew; base program untouched) ---
_X_ON = False             # master switch
_X_CREW = 2               # extra day-labor hands hired on day 10
_X_HIRE_FROM = 243        # first emission allowed to append crew HIREs (d10 h3)
_X_HIRE_TO = 588          # last emission to hire crew (d24 h12): later days cost
                          # fib-ladder increments of $1.6-4.2k/day and outweigh output
_X_HIRE_MARGIN = 300      # keep this much money after paying the crew wage
_X_TARGET_SHEEP = 0       # extra sheep maintained on _X_PASTURES (0 = none)
_X_LAND_ON = False        # SE land purchase rider
_X_BUY_MONEY_EARLY = 3000 # money gate for sheep buys before _X_BUY_LATE_FROM
_X_BUY_MONEY_LATE = 5000  # money gate afterwards
_X_BUY_LATE_FROM = 336    # emission from which the higher money gate applies (d14)
_X_WHEAT_MIN = 16         # shed wheat floor for (base herd + expansion) daily feed
_X_WHEAT_FROM = 240       # expansion era only (d10+): never compete with base cow buys
_X_WHEAT_MAX_BUY = 12
_X_WHEAT_HOUR = 18        # emission hour for the wheat top-up rider
_X_WHEAT_MONEY = 200
# SE quadrant: the decoded schedule only ever buys NE+SW, so all 25 SE tiles
# are untouched by every base op for the whole season. One appended BUY_LAND
# (~$4k for the third parcel) unlocks 25 virgin tiles next to the shed.
_X_LAND_FROM = 250        # first emission allowed to append BUY_LAND (d10 h10)
_X_LAND_TO = 456          # retry window (through d18 h24)
_X_LAND_MARGIN = 2600     # keep this much money after paying for the land
_X_PASTURES = ((5, 6), (6, 6), (7, 6), (5, 7), (6, 7), (7, 7))  # build order
_X_BLOCK_A = ((5, 6), (6, 6), (7, 6))   # crew hand 0 routine set
_X_BLOCK_B = ((5, 7), (6, 7), (7, 7))   # crew hand 1 routine set
_X_SHED_TILES = ((4, 4), (5, 4), (4, 5), (5, 5))
_X_SHED_PICKUP_A = (5, 5)   # crew hand 0 pickup spot
_X_SHED_PICKUP_B = (4, 5)   # crew hand 1 pickup spot

# --- v39 generator: SE quadrant + tended cow pair (planned continuation) ---
# Server forensics (08-25): winners extend the herd past our d9 freeze via a
# PLANNED d9-13 window (+1-2 animals, P14 seen by d13). Wrapper overlays failed
# 6 ways because appended crews pay marginal fib wages; here the crew is funded
# WAGE-NEUTRALALLY (cut the day's ladder-top base HIREs, re-spend identical fib
# slots) and every op reads LIVE obs state. SE ($4k, LAND_ORDER[2]) is virgin:
# the base schedule only ever owns NW+NE+SW.
_V39_ON = False            # master switch (OFF => byte-identical v38/v33)
_V39_CREW = 2              # tended-cow hands (wage-neutral slots)
_V39_COWS = 2              # extra cows beyond base 8
_V39_LAND_FROM = 250       # first emission allowed to append BUY_LAND (d10 h10)
_V39_LAND_TO = 480         # retry window through d20
_V39_LAND_MARGIN = 3200    # cash floor AFTER paying $4k (base d11+ has income)
_V39_COW_MONEY = 2600      # per-cow cash gate (cow $400 + feed buffer)
_V39_HIRE_FROM = 264       # crew hiring window opens d11 h0
_V39_HIRE_TO = 600         # last emission to hire crew (d25)
_V39_HIRE_MARGIN = 700     # min money after wage bill
_V39_WHEAT_MIN = 18        # shed wheat floor: base 12 feeds + 2 crew cows
_V39_WHEAT_FROM = 264      # expansion era only (d11+)
_V39_WHEAT_MAX_BUY = 10
_V39_FERT_SELL_MIN = 8     # sell shed fertilizer above this many units...
_V39_FERT_PX_MIN = 35      # ...only while price >= this (curve decays to ~$33)
_V39_FERT_SELL_QTY = 4
# Cow blocks in SE (build order): hand A tends row y=6, hand B row y=7.
_V39_PASTURES = ((5, 6), (6, 6), (7, 6), (5, 7), (6, 7), (7, 7))
_V39_BLOCK_A = ((5, 6), (6, 6), (7, 6))
_V39_BLOCK_B = ((5, 7), (6, 7), (7, 7))

_TOWN_INTERVAL = 24   # competition townCenterSellInterval (verified from server replays)
_SHOP_INTERVAL = 4
_SHOP_PRODUCTS = {
    "BAKERY": ("EGG", "WHEAT"),
    "PIZZA_SHOP": ("MILK", "TOMATO", "WHEAT"),
    "BRUNCH_SPOT": ("EGG", "WHEAT", "STRAWBERRY"),
    "YARN_STORE": ("WOOL",),
    "ICE_CREAM_SHOP": ("STRAWBERRY", "MILK", "WHEAT"),
    "PET_CAFE": ("CARROT",),
    "SMOOTHIE_SHOP": ("STRAWBERRY", "MILK"),
    "FARMERS_MARKET": ("WHEAT", "CARROT", "TOMATO", "STRAWBERRY"),
}

_SEATS = {}


def _fresh():
    return {"last_step": -1, "repairs": {}, "due_step": -1, "due": {}, "exec_turn": 0}


def _get(value, key, default=None):
    if isinstance(value, dict):
        return value.get(key, default)
    return getattr(value, key, default)


def _seat(obs):
    return 1 if int(_get(obs, "player", 0) or 0) == 1 else 0


def _farm(obs, seat):
    farms = list(_get(obs, "farms", []) or [])
    return farms[seat] if seat < len(farms) else {}


def _copy_action(action):
    a = copy.deepcopy(action or {})
    return {
        "farmer": list(a.get("farmer") or ["PASS"]),
        "hands": [list(h or ["PASS"]) for h in (a.get("hands") or [])],
        "market": [list(o) for o in (a.get("market") or [])],
    }


def _align_hands(action, n_hands):
    hands = list(action.get("hands") or [])
    if len(hands) < n_hands:
        hands.extend([["PASS"]] * (n_hands - len(hands)))
    action["hands"] = [list(h or ["PASS"]) for h in hands[:n_hands]]
    return action


def _tile_at(farm, pos):
    try:
        x, y = int(pos[0]), int(pos[1])
        return list(_get(farm, "tiles", []) or [])[y][x]
    except Exception:
        return "LOCKED"


def _trace_unit_action(step, actor_index):
    """Scheduled op for a unit at `step`; actor_index -1 = farmer, >=0 = hand."""
    idx = max(0, min(int(step), len(_ACTIONS) - 1))
    trace = _ACTIONS[idx] or {}
    if actor_index < 0:
        return list(trace.get("farmer") or ["PASS"])
    hands = trace.get("hands") or []
    return list(hands[actor_index] if actor_index < len(hands) else ["PASS"])


def _weed_repair(action, step, seat, farm, sched_idx=0, server_mode=False,
                 n_base_rows=None):
    """DIG weeds blocking scheduled PLANT/BUILD ops, then replay that unit's
    schedule shifted one emission later (repairs delay work by one turn).
    Indices >= n_base_rows belong to the v35 expansion crew -- their ops are
    generated from live state every turn, so scheduled replay would feed them
    stale base-program rows; repairs are never started for them."""
    st = _SEATS[seat]
    repairs = st["repairs"]
    units = [_get(farm, "farmer"), *list(_get(farm, "hands", []) or [])]
    acts = [action["farmer"], *action["hands"]]
    # ai space: farmer=0, hand k = k+1. Base hands occupy ai 1..n_base_rows;
    # crew hands start at ai n_base_rows+1.
    crew_floor = len(units) if n_base_rows is None else n_base_rows + 1

    # 1) continue ongoing repairs (unit lost? drop it)
    for ai in sorted(list(repairs)):
        if ai >= len(acts):
            del repairs[ai]
            continue
        age = step - repairs[ai]["start"]
        if age == 1:
            acts[ai] = list(repairs[ai]["intended"])
        elif 2 <= age <= 1 + _WEED_REPLAY_STEPS:
            # Replay the trace from the turn AFTER this repair started.
            base = repairs[ai].get("sched_idx", 0) + (0 if server_mode else 0)
            acts[ai] = _trace_unit_action(base + age - 1, ai - 1)
        else:
            del repairs[ai]

    # 2) start new repairs where the current emission wants to PLANT/BUILD on a weed
    for ai in range(min(len(units), len(acts))):
        if ai in repairs or ai >= crew_floor:
            continue
        intended = acts[ai]
        if not isinstance(intended, list) or not intended:
            continue
        if intended[0] not in ("PLANT", "BUILD_PASTURE", "BUILD_COOP"):
            continue
        tile = _tile_at(farm, units[ai])
        if isinstance(tile, dict) and tile.get("kind") == "WEED":
            repairs[ai] = {"start": step, "intended": list(intended),
                           "sched_idx": int(sched_idx)}
            acts[ai] = ["DIG"]

    action["farmer"] = acts[0]
    action["hands"] = acts[1:]
    return action


def _sell_qty(market, item):
    return sum(
        max(0, int(o[2]))
        for o in market
        if isinstance(o, list) and len(o) >= 3 and o[0] == "SELL" and o[1] == item
    )


def _future_sell_qty(step, item):
    nxt = int(step) + 1
    if not 0 <= nxt < len(_ACTIONS):
        return 0
    return _sell_qty(_ACTIONS[nxt].get("market") or [], item)


def _town_demand(obs, item, step):
    demand = 1 if (item != "FERTILIZER" and step % _TOWN_INTERVAL == 0) else 0
    if step % _SHOP_INTERVAL != 0:
        return demand
    town = _get(obs, "town", {}) or {}
    shops = list(_get(town, "unlocked_shops", []) or [])
    for shop in shops:
        products = _SHOP_PRODUCTS.get(str(shop).upper(), ())
        if item in products:
            demand += 2 if len(products) == 1 else 1
    return demand


def _pickup_reserve(action, item):
    reserve = 0
    for op in [action["farmer"], *action["hands"]]:
        if isinstance(op, list) and len(op) >= 2 and op[0] == "PICKUP" and op[1] == item:
            try:
                reserve += max(0, int(op[2])) if len(op) >= 3 else 1
            except Exception:
                reserve += 1
    return reserve


def _apply_repay(action, st, step):
    """Remove quantities previously pulled forward from this turn's sells."""
    if int(st.get("due_step", -1)) != step:
        return action
    due = {str(k): max(0, int(v)) for k, v in dict(st.get("due", {})).items()}
    kept = []
    for o in action["market"]:
        key = str(o[1]) if len(o) >= 3 else ""
        if len(o) >= 3 and o[0] == "SELL" and due.get(key, 0) > 0:
            q = max(0, int(o[2]))
            take = min(q, due[key])
            q -= take
            due[key] -= take
            if q <= 0:
                continue
            o[2] = q
        kept.append(o)
    action["market"] = kept[:10]
    st["due_step"], st["due"] = -1, {}
    return action


def _front_run(action, st, shed, next_market, item_demands, step):
    """Sell part of next turn's premium goods one turn early (bounded by stock)."""
    moved = {}
    for item in _FR_ITEMS:
        target = _sell_qty(next_market, item)
        if target <= 0 or item_demands.get(item, 0) > 0:
            continue
        stock = max(0, int(_get(shed, item, 0) or 0))
        reserve = _pickup_reserve(action, item) + _sell_qty(action["market"], item)
        quantity = min(target, stock - reserve)
        if quantity <= 0:
            continue
        existing = next(
            (o for o in action["market"]
             if len(o) >= 3 and o[0] == "SELL" and o[1] == item),
            None,
        )
        if existing is not None:
            existing[2] = max(0, int(existing[2])) + quantity
        elif len(action["market"]) < 10:
            action["market"].append(["SELL", item, quantity])
        else:
            continue
        moved[item] = moved.get(item, 0) + quantity
    if moved:
        # The deferred quantity must be deducted from the NEXT emission's
        # orders, i.e. when the next obs arrives (step+1) in both modes.
        st["due_step"] = step + 1
        st["due"] = moved
    return action


# ---------------- v4 herd overlay ----------------

def _count_animals(farm):
    n_cow = n_sheep = 0
    for row in list(_get(farm, "tiles", []) or []):
        for c in (row or []):
            if isinstance(c, dict) and "animal" in c:
                if c.get("animal") == "COW": n_cow += 1
                elif c.get("animal") == "SHEEP": n_sheep += 1
    return n_cow, n_sheep


def _herd_overlay(action, st, farm, shed, exec_turn, priv):
    """Retarget the frozen 8C/4S animal program toward 4C/8S using LIVE state:
    obs shed + per-unit inventories are ground truth, so buy->pickup->place
    chains can never desync. Also rescales milk/wool sale programs to the live
    herd so all production clears the shed."""
    n_cow, n_sheep = _count_animals(farm)
    shed_cow = max(0, int(_get(shed, "COW", 0) or 0))
    shed_sheep = max(0, int(_get(shed, "SHEEP", 0) or 0))

    # ---- market: convert surplus scheduled COW buys into SHEEP ----
    room_for_cows = max(0, _COW_KEEP - (n_cow + shed_cow))
    out_mkt = []
    for o in action["market"]:
        if isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "COW":
            q = max(0, int(o[2]))
            keep = min(q, room_for_cows)
            conv = q - keep
            room_for_cows -= keep
            if keep > 0:
                out_mkt.append(["BUY_ANIMAL", "COW", keep])
            if conv > 0:
                out_mkt.append(["BUY_ANIMAL", "SHEEP", conv])
            continue
        out_mkt.append(list(o))
    action["market"] = out_mkt[:10]

    # ---- unit ops: flip species based on live shed / unit inventory ----
    invs = list(_get(priv, "inventories", []) or [])

    def _inv_has(inv, item):
        return max(0, int(_get(inv or {}, item, 0) or 0)) > 0

    for ai, uo in enumerate([action["farmer"], *action["hands"]]):
        if not isinstance(uo, list) or len(uo) < 2:
            continue
        inv = invs[ai] if ai < len(invs) else {}
        if uo[0] == "PICKUP" and uo[1] == "COW":
            if shed_cow <= 0 and shed_sheep > 0:
                uo[1] = "SHEEP"
        elif uo[0] == "PLACE" and uo[1] == "COW":
            if not _inv_has(inv, "COW") and _inv_has(inv, "SHEEP"):
                uo[1] = "SHEEP"

    # ---- sales: keep the ORIGINAL sell program untouched -- oversized orders
    # fail harmlessly at the shed; _shed_drain prevents capacity loss. ----
    return action


def _shed_drain(action, shed):
    """Near the shed cap, push extra sell orders so overflow never discards."""
    total = sum(max(0, int(v or 0)) for v in dict(shed or {}).values()
                if isinstance(v, (int, float)))
    if total < _OVERFLOW_AT:
        return action
    for item in _DRAIN_ITEMS:
        if len(action["market"]) >= 10:
            break
        have = max(0, int(_get(shed, item, 0) or 0))
        if have <= 0:
            continue
        existing = next((o for o in action["market"]
                         if len(o) >= 3 and o[0] == "SELL" and o[1] == item), None)
        if existing is None:
            action["market"].append(["SELL", item, have])
    return action


def _idle_collect(action, farm):
    """Free money: hands scheduled to PASS collect fertilizer instead when they
    stand on an animal tile whose fertilizer is ready. No movement required."""
    units = [_get(farm, "farmer"), *list(_get(farm, "hands", []) or [])]
    acts = [action["farmer"], *action["hands"]]
    for ai in range(min(len(units), len(acts))):
        op = acts[ai]
        if not isinstance(op, list) or (op and op[0] != "PASS"):
            continue
        tile = _tile_at(farm, units[ai])
        if isinstance(tile, dict) and "animal" in tile and tile.get("fertilizer_available"):
            acts[ai] = ["COLLECT_FERTILIZER"]
    action["farmer"] = acts[0]
    action["hands"] = acts[1:]
    return action


def _fert_outlet(action, shed, exec_turn, st):
    """Sell collected surplus fertilizer only while the price holds up.
    Dumping hundreds of units depresses the linear price curve ($0.20/unit)
    and cannibalizes our scheduled program's revenue -- so cap the extra
    volume and stop when price falls below the gate."""
    px = st.get("fert_px")
    if px is None:
        return action
    if int(px) < _FERT_PX_GATE:
        return action
    sold = st.get("fert_extra", 0)
    room = _FERT_EXTRA_CAP - sold
    if room <= 0:
        return action
    have = max(0, int(_get(shed, "FERTILIZER", 0) or 0))
    add = min(have - _FERT_RESERVE, room, 24)
    if add <= 0:
        return action
    existing = next((o for o in action["market"]
                     if len(o) >= 3 and o[0] == "SELL" and o[1] == "FERTILIZER"), None)
    if existing is not None:
        existing[2] = max(int(existing[2]), add)
    elif len(action["market"]) < 10:
        action["market"].append(["SELL", "FERTILIZER", add])
    else:
        return action
    st["fert_extra"] = sold + add
    return action


def _feed_guard(action, farm, shed, exec_turn):
    """Once a day near dusk, top up shed wheat so the bigger herd never starves."""
    if exec_turn % _TOWN_INTERVAL != 18:
        return action
    n_cow, n_sheep = _count_animals(farm)
    n_anim = n_cow + n_sheep
    if n_anim == 0 or len(action["market"]) >= 10:
        return action
    wheat = max(0, int(_get(shed, "WHEAT", 0) or 0))
    if wheat >= n_anim * _FEED_MIN_MULT:
        return action
    buy = min(_FEED_MAX_BUY, max(0, n_anim * 2 - wheat))
    if buy > 0:
        action["market"].append(["BUY_PRODUCT", "WHEAT", buy])
    return action


def _shed_headroom(shed, cap=100):
    total = sum(max(0, int(v or 0)) for v in dict(shed or {}).values()
                if isinstance(v, (int, float)))
    return max(0, cap - total)


def _wheat_guard(action, farm, shed, exec_turn):
    """v37a fix #1: the >=1.32.4 engine makes BUY_PRODUCT fail per-unit while
    the shed is at capacity. The schedule's morning wheat buys fire right after
    the overnight auto-drop fills the shed and silently vanish (measured in
    server replays: d16/d26 buys lost while feeding drains 15+ that day).
    Remedy: when a buy-bearing emission opens with <2 free slots, front-load
    sells of items this same emission was going to sell later anyway (list
    order => our sells commit before our buys), then re-queue the buys."""
    if _shed_headroom(shed) >= 2:
        return action
    mkt = [o for o in (action.get("market") or []) if isinstance(o, list) and o]
    buys = [o for o in mkt if o[0] == "BUY_PRODUCT" or o[0] == "BUY_SEED"]
    if not buys:
        return action
    sells = [(i, o) for i, o in enumerate(mkt) if o[0] == "SELL"]
    if not sells:
        return action
    keep = {id(o) for _, o in sells}
    others = [o for o in mkt if id(o) not in keep]
    # largest quantities first: more slots freed per order
    sells.sort(key=lambda t: -max(0, int(t[1][2])) if len(t[1]) >= 3 else 1)
    rebuilt = [o for _, o in sells] + others + buys[: 10 - len(sells)]
    action["market"] = rebuilt[:10]
    return action


def _wool_split(action, st, shed, exec_turn):
    """v37b fix #2: the wool price curve is steep near market I0, so a big
    same-emission dump walks the quote down unit by unit. Defer half to the
    next emission (town consumption recovers the price in between). Skipped
    on turns where _front_run already moved premium goods (no stacking)."""
    # 1) repay wool deferred from the previous emission
    if int(st.get("due2_step", -1)) == int(exec_turn):
        add = max(0, int(st.get("due2", 0) or 0))
        st["due2_step"], st["due2"] = -1, 0
        stock = max(0, int(_get(shed, "WOOL", 0) or 0))
        add = min(add, stock)
        if add > 0:
            ex = next((o for o in action["market"]
                       if len(o) >= 3 and o[0] == "SELL" and o[1] == "WOOL"), None)
            if ex is not None:
                ex[2] = max(0, int(ex[2])) + add
            elif len(action["market"]) < 10:
                action["market"].append(["SELL", "WOOL", add])
    # 2) split this emission's oversized wool sell
    if st.get("due_step") == int(exec_turn) + 1 and st.get("due"):
        return action  # front-run active this turn; keep identity
    ex = next((o for o in action["market"]
               if len(o) >= 3 and o[0] == "SELL" and o[1] == "WOOL"), None)
    if ex is None:
        return action
    q = max(0, int(ex[2]))
    if q < _WOOL_SPLIT_MIN:
        return action
    half = q // 2
    ex[2] = q - half
    st["due2_step"] = int(exec_turn) + 1
    st["due2"] = half
    return action


def _endgame_liquidate(action, shed, exec_turn):
    """Final day: dump everything sellable -- dead inventory earns zero.
    Restricted to the last day so scheduled sales keep their premium timing."""
    if exec_turn < _LIQUIDATE_FROM:
        return action
    for item in ("WOOL", "MILK", "STRAWBERRY", "MELON", "FERTILIZER"):
        if len(action["market"]) >= 10:
            break
        have = max(0, int(_get(shed, item, 0) or 0))
        if have <= 0:
            continue
        existing = next((o for o in action["market"]
                         if len(o) >= 3 and o[0] == "SELL" and o[1] == item), None)
        if existing is not None:
            existing[2] = max(int(existing[2]), have)
        else:
            action["market"].append(["SELL", item, have])
    return action


# ---------------- v35 expansion layer ----------------
# Appended day-labor crew + 6 extra sheep on dedicated SW pastures. The base
# program's rows/orders are never modified: crew HIREs are appended after the
# last base market order (tail hand indices bind to tail rows), and crew unit
# ops overwrite only rows past the base row count. All decisions read LIVE obs
# (shed, inventories, tile flags) so drift self-corrects.

def _x_tile(farm, x, y):
    try:
        return list(_get(farm, "tiles", []) or [])[y][x]
    except Exception:
        return "LOCKED"


def _x_animals_on(farm, wanted):
    out = {}
    for y, row in enumerate(list(_get(farm, "tiles", []) or [])):
        for x, c in enumerate(row or []):
            if isinstance(c, dict) and "animal" in c and c["animal"] == "SHEEP" \
                    and (x, y) in wanted:
                out[(x, y)] = c
    return out


def _x_empty_pastures(farm):
    n = 0
    for row in list(_get(farm, "tiles", []) or []):
        for c in (row or []):
            if isinstance(c, dict) and c.get("kind") == "PASTURE" and "animal" not in c:
                n += 1
    return n


def _x_built(farm):
    n = 0
    for (px, py) in _X_PASTURES:
        c = _x_tile(farm, px, py)
        if isinstance(c, dict) and c.get("kind") == "PASTURE":
            n += 1
    return n


def _x_step(pos, tgt):
    dx, dy = tgt[0] - pos[0], tgt[1] - pos[1]
    if dx:
        return ["EAST"] if dx > 0 else ["WEST"]
    if dy:
        return ["SOUTH"] if dy > 0 else ["NORTH"]
    return ["PASS"]


def _fib(n):
    a, b = 1, 1
    for _ in range(int(max(0, n))):
        a, b = b, a + b
    return a


def _x_crew_row(ci, pos, farm, priv, inv, shed, idx):
    """Decide one crew hand's op. Priority: place carried sheep > URGENT feed
    (escape imminent) > refill wheat > feed > care > harvest > fetch new
    sheep > build (hand0) > pass. Keeping installed animals alive always
    outranks fetching replacements."""
    block = _X_BLOCK_A if ci == 0 else _X_BLOCK_B
    pickup_spot = _X_SHED_PICKUP_A if ci == 0 else _X_SHED_PICKUP_B
    mine = _x_animals_on(farm, set(block))

    def inv_qty(item):
        return max(0, int(_get(inv or {}, item, 0) or 0))

    def empty_own_pasture():
        for (px, py) in block:
            c = _x_tile(farm, px, py)
            if isinstance(c, dict) and c.get("kind") == "PASTURE" and "animal" not in c:
                return (px, py)
        return None

    # 1) carry a sheep to its pasture
    if inv_qty("SHEEP") > 0:
        tgt = empty_own_pasture()
        if tgt is not None:
            return ["PLACE", "SHEEP"] if pos == tgt else _x_step(pos, tgt)

    # 2) rescue: any of my sheep one missed meal from escaping
    if inv_qty("WHEAT") > 0:
        for p, c in mine.items():
            if int(c.get("consecutive_unfed", 0) or 0) >= 1:
                return ["FEED"] if pos == p else _x_step(pos, p)

    # 3) refill wheat if any of my sheep still needs feeding today
    need_feed = any(not c.get("fed_today") for c in mine.values())
    if need_feed and inv_qty("WHEAT") == 0 \
            and max(0, int(_get(shed, "WHEAT", 0) or 0)) > 0:
        if pos == pickup_spot:
            return ["PICKUP", "WHEAT", 4]
        return _x_step(pos, pickup_spot)

    # 4) routine feed / care / harvest on my block
    for p, c in mine.items():
        if not c.get("fed_today") and inv_qty("WHEAT") > 0:
            return ["FEED"] if pos == p else _x_step(pos, p)
    for p, c in mine.items():
        if not c.get("cared_today"):
            return ["CARE"] if pos == p else _x_step(pos, p)
    for p, c in mine.items():
        if int(c.get("yield_units", 0) or 0) > 0:
            return ["HARVEST"] if pos == p else _x_step(pos, p)

    # 5) fetch a sheep from the shed: whoever arrives first takes the next one
    if max(0, int(_get(shed, "SHEEP", 0) or 0)) >= 1 and empty_own_pasture() is not None:
        if pos == pickup_spot:
            return ["PICKUP", "SHEEP", 1]
        return _x_step(pos, pickup_spot)

    # 6) builder (hand0 only): expand the pasture staircase
    if ci == 0 and _x_built(farm) < len(_X_PASTURES):
        for (px, py) in _X_PASTURES:
            c = _x_tile(farm, px, py)
            if isinstance(c, dict) and c.get("kind") == "WEED":
                return ["DIG"] if pos == (px, py) else _x_step(pos, (px, py))
            if c is None:
                return ["BUILD_PASTURE"] if pos == (px, py) else _x_step(pos, (px, py))
    return ["PASS"]


def _x_expand(action, st, obs, farm, idx, n_base_rows):
    priv = _get(obs, "private", {}) or {}
    shed = _get(priv, "shed", {}) or {}
    money = int(_get(farm, "money", 0) or 0)
    hour = idx % 24
    day = idx // 24

    # ---- market riders ----
    # Never compete with the base program's own capital orders this turn:
    # squeezing cash under a queued BUY_SEED/BUY_ANIMAL makes THAT order fail,
    # which shifts hand indices and desyncs the whole base program.
    base_capital_pending = any(
        isinstance(o, list) and o and o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND")
        for o in action["market"])
    # sheep buys: retry daily until the target herd stands on our pastures
    my_sheep = len(_x_animals_on(farm, set(_X_PASTURES)))
    pending = max(0, int(_get(shed, "SHEEP", 0) or 0))
    for inv in list(_get(priv, "inventories", []) or []):
        pending += max(0, int(_get(inv or {}, "SHEEP", 0) or 0))
    gate = _X_BUY_MONEY_LATE if idx >= _X_BUY_LATE_FROM else _X_BUY_MONEY_EARLY
    if _X_TARGET_SHEEP > 0 and my_sheep + pending < _X_TARGET_SHEEP \
            and money >= gate \
            and _x_built(farm) > 0 and not base_capital_pending \
            and len(action["market"]) < 10:
        action["market"].append(["BUY_ANIMAL", "SHEEP", 1])

    # wheat logistics: total herd demand = base FEED ops (~12/day) + expansion
    # (~6-8/day). Only active in the EXPANSION ERA (day 10+): earlier, the
    # base program self-manages and -- critical lesson -- squeezing cash here
    # bounces the base schedule's own $400-per-cow purchases (permanently
    # losing the animals). Fire every turn while below target; commits cannot
    # fail once queued (cash -> shed).
    if idx >= _X_WHEAT_FROM and money >= _X_WHEAT_MONEY \
            and max(0, int(_get(shed, "WHEAT", 0) or 0)) < _X_WHEAT_MIN \
            and len(action["market"]) < 10:
        need = _X_WHEAT_MIN - max(0, int(_get(shed, "WHEAT", 0) or 0))
        action["market"].append(
            ["BUY_PRODUCT", "WHEAT", min(_X_WHEAT_MAX_BUY, max(need, 4) + 4)])

    # expansion wool outlet: the base sell program is sized for 4 sheep, so
    # our extra ~50% wool production accumulates and eventually chokes the
    # shed to cap (EOD drop then DISCARDS base milk/berries). Sell surplus in
    # small bursts under real shed pressure -- wool price impact is minor
    # because the base program itself already drives wool past I0 on sale days.
    total_shed = sum(max(0, int(v or 0)) for v in dict(shed or {}).values()
                     if isinstance(v, (int, float)))
    wool = max(0, int(_get(shed, "WOOL", 0) or 0))
    if idx >= _X_WHEAT_FROM and total_shed >= 55 and wool >= 6 \
            and len(action["market"]) < 10:
        action["market"].append(["SELL", "WOOL", min(wool - 4, 12)])

    # fourth land parcel (SE): the base schedule buys NE (d6) and SW (d10),
    # so from d10 on we hold 3 parcels and SE is purchasable for $4k
    # (LAND_PRICES[2]) -- 25 virgin tiles next to the shed.
    unlocked = list(_get(farm, "unlocked_quadrants", []) or [])
    if _X_LAND_ON and _X_LAND_FROM <= idx <= _X_LAND_TO and len(unlocked) == 3 \
            and money >= (1000, 2000, 4000)[len(unlocked) - 1] + _X_LAND_MARGIN \
            and len(action["market"]) < 10:
        action["market"].append(["BUY_LAND"])

    # crew hires: retried each turn until affordable, every day from day 10 on;
    # appended AFTER all base orders so base wage costs stay untouched. We
    # record the live hand count at fire time: those next-spawning hands are
    # exactly the crew (spawn order = execution order), immune to base hires
    # failing elsewhere in the queue.
    # crew hires -- WAGE-NEUTRAL FUNDING (the core v36 idea): the fib ladder
    # charges by TOTAL hires/day, so we don't append (that inflates every
    # later hire). Instead, at the day's FIRST hire-bearing emission we cut
    # the _X_CREW ladder-top (most expensive, lowest-seniority) base hires
    # and re-spend those identical fib slots on flock-tending hands. The
    # day's total hire count -- and the whole wage bill -- matches base
    # exactly; the crew is paid out of reallocated slots, not new money.
    mkt_q = action["market"]
    base_hires = sum(1 for o in mkt_q if o and o[0] == "HIRE")
    if (_X_HIRE_FROM <= idx <= _X_HIRE_TO and hour <= 2
            and int(st.get("x_hire_day", -1)) != day
            and base_hires >= _X_CREW
            and money >= _X_HIRE_MARGIN + 700
            and len(mkt_q) <= 10):
        cut = 0
        for i in range(len(mkt_q) - 1, -1, -1):
            if cut >= _X_CREW:
                break
            if mkt_q[i] and mkt_q[i][0] == "HIRE":
                del mkt_q[i]
                cut += 1
        st["x_crew_idx"] = len(list(_get(farm, "hands", []) or [])) \
            + sum(1 for o in mkt_q if o and o[0] == "HIRE")
        st["x_crew_n"] = _X_CREW
        st["x_hire_day"] = day
        for _ in range(_X_CREW):
            action["market"].append(["HIRE"])

    # ---- crew unit rows (at the indices recorded when the crew spawned) ----
    hands_live = list(_get(farm, "hands", []) or [])
    invs = list(_get(priv, "inventories", []) or [])
    c_start = int(st.get("x_crew_idx", -1))
    c_n = int(st.get("x_crew_n", 0) or 0)
    if c_start >= 0 and c_n > 0:
        for ci in range(c_n):
            hi = c_start + ci
            if hi >= len(hands_live):
                continue  # not spawned (yet)
            pos = tuple(hands_live[hi])
            # inventories[0] = farmer; hand k's inventory = inventories[k+1]
            inv = invs[hi + 1] if hi + 1 < len(invs) else {}
            while len(action["hands"]) <= hi:
                action["hands"].append(["PASS"])
            action["hands"][hi] = _x_crew_row(ci, pos, farm, priv, inv, shed, idx)
    return action


# ------------------------- v39 generator layer -------------------------

def _v39_animals_on(farm, wanted):
    out = {}
    for y, row in enumerate(list(_get(farm, "tiles", []) or [])):
        for x, c in enumerate(row or []):
            if isinstance(c, dict) and "animal" in c and c["animal"] == "COW" \
                    and (x, y) in wanted:
                out[(x, y)] = c
    return out


def _v39_built(farm):
    n = 0
    for (px, py) in _V39_PASTURES:
        c = _x_tile(farm, px, py)
        if isinstance(c, dict) and c.get("kind") == "PASTURE":
            n += 1
    return n


def _v39_cow_row(ci, pos, farm, priv, inv, shed, idx):
    """One crew hand's op over its SE cow block. Priority: place carried cow >
    rescue feed (escape imminent) > refill wheat > feed > care > harvest >
    fetch cow > build (hand0) > gather fertilizer > pass."""
    block = _V39_BLOCK_A if ci == 0 else _V39_BLOCK_B
    pickup_spot = (5, 5) if ci == 0 else (4, 5)
    mine = _v39_animals_on(farm, set(block))

    def inv_qty(item):
        return max(0, int(_get(inv or {}, item, 0) or 0))

    def empty_own_pasture():
        for (px, py) in block:
            c = _x_tile(farm, px, py)
            if isinstance(c, dict) and c.get("kind") == "PASTURE" and "animal" not in c:
                return (px, py)
        return None

    # 1) carry a cow to its pasture
    if inv_qty("COW") > 0:
        tgt = empty_own_pasture()
        if tgt is not None:
            return ["PLACE", "COW"] if pos == tgt else _x_step(pos, tgt)

    # 2) rescue: any of my cows one missed meal from escaping
    if inv_qty("WHEAT") > 0:
        for p, c in mine.items():
            if int(c.get("consecutive_unfed", 0) or 0) >= 1:
                return ["FEED"] if pos == p else _x_step(pos, p)

    # 3) refill wheat if any of my cows still needs feeding today
    need_feed = any(not c.get("fed_today") for c in mine.values())
    if need_feed and inv_qty("WHEAT") == 0 \
            and max(0, int(_get(shed, "WHEAT", 0) or 0)) > 0:
        if pos == pickup_spot:
            return ["PICKUP", "WHEAT", 4]
        return _x_step(pos, pickup_spot)

    # 4) routine feed / care / harvest on my block (care banks +1/day bonus)
    for p, c in mine.items():
        if not c.get("fed_today") and inv_qty("WHEAT") > 0:
            return ["FEED"] if pos == p else _x_step(pos, p)
    for p, c in mine.items():
        if not c.get("cared_today"):
            return ["CARE"] if pos == p else _x_step(pos, p)
    for p, c in mine.items():
        if int(c.get("yield_units", 0) or 0) > 0:
            return ["HARVEST"] if pos == p else _x_step(pos, p)

    # 5) fetch a cow from the shed when one of my pastures stands empty
    if max(0, int(_get(shed, "COW", 0) or 0)) >= 1 and empty_own_pasture() is not None:
        if pos == pickup_spot:
            return ["PICKUP", "COW", 1]
        return _x_step(pos, pickup_spot)

    # 6) builder (hand0 only): expand the SE staircase. Pre-purchase, SE tiles
    #    are the string "LOCKED" -- skip them (never path onto them).
    if ci == 0 and _v39_built(farm) < len(_V39_PASTURES):
        for (px, py) in _V39_PASTURES:
            c = _x_tile(farm, px, py)
            if c == "LOCKED":
                continue
            if isinstance(c, dict) and c.get("kind") == "WEED":
                return ["DIG"] if pos == (px, py) else _x_step(pos, (px, py))
            if c is None:
                return ["BUILD_PASTURE"] if pos == (px, py) else _x_step(pos, (px, py))

    # 7) idle: gather available fertilizer (keep inventory headroom for wheat)
    if inv_qty("WHEAT") == 0 and inv_qty("FERTILIZER") < 3:
        for p, c in mine.items():
            if c.get("fertilizer_available"):
                return ["COLLECT_FERTILIZER"] if pos == p else _x_step(pos, p)
    return ["PASS"]


def _v39_expand(action, st, obs, farm, idx):
    """Market riders + crew rows for the planned SE continuation. Every rider
    is gated so it can never squeeze cash under a queued base capital order."""
    priv = _get(obs, "private", {}) or {}
    shed = _get(priv, "shed", {}) or {}
    money = int(_get(farm, "money", 0) or 0)
    hour = idx % 24
    day = idx // 24
    unlocked = list(_get(farm, "unlocked_quadrants", []) or [])

    base_capital_pending = any(
        isinstance(o, list) and o and o[0] in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND")
        for o in action["market"])

    # ---- market riders ----
    # SE land ($4k, LAND_ORDER[2]): base already owns NE+SW (len==3) by d10,
    # so SE is the NEXT parcel -- fire on len==3. (Seed-trace lesson: gating
    # on len==2 never fires; the base makes its own SW purchase at d10 h0.)
    if _V39_LAND_FROM <= idx <= _V39_LAND_TO and len(unlocked) == 3 \
            and money >= 4000 + _V39_LAND_MARGIN \
            and not base_capital_pending \
            and len(action["market"]) < 10 \
            and int(st.get("v39_land_day", -1)) != day:
        action["market"].append(["BUY_LAND"])
        st["v39_land_day"] = day

    # cows: buy toward target once SE is LIVE (len==4) and a pasture exists.
    se_live = len(unlocked) >= 4
    my_cows = len(_v39_animals_on(farm, set(_V39_PASTURES)))
    pending = max(0, int(_get(shed, "COW", 0) or 0))
    for inv in list(_get(priv, "inventories", []) or []):
        pending += max(0, int(_get(inv or {}, "COW", 0) or 0))
    if se_live and my_cows + pending < _V39_COWS \
            and money >= _V39_COW_MONEY \
            and _v39_built(farm) > 0 and not base_capital_pending \
            and len(action["market"]) < 10:
        action["market"].append(["BUY_ANIMAL", "COW", 1])

    # wheat logistics for the enlarged herd. DEFUSED after seed-1 trace: fire
    # only on a REAL deficit below the base's own operating floor, never
    # against base capital orders, never near shed cap (EOD discard risk).
    total_shed_pre = sum(max(0, int(v or 0)) for v in dict(shed or {}).values()
                         if isinstance(v, (int, float)))
    if idx >= _V39_WHEAT_FROM and not base_capital_pending \
            and money >= 3000 and total_shed_pre <= 88 \
            and max(0, int(_get(shed, "WHEAT", 0) or 0)) < 12 \
            and len(action["market"]) < 10:
        need = 14 - max(0, int(_get(shed, "WHEAT", 0) or 0))
        action["market"].append(["BUY_PRODUCT", "WHEAT", min(6, max(need, 2))])

    # fertilizer outlet: the base program collects far less than it could;
    # sell surplus above reserve while the quote is still worth taking
    mkt = _get(obs, "market", {}) or {}
    prices = _get(mkt, "prices", {}) or {}
    px_fert = prices.get("FERTILIZER") if isinstance(prices, dict) else None
    fert = max(0, int(_get(shed, "FERTILIZER", 0) or 0))
    if fert > _FERT_RESERVE and (px_fert is None or int(px_fert) >= _V39_FERT_PX_MIN) \
            and len(action["market"]) < 10:
        qty = min(fert - _FERT_RESERVE, _V39_FERT_SELL_QTY)
        if qty > 0:
            action["market"].append(["SELL", "FERTILIZER", qty])

    # milk outlet: base SELL quantities are FIXED, sized for 8 cows. Our 2
    # extra cows (+care bonuses) outproduce that program, so surplus piles up
    # and dies at the shed cap. Sell above a working floor, plus bursts under
    # real shed pressure (same logic that keeps the expansion flock liquid).
    milk = max(0, int(_get(shed, "MILK", 0) or 0))
    total_shed = sum(max(0, int(v or 0)) for v in dict(shed or {}).values()
                     if isinstance(v, (int, float)))
    if len(action["market"]) < 10 and \
            ((milk > 26 and day >= 13) or (total_shed >= 58 and milk >= 6)):
        qty = min(milk - 4 if milk > 26 else milk - 2, 16)
        if qty > 0:
            action["market"].append(["SELL", "MILK", qty])

    # crew hires -- APPENDED (v39 revision): the fib ladder charges by TOTAL
    # hires that day, so insertion point is wage-irrelevant; cutting base
    # hires instead deletes their FEED/WATER labor (v36 lesson, re-proven in
    # seed-1 trace). Appended pair costs only the marginal fib slots.
    mkt_q = action["market"]
    if (_V39_HIRE_FROM <= idx <= _V39_HIRE_TO and hour <= 2
            and int(st.get("v39_hire_day", -1)) != day
            and money >= _V39_HIRE_MARGIN + 700
            and len(mkt_q) <= 9
            and len(unlocked) >= 4):
        st["v39_crew_idx"] = len(list(_get(farm, "hands", []) or [])) \
            + sum(1 for o in mkt_q if o and o[0] == "HIRE")
        st["v39_crew_n"] = _V39_CREW
        st["v39_hire_day"] = day
        for _ in range(_V39_CREW):
            action["market"].append(["HIRE"])

    # ---- crew unit rows at recorded indices ----
    hands_live = list(_get(farm, "hands", []) or [])
    invs = list(_get(priv, "inventories", []) or [])
    c_start = int(st.get("v39_crew_idx", -1))
    c_n = int(st.get("v39_crew_n", 0) or 0)
    if c_start >= 0 and c_n > 0:
        for ci in range(c_n):
            hi = c_start + ci
            if hi >= len(hands_live):
                continue  # not spawned yet
            pos = tuple(hands_live[hi])
            inv = invs[hi + 1] if hi + 1 < len(invs) else {}
            while len(action["hands"]) <= hi:
                action["hands"].append(["PASS"])
            action["hands"][hi] = _v39_cow_row(ci, pos, farm, priv, inv, shed, idx)
    return action


def _stan_agent(obs):
    try:
        raw_step = _get(obs, "step", None)
        server_mode = raw_step is None          # Kaggle server omits `step`
        if server_mode:
            day = int(_get(obs, "day", 0) or 0)
            hour = int(_get(obs, "hour", 0) or 0)
            step = day * _TOWN_INTERVAL + hour
        else:
            step = int(raw_step or 0)

        seat = _seat(obs)
        st = _SEATS.get(seat)
        if st is None or step < int(st.get("last_step", -1)) or step == 0:
            _SEATS[seat] = _fresh()
            st = _SEATS[seat]
        st["last_step"] = step
        if 0 <= int(st.get("due_step", -1)) < step and st["due_step"] != step:
            st["due_step"], st["due"] = -1, {}

        # Schedule index of THIS emission. Calibrated on server replays: on the
        # Kaggle server, the response to the obs labelled turn t executes at
        # replay turn t+1 (turn 0 is a discarded warm-up call), so the schedule
        # must be advanced by one; the local library harness is 1:1.
        idx = min(step + 1, len(_ACTIONS) - 1) if server_mode \
            else min(step, len(_ACTIONS) - 1)
        st["exec_turn"] = step + 1 if server_mode else step

        farm = _farm(obs, seat)
        n_hands = len(list(_get(farm, "hands", []) or []))

        action = _copy_action(_ACTIONS[idx])
        if server_mode and step == 0:
            # Turn 0 is consumed by Kaggle's warm-up call, so the schedule's
            # opening market program would never fire. Fold it into our first
            # live emission (turn 1), keeping the turn-1 field ops.
            opening = _ACTIONS[0]
            merged = [list(o) for o in (opening.get("market") or [])]
            for o in (action.get("market") or []):
                if len(merged) >= 10:
                    break
                merged.append(list(o))
            action["market"] = merged[:10]
        elif server_mode and step == 1:
            deferred = [list(o) for o in (_ACTIONS[1].get("market") or [])]
            merged = deferred + [list(o) for o in (action.get("market") or [])]
            action["market"] = merged[:10]

        action = _align_hands(action, n_hands)
        n_base_rows = len(_ACTIONS[min(idx, len(_ACTIONS) - 1)].get("hands") or []) \
            if _X_ON else None
        action = _weed_repair(action, step, seat, farm, idx, server_mode, n_base_rows)
        action = _align_hands(action, n_hands)

        if _HERD_OVERLAY:
            shed_now = _get(_get(obs, "private", {}) or {}, "shed", {}) or {}
            priv = _get(obs, "private", {}) or {}
            action = _herd_overlay(action, st, farm, shed_now, st["exec_turn"], priv)
            if _FEED_GUARD:
                action = _feed_guard(action, farm, shed_now, st["exec_turn"])
        if _IDLE_COLLECT:
            action = _idle_collect(action, farm)
        if _LIQUIDATE:
            shed_now2 = _get(_get(obs, "private", {}) or {}, "shed", {}) or {}
            if _DRAIN_EVERY_TURN:
                action = _shed_drain(action, shed_now2)
            action = _endgame_liquidate(action, shed_now2, st["exec_turn"])
        if _WHEAT_GUARD:
            # v38: independent of _LIQUIDATE (guard is identity-preserving in
            # mirror games -- it only fires when the emission already carries
            # buys AND the shed is full, where base buys would fail anyway).
            shed_now2 = _get(_get(obs, "private", {}) or {}, "shed", {}) or {}
            action = _wheat_guard(action, farm, shed_now2, st["exec_turn"])
        if _X_ON:
            action = _x_expand(action, st, obs, farm, st["exec_turn"], n_base_rows)
        if _V39_ON:
            action = _v39_expand(action, st, obs, farm, st["exec_turn"])

        # Premium market lead: look at the NEXT emission's sells; skip items the
        # town demands on the turn this sale will actually execute.
        nxt = _ACTIONS[min(idx + 1, len(_ACTIONS) - 1)]
        shed = _get(_get(obs, "private", {}) or {}, "shed", {}) or {}
        demands = {item: _town_demand(obs, item, st["exec_turn"]) for item in _FR_ITEMS}
        action = _apply_repay(action, st, step)
        if _WOOL_SPLIT:
            action = _wool_split(action, st, shed, st["exec_turn"])
        action = _front_run(action, st, shed, nxt.get("market") or [], demands, step)
        if _IDLE_COLLECT:
            # last: capped fertilizer outlet only uses slots the premium
            # program left free; gated on live price to avoid self-cannibalization
            st["fert_px"] = ((shed.get("market") or {}) if isinstance(shed, dict) else {}).get("FERTILIZER") \
                or (_get(_get(obs, "market", {}) or {}, "prices", {}) or {}).get("FERTILIZER")
            action = _fert_outlet(action, shed, st["exec_turn"], st)
        return _align_hands(action, n_hands)
    except Exception:
        try:
            n_hands = len(list(_get(_farm(obs, _seat(obs)), "hands", []) or []))
        except Exception:
            n_hands = 0
        return {"farmer": ["PASS"], "hands": [["PASS"]] * n_hands, "market": []}


# ==============================================================================
# v68 Grandmaster Wrapper Stack
# ==============================================================================

_ELASTICITY = {
    "MELON": 3.6,
    "WOOL": 3.2,
    "MILK": 1.6,
    "STRAWBERRY": 1.6,
    "CARROT": 0.7,
    "TOMATO": 0.6,
    "FERTILIZER": 0.4,
    "EGG": 0.2,
    "WHEAT": 0.2,
}
_FRAGILE_ITEMS = ("MELON", "WOOL", "MILK", "STRAWBERRY")
_SELLABLE = ("MELON", "WOOL", "MILK", "STRAWBERRY", "FERTILIZER", "TOMATO", "CARROT", "EGG", "WHEAT")
_TERMINAL_FLUSH_START = 712
_TERMINAL_LAST_DROP = 718


def _shed_dist(pos):
    x, y = int(pos[0]), int(pos[1])
    dx = 0 if 4 <= x <= 5 else (4 - x if x < 4 else x - 5)
    dy = 0 if 4 <= y <= 5 else (4 - y if y < 4 else y - 5)
    return dx + dy


def _move_to_shed(pos):
    x, y = int(pos[0]), int(pos[1])
    if x < 4:
        return ["EAST"]
    if x > 5:
        return ["WEST"]
    if y < 4:
        return ["SOUTH"]
    if y > 5:
        return ["NORTH"]
    return ["DROP"]


def _worker_terminal_action(pos, inv, tile, step, default_act):
    dist = _shed_dist(pos)
    total_load = sum(int(v) for v in inv.values() if isinstance(v, (int, float)) and v > 0)
    tile_yield = int(tile.get("yield_units", 0) or 0) if isinstance(tile, dict) else 0
    if dist == 0:
        if total_load > 0:
            return ["DROP"]
        return default_act
    if total_load > 0 and step + dist >= _TERMINAL_LAST_DROP:
        return _move_to_shed(pos)
    if tile_yield > 0 and step + dist + 1 <= _TERMINAL_LAST_DROP:
        return ["HARVEST"]
    if total_load > 0:
        return _move_to_shed(pos)
    return default_act


def _dollar_impact(item, qty, price):
    try:
        p = float(price)
    except (ValueError, TypeError):
        p = 1.0
    return max(0, int(qty or 0)) * p * _ELASTICITY.get(item, 1.0)


_FRAGILE_MIN_PRICE = 2.0
_FEED_SKIP_START = 384
_FEED_SKIP_END = 712


def _v67_tile_at(tiles, pos):
    try:
        x, y = int(pos[0]), int(pos[1])
    except (ValueError, TypeError, IndexError):
        return None
    if 0 <= y < len(tiles) and 0 <= x < len(tiles[y]):
        tile = tiles[y][x]
        return tile if isinstance(tile, dict) else None
    return None


def _skip_neg_ev_cow_feed(action, obs, step, milk_px, wheat_px):
    """Skip negative-EV cow feeding on deep-glut boards (escape-proof).

    1 wheat/day/cow -> ~1.1 milk/day. When milk is crashed ($1) and wheat is at
    ceiling ($40-50), each feeding burns ~$45 of wheat for ~$1 of milk. Skipping
    every other day halves that burn. The consecutive_unfed < 1 guard guarantees
    animals are never unfed twice in a row (2 consecutive unfed days = escape).
    Sheep are never gated (wool is premium on exactly these boards).
    """
    if not (_FEED_SKIP_START <= step < _FEED_SKIP_END):
        return action
    is_mid_glut = (step < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (step >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if not (is_mid_glut or is_late_neg_ev):
        return action

    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])
    if not tiles:
        return action

    def gate(act_list, pos):
        if not act_list or act_list[0] != "FEED":
            return act_list
        tile = _v67_tile_at(tiles, pos)
        if tile is None or tile.get("animal") != "COW":
            return act_list
        try:
            unfed = int(tile.get("consecutive_unfed", 0) or 0)
        except (ValueError, TypeError):
            unfed = 0
        if unfed >= 1:
            return act_list
        return ["PASS"]

    result = copy.deepcopy(action or {})
    f_pos = farm.get("farmer") or [4, 4]
    result["farmer"] = gate(list(result.get("farmer") or ["PASS"]), f_pos)

    hands_act = [list(h or ["PASS"]) for h in (result.get("hands") or [])]
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(hands_act):
        if idx < len(hands_pos):
            hands_act[idx] = gate(h_act, hands_pos[idx])
    result["hands"] = hands_act
    return result


_TRIAGE_START = 240
_TRIAGE_END = 712
_TRIAGE_SHED_AT = 88
_TRIAGE_RESERVE = 1
_TRIAGE_MAX_ORDERS = 2
_TRIAGE_QTY = 4
_TRIAGE_ITEMS = ("MILK", "STRAWBERRY", "WHEAT", "CARROT", "TOMATO", "EGG", "MELON", "WOOL")


_SHEEP_SUB_FORCE = True
_SHEEP_SUB_DIFF = 2
_SHEEP_SUB_MONEY = 1200
_SHEEP_SUB_BUY_LO = 236
_SHEEP_SUB_BUY_HI = 264
_SHEEP_SUB_PICK_LO = 242
_SHEEP_SUB_PICK_HI = 272
_SHEEP_SUB_PLACE_LO = 248
_SHEEP_SUB_PLACE_HI = 288
_SHEEP_SUB_SEATS = {}


def _v68_count_sheep(farm):
    n = 0
    try:
        for row in (farm.get("tiles", []) or []):
            for t in (row or []):
                if isinstance(t, dict) and t.get("animal") == "SHEEP":
                    n += 1
    except (AttributeError, TypeError):
        pass
    return n


def _suppress_low_ev_fertilizer(action, obs):
    prices = (obs.get("market") or {}).get("prices") or {}
    try:
        fert_price = float(prices.get("FERTILIZER", 100) or 100)
    except (ValueError, TypeError):
        fert_price = 100.0

    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    is_day29 = (step >= 696)
    suppress_fert = (fert_price <= 1.0)

    if not suppress_fert and not is_day29:
        return action

    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    tiles = list(farm.get("tiles", []) or [])

    result = copy.deepcopy(action or {})

    if is_day29 and result.get("market"):
        filtered_market = []
        for order in result["market"]:
            if isinstance(order, (list, tuple)) and order:
                cmd = order[0]
                if cmd in ("BUY_SEED", "BUY_ANIMAL", "BUY_LAND"):
                    continue
                if cmd == "BUY_PRODUCT" and len(order) >= 2 and order[1] == "FERTILIZER":
                    continue
            filtered_market.append(order)
        result["market"] = filtered_market

    farmer_act = list(result.get("farmer") or [])
    if farmer_act and farmer_act[0] == "COLLECT_FERTILIZER" and (suppress_fert or is_day29):
        f_pos = farm.get("farmer") or [4, 4]
        fx, fy = int(f_pos[0]), int(f_pos[1])
        tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
        if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
            result["farmer"] = ["HARVEST"]

    hands_act = [list(h or ["PASS"]) for h in (result.get("hands") or [])]
    hands_pos = farm.get("hands") or []
    for idx, h_act in enumerate(hands_act):
        if h_act and h_act[0] == "COLLECT_FERTILIZER" and (suppress_fert or is_day29):
            if idx < len(hands_pos):
                hx, hy = int(hands_pos[idx][0]), int(hands_pos[idx][1])
                tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
                if isinstance(tile, dict) and int(tile.get("yield_units", 0) or 0) > 0:
                    hands_act[idx] = ["HARVEST"]
    result["hands"] = hands_act
    return result


def _apply_terminal_liquidation(action, obs, step):
    if step < _TERMINAL_FLUSH_START:
        return action
    result = copy.deepcopy(action or {})
    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    farm = farms[seat] if seat < len(farms) else {}
    private = obs.get("private") or {}
    shed = private.get("shed") or {}
    prices = (obs.get("market") or {}).get("prices") or {}
    inventories = private.get("inventories") or []
    tiles = list(farm.get("tiles", []) or [])
    f_pos_raw = farm.get("farmer") or [4, 4]
    farmer_pos = (int(f_pos_raw[0]), int(f_pos_raw[1]))
    farmer_inv = inventories[0] if len(inventories) > 0 else {}
    hands_pos = farm.get("hands") or []

    fx, fy = farmer_pos
    f_tile = tiles[fy][fx] if 0 <= fy < len(tiles) and 0 <= fx < len(tiles[fy]) else None
    result["farmer"] = _worker_terminal_action(farmer_pos, farmer_inv, f_tile, step, list(result.get("farmer") or ["PASS"]))

    hands_act = list(result.get("hands") or [])
    while len(hands_act) < len(hands_pos):
        hands_act.append(["PASS"])
    for h_idx, h_pos_raw in enumerate(hands_pos):
        h_pos = (int(h_pos_raw[0]), int(h_pos_raw[1]))
        h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
        hx, hy = h_pos
        h_tile = tiles[hy][hx] if 0 <= hy < len(tiles) and 0 <= hx < len(tiles[hy]) else None
        orig_act = list(hands_act[h_idx] or ["PASS"])
        hands_act[h_idx] = _worker_terminal_action(h_pos, h_inv, h_tile, step, orig_act)
    result["hands"] = hands_act

    dropped = {}
    if result.get("farmer") == ["DROP"]:
        for it, count in farmer_inv.items():
            if it in _SELLABLE:
                dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))
    for h_idx, h_pos_raw in enumerate(hands_pos):
        if h_idx < len(hands_act) and hands_act[h_idx] == ["DROP"]:
            h_inv = inventories[h_idx + 1] if len(inventories) > h_idx + 1 else {}
            for it, count in h_inv.items():
                if it in _SELLABLE:
                    dropped[it] = dropped.get(it, 0) + max(0, int(count or 0))

    if step in (713, 714, 715):
        cands = []
        for item in _FRAGILE_ITEMS:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                if p <= _FRAGILE_MIN_PRICE:
                    continue
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
        cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
        fragile_sells = [["SELL", item, qty] for _, _, item, qty in cands]

        if len(fragile_sells) < 10:
            fragile_items_sold = set(item for _, _, item, _ in cands)
            other_cands = []
            for item in _SELLABLE:
                if item not in fragile_items_sold:
                    qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
                    if qty > 0:
                        try:
                            p = float(prices.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        if p <= _FRAGILE_MIN_PRICE and item in _FRAGILE_ITEMS:
                            continue
                        other_cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
            other_cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            backfill_sells = [["SELL", item, qty] for _, _, item, qty in other_cands]
            result["market"] = (fragile_sells + backfill_sells)[:10]
        else:
            existing = [
                o for o in (action.get("market") or [])
                if not (isinstance(o, (list, tuple)) and len(o) >= 3 and o[0] == "SELL" and o[1] in _FRAGILE_ITEMS)
            ]
            result["market"] = (fragile_sells + existing)[:10]

    elif step >= 716:
        cands = []
        for item in _SELLABLE:
            qty = int(shed.get(item, 0) or 0) + dropped.get(item, 0)
            if qty > 0:
                try:
                    p = float(prices.get(item, 1) or 1)
                except (ValueError, TypeError):
                    p = 1.0
                cands.append((_dollar_impact(item, qty, p), qty * p, item, qty))
        if cands:
            cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
            result["market"] = [["SELL", item, qty] for _, _, item, qty in cands[:10]]
        else:
            result["market"] = list(action.get("market") or [])

    return result


def agent(obs, configuration=None):
    fallback = int(obs.get("day", 0) or 0) * 24 + int(obs.get("hour", 0) or 0)
    step = int(obs.get("step", fallback) if obs.get("step") is not None else fallback)
    obs["step"] = step

    act = _stan_agent(obs)
    if step == 0:
        try:
            _SHEEP_SUB_SEATS.clear()
        except (AttributeError, TypeError):
            pass
        return act

    px = (obs.get("market") or {}).get("prices") or {}
    try:
        milk_px = float(px.get("MILK", 160) or 160)
    except (ValueError, TypeError):
        milk_px = 160.0
    try:
        wheat_px = float(px.get("WHEAT", 25) or 25)
    except (ValueError, TypeError):
        wheat_px = 25.0
    try:
        wool_px = float(px.get("WOOL", 200) or 200)
    except (ValueError, TypeError):
        wool_px = 200.0

    # 1. EV-Gated Feed Gate:
    # Days 16-27 (step >= 384 and step < 672): Only suppresses if milk is deeply crashed (<= $6)
    # and wheat is near ceiling (>= $35), preventing false-alarm cow starvation while capturing
    # savings when milk is truly dead ($1).
    # Days 28-29 (step >= 672): Suppresses if milk <= $30 and wheat >= $25.
    is_mid_glut = (384 <= step < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (step >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if is_mid_glut or is_late_neg_ev:
        act["market"] = [
            o for o in (act.get("market") or [])
            if not (isinstance(o, (list, tuple)) and len(o) >= 2 and o[0] == "BUY_PRODUCT" and o[1] == "WHEAT")
        ]

    # 2. Clone Detection: Compare live balance and hand count
    seat = 1 if int(obs.get("player", 0) or 0) == 1 else 0
    farms = list(obs.get("farms", []) or [])
    my_farm = farms[seat] if seat < len(farms) else {}
    opp_farm = farms[1 - seat] if (1 - seat) < len(farms) else {}

    is_clone = (
        abs(float(opp_farm.get("money", 0) or 0) - float(my_farm.get("money", 0) or 0)) < 1.0
        and len(opp_farm.get("hands", []) or []) == len(my_farm.get("hands", []) or [])
    )

    # 3. Clone-Gated High-EV Surge Monetization (step < 712)
    # In mirror play (is_clone == True), stays completely dormant to preserve 100% mirror ties
    if not is_clone and step < 712:
        priv = obs.get("private") or {}
        shed = priv.get("shed") or {}
        current_orders = list(act.get("market") or [])
        slots_left = 10 - len(current_orders)

        # A. Peak Wool Exploitation: when wool is high and shed has surplus stock
        shed_wool = max(0, int(shed.get("WOOL", 0) or 0))
        if slots_left > 0 and wool_px >= 160.0 and shed_wool >= 2:
            sell_wool_qty = min(shed_wool - 1, 4)
            if sell_wool_qty > 0:
                current_orders.append(["SELL", "WOOL", sell_wool_qty])
                slots_left -= 1

        # B. Peak Milk Exploitation: when milk surges and shed has surplus stock
        shed_milk = max(0, int(shed.get("MILK", 0) or 0))
        if slots_left > 0 and milk_px >= 180.0 and shed_milk >= 3:
            sell_milk_qty = min(shed_milk - 1, 6)
            if sell_milk_qty > 0:
                current_orders.append(["SELL", "MILK", sell_milk_qty])
                slots_left -= 1

        # C. Shed-Cap Triage: when the shed is near cap, dump the cheapest
        # produce into free slots so premium inflow (wool/milk) is never lost
        # to EOD cap discard. Additive only: never alters schedule orders, so
        # the stan front-run/repay accounting is untouched. Cheapest-first
        # protects premium goods; FERTILIZER excluded (program price).
        if slots_left > 0 and _TRIAGE_START <= step < _TRIAGE_END:
            try:
                shed_total = sum(max(0, int(v or 0)) for v in shed.values())
            except (ValueError, TypeError):
                shed_total = 0
            if shed_total >= _TRIAGE_SHED_AT:
                priced = []
                for item in _TRIAGE_ITEMS:
                    try:
                        q = max(0, int(shed.get(item, 0) or 0))
                    except (ValueError, TypeError):
                        q = 0
                    if q > _TRIAGE_RESERVE:
                        try:
                            p = float(px.get(item, 1) or 1)
                        except (ValueError, TypeError):
                            p = 1.0
                        priced.append((p, item, q))
                priced.sort(key=lambda x: x[0])
                added = 0
                for p, item, q in priced:
                    if slots_left <= 0 or added >= _TRIAGE_MAX_ORDERS:
                        break
                    qty = min(q - _TRIAGE_RESERVE, _TRIAGE_QTY)
                    if qty > 0:
                        current_orders.append(["SELL", item, qty])
                        slots_left -= 1
                        added += 1

        act["market"] = current_orders

    # 4. Sheep-Sub: copy sheep-heavy meta on the last cow-buy chain.
    # Clone-gated (mirror never fires); stage flags pair buy->pickup->places
    # across weed-repair shifts via wide obs-step windows.
    if _SHEEP_SUB_FORCE or ((not is_clone) and step < 712):
        seat_sub = 1 if int(obs.get("player", 0) or 0) == 1 else 0
        try:
            stage = int(_SHEEP_SUB_SEATS.get(seat_sub, 0) or 0)
        except (ValueError, TypeError):
            stage = 0
        if _SHEEP_SUB_FORCE:
            gated = True
        else:
            try:
                my_farm_s = farms[seat_sub] if seat_sub < len(farms) else {}
                opp_farm_s = farms[1 - seat_sub] if (1 - seat_sub) < len(farms) else {}
                diff_s = _v68_count_sheep(opp_farm_s) - _v68_count_sheep(my_farm_s)
                money_s = float(my_farm_s.get("money", 0) or 0)
            except (ValueError, TypeError, AttributeError):
                diff_s, money_s = -99, 0.0
            gated = (diff_s >= _SHEEP_SUB_DIFF and money_s >= _SHEEP_SUB_MONEY)
        if stage == 0 and gated and _SHEEP_SUB_BUY_LO <= step <= _SHEEP_SUB_BUY_HI:
            for o in (act.get("market") or []):
                if (isinstance(o, list) and len(o) >= 3 and o[0] == "BUY_ANIMAL"
                        and o[1] == "COW"):
                    try:
                        if int(o[2]) >= 1:
                            o[1] = "SHEEP"
                            _SHEEP_SUB_SEATS[seat_sub] = 1
                            stage = 1
                            break
                    except (ValueError, TypeError):
                        continue
        if stage == 1 and _SHEEP_SUB_PICK_LO <= step <= _SHEEP_SUB_PICK_HI:
            for ops in [act.get("farmer")] + list(act.get("hands") or []):
                if (isinstance(ops, list) and len(ops) >= 2 and ops[0] == "PICKUP"
                        and ops[1] == "COW"):
                    ops[1] = "SHEEP"
                    _SHEEP_SUB_SEATS[seat_sub] = 2
                    try:
                        _SHEEP_SUB_SEATS[(seat_sub, "places")] = 0
                    except (TypeError, AttributeError):
                        pass
                    stage = 2
                    break
        if stage == 2 and _SHEEP_SUB_PLACE_LO <= step <= _SHEEP_SUB_PLACE_HI:
            try:
                done_p = int(_SHEEP_SUB_SEATS.get((seat_sub, "places"), 0) or 0)
            except (ValueError, TypeError):
                done_p = 0
            for ops in [act.get("farmer")] + list(act.get("hands") or []):
                if done_p >= 2:
                    break
                if (isinstance(ops, list) and len(ops) >= 1 and ops[0] == "PLACE"
                        and len(ops) >= 2 and ops[1] == "COW"):
                    ops[1] = "SHEEP"
                    done_p += 1
            try:
                _SHEEP_SUB_SEATS[(seat_sub, "places")] = done_p
                if done_p >= 2:
                    _SHEEP_SUB_SEATS[seat_sub] = 3
            except (TypeError, AttributeError):
                pass

    act = _suppress_low_ev_fertilizer(act, obs)
    act = _skip_neg_ev_cow_feed(act, obs, step, milk_px, wheat_px)
    return _apply_terminal_liquidation(act, obs, step)


def kaggle_submission_agent(obs, configuration=None):
    return agent(obs, configuration)


def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs, configuration)
