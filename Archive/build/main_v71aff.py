"""Kaggriculture v3 - scripted season route (8 cow / 4 sheep premium program).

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

_ROUTE_B85 = "c-rM%O^+Mdk^C=x=0W`EZh3D#676ZYtrl9630oir1K5iN7T&|yx5fVV?GLh8RT&u>neS1W_MC>prmEie%Z!YS{QAEa|M~MT|M>ea7yt3~;^WPyPZ#^e#ee<$KY#n@;}?$~|MBxL|NZxWJ%0Xr@xzzD{PgkR{{5GCpDz{{yC1hVkN@557hf-aynWbSOg=pQ_S1Iz{_%%@+TPuNxL91zzCQf>%j4HKA8!A2bNBd%Pd{$AAD<q)|G&kgakuaO_~qmH2d9R9z1VF(eSUuPhx>=mKVIy|P4^yj>Vo(ncMN84_~Fa#-TR*&NAvTS=kXXl{_s?-p?5d$wnK*}k9qvlhtI>{YLEN<)4)&rdh>bv@cgf5&m&KHcjI^I@I3ObkH2l~3K`%^pU6ND%OUQY9p7UMUe?L;Q=T7}8eZF>!{c(p{OSISJWFJF?Q9($TpZp)=fFDFC&`Ylous%&$H9a>iU0Yby?Az_6$0K}nUq(%g|;`r0L^c)afe=}zj!$aSHUH|<(B)Pqti#*`xITQ-m~XjSkn7VI&Z<LG)(IB1AEB*-QD)x=bwJRefWHPcl+1pDQRsPIOz&av+K^Z;ny=xwWg7q_q4YvXCX5yGKV5KnO`>Y=tH>oqp`D(EFJdtG2y{t&wTI@(E8Sfg+m6;T=S6k5BDGGLtfs(AM)~HdeVK`-aXm;qYghESLm2qN5|aSGfIye54|5A;;Z?qUb@e>&gq5rJvj%&Gl}#eT+fE^)8~hq-4EM`hrfX90(9;;W22@xW2d};cUM^_dW-dk=oh_r8|!9i%IVW??}WcgE~V7n7G2-q)VFt?y5+!iRlE1J>#5>6l;)x`h!wB8ixG4@fJWPUd@jwtE{$Q$R0u}#<V|I;3F_3H9#nDfPRCLn5n#7`X3&&-z5q{DEULVf7SCSI0!i5vnn?rCx6G~E=MHPIz&1zo!E|H2|8-u)33Erfro(;kZGG%S!(=BracPNnap8hN$A7Ppif<#?&t?XVa23z~b<u1YIT+`?f1B6X>H0MnaqgZ&4~l!q(ACqY@KmDaz~QzL9z(9(L}SRk3ui-kB)Ks4-ia6H;hIQXn4NAK2VwX&_vqTaM}Mv6z_~8wA-MbQeka|@!<!HPAmzyL%NhK&zdPL#<jvfS%n{67jqLX6bW>+ycHe5O<}tCyRebaC=f?2Wb6D(Y8BcmWJlMt5hKN!)ria(oqN&l~9$q)P6iS}-=&tji)6|t-14=-{#xs0sB%Gc~yuUId%u4IGYvzwqVg=N?&FvNHR8-<n)}BG<Li`-s$6*r)DA3^_!A+2O&iuZ*bT8q9339yGo-a0FmaOnSt$c8t?5h?md?7leeqXAA2oYLe6mNLlPM}|%!`Ux(DFp;nJH_Zd=bD-Ry{G{F#EvP>&iF_M$FuuwWtMWm0&5SrKLB?LGL%;P6527?H|CBI&46g8hogS@;CSrzhiGV0R?_gK!9+w*NCsRHQ5xHq#El2uG5^=$rvmLkYW=WW+M^uq&{zaU>5#R52Gr&BT=13th8oxdzX79{A%m>y_{l;e$;_>(O^cy%S#Oy-P^^8M&Z8Bwfjah|Ky4Lbkc?VYB26{wr)}^G+r;0JPO|70#LAjhp_y~CSU3d2t*Lek?qoPv`w4wjh+AOeZ0Fi*Ma#{xN4U$@M4d4f$AX2Tl)DM8iX-~AyT8AC@=~3?%#p1=9EQWY&28p~1391cbncyc;~Yh6jJum#6NG>eI6gG$)Xrh?4}Wt2O)2~`nWp8+1BEQ>g~q<}gjzIbVQVmeXg-mtd@D{DKg)+BkXWyhS@F`S4MUHf8vE#*yuXN7lw{=&9|}Zcu#bnK0DqfCmNwxQQx-7c*3Z0JGB>t`r}V-C!3Z{hW17Q<kZKSf#{m3fJ*I?)g$c~0)(7YnIPk}9IYn&vSwY9wPp+8t(l84r-@Pp5+(@IFREA+r?JcA<0Iw3kDjA?@x?k53_-(G+v}r$2L|#RS$SZ7812@F^l2|!znpw)@(!lou!Z2T_3uuYAg_W>Lg1*dH!BUF$VC4XiFp14g1Hm{q5gRj+bzTWepAJCd0A?s#%-aKZaCz|P`WWWMe`E7HaAxNC=1NjOSqR~a-9TwAtkU1Vv&-sqEXc==$jA2q{EFFR&p6wKj<Z6Nx#t%#wp-lbNZeH^13ZdVP(Mdq`f;=%e`c^lFS3dn7e7O4SQw<fMggT19O%grWGWDvbr+8wlQ=PK)LABHiotlW)t0$*{&g3s#NlDrzJ;mLBn>H&05_K&z=VEB?=NUtU-{J5H<4|+a**5YeD9+ReVevXHB+&NO=;f^?j{;}uB17Iw^72JsPvK83}uUg96ffu0Gl(T2IXB!{pU_b-p7z)#2Vm?(u{Z$3oEo`z|iQ-@J9foroe}JXdX{kg2oD7;miTJ1)ZPfxFrl>!ML*<jH>ZQTq5S8M&(w7sd!|oxHv324pv}=b_#lA*BbR!nvTQBJ|E^LT#qsR!?)GgmEDP*bMn6I2)dz#luFbI?Fphv07$lRi#bi<dLK6+n9EskFqc8bP|FxeeN#7ti{L6W7C}N1mU=<IgJ0&cS3`EThYeAxz)-1-iLlF67>7RCDY<%~)k#p)N{2%$7PDJB7{3x&n85KgJV!r<?Ij1Wh>DR6ELU^K**m~D$WkV1G<ayGMRr;oz}&hxATm>+#oj1B0yw+TZEokbNeB`dD_fTlo9QlD#KBNb$s%v1*{+DAgb$sdh=?|#t^~sdNzkVNHik}j;DGHkvW_CmL_<AbcQ(ovp14PjHmGv+X51qiVaLQg<{Hh7$DCyv(VV~*G%pr5rFk)k=gTKg0;DzXbqV7W>KP2Mr=@vT4$Ef~8|>K3G`O`hWVVxx?0h=zQi?sxebZo%769#QNB5)A%MjK2a(>38iWy(JLnZQ{WjAC=Qy<r2-UNkneLx<Z`0U?xa%%#pUIzMWyy+^sPkkeNk#zKmGEj2D<N+6L#cu>i3R_3x&QLaA1=|JYHd**#<ajt$$u1bq@<WXb0a_SV)A0O^qrDK*{=<d=cSYnWrI#PXhqwNUC~Dpti;eL{sR3S9=TaQ|Q(NBO{=xC<)#QpMw?E`ifMq!>SvM_N*GN}U0(`*csXU?ts-j<@Z}u=r`h*AA@D_tB=wdCR6yWKRufWdwP9#1uFgz$@8kF!D$xfEzHPI4<`v%^W6<tOWShRU>(c(Ng80?3sy+SC5!`q@|xYIm%1u^lO$@I8DIEk{iTx_ov;yqb1mdoX)qO39UC$*>yFWFo(;HZMc_GsEO!)GC&2$KO~ipVVl?IxT$zW7MOmNN8R)c!iU=s-qW4(lngzVXjY+6c4$q{|%-`n3zxY;f7UjaLnWW#N(Nc{UxJW=|E=!YMkfy<hs&Be6Sx(v?y3zUjd_V(uO%(DbULPy`g*r6lHqr&b)BucHselfu2F*kg$i5|WE73=dTXtis5O%yzKe<bX)ZFa>S1#z&_`mdSf!>?GONq$e@<iYvi$veE*eVC&~%w96xevxdk6#47=Ia)l-+yI)$XTq;B|?P=?%Pmziuf%C?@l@oqL@-+!Cj|+K48!9dd=evr2bZd<dj*M!Z&cKjm998i%rb7!_NUD5l`Uf^Nl5QW7xdBdIsT@pzQiS&|2!{KG1!@ZXJe_KIvi05F3b3gLG2uP8Ofw`Rpb~OUHM@3Y`}wkfv31#B2jea3{lDFprF*-3)I#jH=wGj0|Js)~#=%?Tbf;B+<FXM+R~S|fV|mgfc1Fo0b=R0*p(U|eD4r#{!S-Ar$s;5h-`|$h{NvUb8S_yD`mwm+n$#Z3iR;1NN`;MbE(!`@^C<AymJ<pWX$lHD4~Ar7MbQjtdXQ^SK?oRPM@b^JdXFRyZJ8PJLTPfV)gy=0!jjVKdgu!a5k$Ir+8{X+dI}?Sd<OlqGiT%4#Y9hKHfe1|cA`~P-gbrhVsOM6(KuGI?%@JwqT!$+@eNpT+L(I|oFuTyrjV}aZma}S7RNPgsN8yTz`2skh$bf)iIWSgV<vFfLaJWrr0Q68VuJ_1TUSz%-LQnrm`lut;rm8@eT}$HthFa{ua9Bf+q*wbqq^0#bCvK=0anLoOuC&ZdY>p*0gicTD4W%_nZjUY4D`TPphXCTz$?<}wC0|Q-?s{{NX6x34x4Y2bX^(LZ!Fb6EGU0~=qMS6%IajxftK+}if51msmkHz4q&IarjS>YR+(wW3S5ztg<956Dk?!DnJ|B5l0<tMQQE6yK1LVD%m<uD3zGk4TY#8%mwO#eKmzwDx~YdJlM3`Q(x7V#unW6mIeCCZ)1pm!8;HjRY~+e`Q9j}cRyHbBU^N$Pe%Sax3gz#~*~~N`qbOKHM~20E70E`V?5U>eE)(SjQf(nXg(H7h_OKj1?{kxBQHcU2uy^TtQtZO$8SEPuqR{-(t864xDLF|)np*iJI2P-oInJY(Vra16MZklET0DmnR4Z&ji^tchHnr!?rOf4$bN4N3qH3F<wd8|d@0~3$nzqa$3pG>3t}vo%trYVrLIv$hN^0&1v2LVeBm0ytpqkQj3ng1yKt9K=UXh-l3Y=mGt0E~=mXAsm0@Cbn<T@+XnA17g>??BSR!rAuJu)#ND)R$&=rsDItOBhBZ>~XrSSKXKQ|2FFeM4Intts0;tu8E_-s`<mAA4SmkZFW~(TWox%Y{H)=p_?xwauDP3{q8hX#uv?zK3;cqjA86&+|vsioKU{RbC+=y4Ds(cKna=u3TYX)V5(`4xK4v&T50KF+#s1DHnR?aY989>|DnYP=csh;Xvc5!@q3EzadL%o%ZH8VOfn@nM^HzlW^!XI&dC`S@K$dk<ZoEK1uS$TBTECL$h7l>Pm;eI}eS~D9p4siP3{ZYOt6DVlXMuM%&)*Uc-V6(QwB}sa)%;5|Z_GK#^(&Q;Uz2YYQ6(FTA6rHDZ(i>yH2@a^SFe3%Mn%6GCyG)DxD#qsj`{Bq=1%1ww&-eOe$iJ6kUfM>KgM*d-FA4bx-I-I_G$T(5hK9SO$Ppb9t$RtbXm(VB@(t|gv!d+}++X(@3twRgd#B9lQdhkCk9`leKX6F+mg&?FSXvT5O_C&c?1LKIW@YQ`9^ud>rrG7Cybd3k;iC#0bTE^O8>E5fp2#w1Uvgp`zfug5tP>>0|LSz?MYl!B#-ciS`{RuCArpqHfPyHU^>YGZ0s;)w9;f~S_x0cXSh3GRSFN^s;WUj@7;^V><+Hota2q^IuJn!_O6@Sw=ZI@lrON!Wl%z{uu006Uh;Qi8KJX~p}4)Rzz-pCgLfE%%vc6mBD_vTrF57MWYz!)q*&0duyXeHb_qB*XT5G9lnm8M~S;L%km{0(=F8FU&X7m@oF%ih2CjW*B`4O#Tpm=$v^?=sHZvoVWm<iPodUu3!MDKKj@xra)RQW}7Gi9Bg_uSr{C9f>81h?$ekeq&hs?WSkU7AR7%0ai9;8V-nSb2w`fvRH7@HmqRHC0&>KIV<ZK)ox}bV@uj{xghy(CLb>XJZ;NqPzLJ3Mr?LgoR6auL6P8l9E@Va7X2Kc+?DCkejkHWoz>eB6wE{A10IoKU!aU3oIwIF~77}!8rza2q6+q?=NGMMx$*>dzk6ZwAfvMq5=Ek3q7VKohihIG3c{nbBKw@+Lb$i7^6$0;wT=6_fp673)?F4CF?p)0;VUe{kReWQU=s;qx6mO|y+sp7lHto<3wg-B>OyJ6aQ`(a8)#73$7^0q{p9M!cY7QxB`%)pc++dv{mtP|QCx(v5r-NHET``)b)HG7`GbqfCNBDPVKno~W3JgkUwNy&kMTMr2UxF-Y{CCBfPHY0|El~+O|7@u({b-G~=v;UZMr}7RZA6U{&(MmVx)_O?@6>e^$4nN>U=`bS^jQ}EW;qPDvZE4qrv7j(Yg?{opw#$EO7Qri8rbb)GLj6hIGfByC`V#j%*qNR#!k^BV0$gvAr()H6%MfCb5e#gs8L3e2Bs#so@34Gm;?3*N%4;dDOPG*=L8cVF2W=cLX8LF#xuPOkS*ae`V9*~6h2tKab2$8S~am)Fh@imG7<IhkiRuvu7fFwX(wr6^eoL^)Jk8Oeyz`;p6-NM`lNZZD5}$x{)o@nQG$<?2m)$=Sn#OgX$fK1&|csXA>K8`CeGJN<J^A^N91i|#p|aFGICvsgVr}m9~AiI+yz2`><Ki56~XLU^dJO`R_H*AR7Q=ufjbqk;6>$2QasT>@^h1h{QYc$RxLtF1k#&hB6`s&IvJ4-l*|_%>+hH|kg0^t&rWa(z>!ZG=WdO+WX%j|8I)K+5wyTmQz`mwz0?A^3L*@WrY<ebB~|OC9*j=;#vl?sj#z?zBB(HpuD*?=iF9>V;$(wLS!#~MTH#Es<2nTVFpnkFElg9;hYyML>r@E?7xIBUB9afW6=Rhq0);>50CTN7O#%ek(zEgRYi9pOLhFJ0hX6LD6&(DmiSQhqKt!V%v`B>@_mG7yc1jTt?viFW3(mMwCP@v-ASGrNlq*X)>Sqz`x2;0@%_-H#v#|lT4%cW&TpVmVvj6L(#DQiW2x9BW`Ej;5>_-h(XvJsPiViwb2I{z-K|N2BTOm~>kfd%h5FR=$c<y*;%@+3NF7KjRgoh_1*aJN3h_+N{Ne0`Da?FzY4M8S-Q+db$=Tp*cf+MpfCQWs4w)Fk1_(S2$$n3hPlHAC9+hp==G<Ey47CJHA7;$A;)9I<Ls=+w9%q#{Dzy+hqV`WRiqn*|}a28Z#6iPJItWC3GdLMWOnlwSkR@QQMS@Z+#-bDSY*0L^4Rw~Fm3J<0N`2?LZ79o&IV>p6F_7W};QeZ;^JxDOtp`;N#=u@|2kU0X7B@mJFxj_*Ts8Ejsra%D%NtLy+jTUQo)U`yv2Ue4=kYVl$0VfEnY9z6Sr9dUwL@HU6q@p*t#v#+Bc$46IIme4s-!T4Bk=g5xEb#SmPz%+Z=^<k5or#375fMjP<KZOqStWVL%7Iy;w=7KI8G9nGCh0*`Rxjth+vOTN_Mt)8rDO-N;K*7HxDmSsn~BP)Ru}3_bf2UQwDO74%4w0TfN$%!u!)46hlQAAv4di&o{&oCObS-#Q^7ovWR9RL2=Qt0QOSemnaq6o;A}qr{ROG0<y15Vc3bML2~(<aKAICPfm5V=b$Oj(wWz`MK0!y>Nzk-LN=a2w<V8gyy)La34?Y#7yWe4ZhZ~WTpQ3F_)lW)gs<;q8DUT&+hXm4<6^n{Sic!G?Gnb6Q5eOrNx`9-Bi0jVd)65p;@C)=16{dzWj2}KOTYepDaV#4rfvY|&$1bwx1HaNTBa_2QE;JI?7!Iltmc>!7>|Fc~kBS8@uFg<7B+7dCA&h86pS!3?q_fVmf)XchvBZc}yD=pGb}Tgl^JDOcrD@5{s*m<A75Eo{_CQpFBy;<!=54H7X!g(h+dqW9BpC7_x}`}lkt!vi${6S+^B#^JYhB?%sS;9ql1;j#W#)Kp_$t`m-G7kegJqcuIp)EGkZveDzhLAni0DwJdR>{~uDN?g7K_oyeKAT&qj}-lVR$vLU6QyIXQ2c|OPX;OZNG9+jb6o9nY0l%j5rC2s%rOzQ!)ig@aB~Hb82wTdKu)t$+Vx2zLqQ7aYYB(v6_SpD@|KWxcADDUhj2eQL9z9RSKmrU#opbfF*IN;K}&04)wxzX{JP3R5syqk&;GEY^v-s#imlV9?&k|*ECDO$c7tCGTJPx<(0q6&7pm6AR@^uFp{vQTK0<Q>ecH{Il3&AlU+wAPg3t=Jfv%$FLboz7BV_lNEfon#-fO3lin6)bbw?!^t*`5Tr9Mj7hSAFHK`zTQ04^WGUSrq+X~bcjGII@?yfKSMPrjtUW*#^t|{dJ`heZDfuV8sA|+tOWm(J##H^%)gGKYH3XTYeWpZOejZZs#Vxi{#A|qgMQe|FfHb5I`-WT&^)o$|DQ+speM@7P|lr}NsGUG-nf;b+%s>hozI;&R@)KPAZnS{<)SP;e!uT@Ht?((<^Q(D!6<;yZotN{rem|~h8p?cr=`%7mgR`t>yTK~e`q5JDZBnO}gXb|y=1`;INU|(ivN!%M{AdQyH0U1hBMwncbES8Xs(4?74M==pe^y!(9sg*q?StcAOeWk)6jE&JQ4YDeThOAov)V1Q*`_dq5OyhXlNgqV^3lj{ey10i}@9LXtd9W<nrm^a!+CdFAU%#Wx*=O;tM8<!V5#6Ng88stXg*?5bX8{8i-6kPfU67?#)_@avwH=~V0qtDq#sll)P%QB;ns-ODI!2ts(r33YWhjS=;gY2K0<Q$U7N^>VNcw6;aK$2B5w$7IWT&klrl6D%ZB<=iH)^aED+yjYvKf-5tssIGmadJIR%Q)d@4JIhj@Up-Y9%honsS<0xP+Ho<@!`AtwiyTLsXek%*c(XHZoOEL=|Haaod32lP?ub2qJuPf#Pmh7`+DxgyiUO|DKL!Di6S`yGiMlue}P1@2-dSNrVg;>P1$ad>_Ds5qu?4WA!HC;yVfxJbi(e^em)4X^y|5>2b=_I?%skMFL72D<%|3IT|$g6?(J-r@eoA8MIeIDg{mXV?6ycmpAd`J#-R5RQd)@%kzJWl^p~14m0ywjT1ZYx^vJ_>y&s_Q6&u4(Q~j7n6<?rj0oU>g-Ff;>_y?9oVAWJBMx&?LR_G`%4<|mQV%6$w5)ecMv%&@QU*3lNNVCbgnl`v>DeLXYrT=Jq_5^sW;b%68GXEm^a+g>hT+X<sfLOC`nKHpoG}8;1~LM6A08VNA3X%cxO7AP8L<ot6A>bibdWGjr3`w+^9jTCgOE*%zJfoB1tlgy;$=OZLno3%XG0(s$|`FVOG3fALu7w2OP8tj5spTCDvHgj)o#<|cxq@4(H8U0_8^!~p&x9=x7V`~I42+zBq(MB#6>Kv0~;LD#CUQkuSS=n7ZW6?;3Gx%NWw-ox#`l*#p)dNjX><brL#RtwUh)>&Q0YA%9cq<C0+bJwz!v$i6EDqZ7Q?^A_*{!SqT;uSrZM6j*#e~5)&Hh9hY|mw2s=DCS2}<YtWIIW@->s*pI2C2I2x$ZI-574h|tPaE5sDtq?~nA|t5TWYwHg<qsJBJp*lZ+7#G-lQbu#+`k?>gSh!jVUhw`O*|8{?IN6BlN8-$b%_*7_QdwkDm^Nh8?i+-sU>rzE3MGds+m-nl^b);>b2wArg%ru8xJ~48im3sz7R_atfGR}Wb4}${FVa2veQZLJ=><ac_OZfY0i=LIP*ij@opL0bL%@tgHjRK7~V3hPtNuLhk<RM#!Irf{r^Uu{G}J2kR=#2=}CnF=!hr0u_GVTG#+=-!~N47txAQgK$5paZ_3gfs@yCt)8H#<EOk*Ir3h+Y@-TBOA{A>2&zBsGDDG9Q$KVHY7<Id=EE|3iMa~a5>tS0(B9OhRhk(~o+n>u&f~Rq|IV>%-uj;r_tuj()WT(-WBVNo-;ZKzuRG%<KO3fT6p)X4VK#C;p2v@V`bk0_JbD3m2^>jglp`5GAj=Qt{)XqB!WD3A6A6ulB4BeffE=ow$PzeoYILolJ3?MM1B6NgP{<?5rND_D8I1cIo(<;Hpn-floEab+rT3i~a>+07aw;8cSsL1UNjL_=-Vk-1%){kilhtYF7-gZn2Kmt6KZve;>Z7iZiF+77Z!UOvaQYHp3Sl?AZ;K3AdwY#3>gM?=@XmGsADDY`(paud3Oa}sKNla0NOz@W1{J|l0&QD+h8{k(-VuR&sq!L|TVY!iAp5LIsA)-jkHI|}qQ4&@Xb=6v0gi@9uNSvb)Xjn+Tun5czOjb_GgxREGBA^feOU-Ar=0fIA2k~%$0Z;9}a`g}x(<)*yoT@DmYui=bHHC0$u;^=np#a2*rXmEqFkZo34pdSYI%utGpQPJm%jn3U%FaQcLv90gtKgC9Ns4q|((ja_{ZfJ!@KH-gYqHpMdOvLoMZ0x87zm4|wpLAef|TaqC8E>~6iEVitjz%qm)u=MMR^(HU1cD@RmB_0&A^CpOfOSn^$8s6_65$#Hj<yOX)GK?LKdm&nL<ISAWCFQXHtnxhp?}wt*ZGEY<G&~G|8moQlGd7wcaQ2PjqZUVN!7xGDV_EZU>6gdiWh0bC4S0a#N~B!&%vtP-j!&TZeS2w<r<d--F4a(>4-1#|=adUKe9C>31+A1mmX|C`D4M#X=lGZIP$}8XjDg8d0NPYDT~t;guHDczkPp4FH`ed5b%#7+Mbl`#i9OPjD%k-;}fz3v-C`t}v~6<qeu08nh^gvUN;qB2pLhbZSjIkb}%|!4`D`2c(H=LPw-r5d@eME4Gk`rIi-axc$BS=ZMk|v+DE=J3kQCKdfxGkLF-fqIFZTjvysbltqN`5oM>a8Xa;fM=htLRypEGPuHU&fn;qchprTo?Sb_cSPcZ(^4!`mBxVQO647P<oCY7nBuRIN7P%Q(K!lMD3rQZ#Q>9(44-$2yyc7eLHN^_MTOT_>E;7kHAn9aNE-Nm|cmk>nsl2(H_D^(QkF%hcdQ8d#p9e}v&yCKsEy*`Xu)$JmxmaN{T5TFCkWG{)T>>4jy`){@>i?q2>C*kPyL&<U+B7po)^55KM790kqCkr&<69|H@jW(4RL(Mz6l&Zn>-x?pm1>|xJ}9hg+uM0lghTDv(7J<O9{fs{26KQ3lk8mW<z7+Hvg!(HS`QiFTvA%&TPy}u4vC>;l$Cn6p`}i~h?nsuhfYxr*NSf+akd*IMkzYYV0jj8aoQ!Hnqra+`IKrG%U@?cs+{yw7%R{w;6X88$_Frs?YL^V)`3icui`)e7G;UGxAqkd@L^G+7F)GM{X<Sg;YuYa9omLk+wy_#qHC%y=uvx);sdK|+1vZwZ?3od{|8^M>vj"

_ACTIONS = json.loads(zlib.decompress(base64.b85decode(_ROUTE_B85)).decode("utf-8"))

_FR_ITEMS = ("MELON", "MILK", "STRAWBERRY", "WOOL")
_WEED_REPLAY_STEPS = 8

# --- v4 herd overlay knobs ---
_HERD_OVERLAY = False   # cow->sheep conversion proved value-neutral locally
_LIQUIDATE = False
                        # zero mirror ties in 65 eps, 1413 vs v33's 1621-at-same-age.
                        # Tie-bank >> $ salvage. Keep OFF unless tie field dies.
_DRAIN_EVERY_TURN = False  # v34 poison: per-turn _shed_drain broke mirror ties
_WHEAT_GUARD = True     # v38 keeps ONLY this wrapper fix (v37a fix #1): rescues
                        # morning wheat buys lost to full-shed per-unit failures.
                        # Moved OUT of the _LIQUIDATE block so it survives alone.
_WOOL_SPLIT = False     # v37b server verdict: no measurable gain, adds divergence
_WOOL_SPLIT_MIN = 16    # only split sells >= this many units
_LIQUIDATE_FROM = 696   # final day only -- do not preempt scheduled premium sales
_IDLE_COLLECT = False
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


def agent(obs):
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
