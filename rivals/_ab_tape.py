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

_ROUTE_B85 = "c-rk<U2h!65&SQFz6ah1k7V9xX&nisO@X3vaEyatAPxcq&V!S;Apbow$=loAsjjZ>ndQj|-%h9F?(9tOOm}s4^$-6(`|D4?{_^v$XMgzN?5j`jZ{Pm-;pXGRr~B?~zc~BbPyhJKKR^G^=a0Yq^y}Y${@3TvKb*aL|M<V!hp#?;|KrVf@4vmdJzJc;x!avBR>jvJ-*w%G!GC=0y0@Rd-o5K?9?lk*ldr$+ZtuQ3TP*vZf4IMU`{~WY@h>j+`~NJ45BA~xn{PgSINoVFc(xzTcHPH^$FY8QcmMG2@l*fR<imI(K6baa$GfhlcRgHga4Rs7;cbtfrb~eaFu9$%dhiMRkvy)+a`ddvzasbgaC`Hnv*r^$&*2Zi-6rEEcYXeo;d~b3c>M0WqcM!0^?9X?pSd&K-AwO)G>@By?tW@S)9=RC15I}|HKLDqpQc7s8t2!)y&0o#CQrwfvYedp1W#t^_<V0}o=x-cqo+4>@aUnnJWf}6)59zbf8{P0c>mDifH$GAU~-q|xd(GLn2ut_%HQZK_B`)&>PFX{zIn$fESJf!%cZcnftSJDTKV2GdIW7|(Wc`s-eIKrT*}}0>j<Xsd4~aO<gJ@NiTyqL51;qmkLW{e;*RrPbK&P-(nW83eY)UH9^mk|gF7|7uKVExmz|s{Yr~s#Hq*cX(&nnuy*2XszW4~H{s{SL;YPF>!JE6=+wRT7k6(B95ASc^|9QM8G@88hO#&v8zQ;^!a5%LG<1yc%J`kDwI2;`T5Ach&|G@fApK+6qZe9Pc(kB7#UEw|soN!>cnK%PDBk-NTPxWltAvc*n!|-XnXLKhJ1oi=kl!YqrlXpQj7wD6FK^75+{$oWvY7aRXK-rTj`M$~vL}PP*{Yj)#7y2r|lY2QBEeC=J;M^ZCSvrIM%U=Q~#JBXv7rLD5suJAng&phHtF^zHeC`7uYJ&mnWtCHafMn6tU<X^>5y#LR<8*etgTyiDIRceXopdlXaS#yBXdW8Lvyp-8$L+dqR=~|7m!{4FxQn&^?unrJ5GnVBOb_?k{7X}S8o+5G0FdBZbVizN(9lYo?)+0M?SBV3d%f)IWrLWM?Y)F^^+g1@wX*V#r*)CpGc&Px5FAN{d;u_|E_>+tT^R=@1}R0xPg3HwQ7Ajpjk$SubN?sn!D<1c!Q<$mzL<hWQ`J99a*Bp?QNs@?C#Osx_Dp~(6ogND|6osd4F)s7AL%D$I8#2B0l<-w*&S{4Fe%4$r9A1!E22YXc)zKC70M1D2p06@0(Z!yhsz6>9H&<Y;q|iaWv9HmWyBMq7rJ=d0ZLEmLdStjzv|h0`uK2vv-_&MzyBT(2BlOIJJ-xxEeB6#A^Rb8B$$%PWS4gOo*eh0^aPqaO99VtieJ@ZN`W*6%R24m@|uPY#}K26fkr%=Rb?OjhyIlIFQ?(KheLMo9%3?T!_;F{z%iYHq!n1t9s2rdm{}(eeR>*bCgoWkT!eroaHk`e%K&||(c@kdO{Yp*Z6m<X#S8i+Hhf_EC5QTreI3xQ#K$!J_VAU=vBCg|!6CT2ySx2uQL#7r{GZPY^m%`LdxlG31Q+fYqKC40X;#rfT53jFXv86zPPKI^xDSd~C2Y(6LWnrq=r*4(cYi0caX{rzYe%7V9*q>wWX@{|S*l9H>aj~5TdB+)yWp1u$QGZ{5N4N1O@bi;B=q<x1Nb4}aKK?26aA~-g22O<%Z;|a>28sE4cIiJPx_>QU8lr^r&;S90}I3?6Zdv5FKQdCUR|crZ5CEjCfqi@R|cy~!>-yqWF*hqI+}|`_K9r(s4~<T12~%5QKusrO01ovS(T@}@k0(bsCx-pY*=0Emr}>P2kA_w)pMxex&KcWZeZY9pGXQIfnfb_oa$#r^6qm@r25#Y1+DQc*c(KPLG{{i#!w7fpv_ZCCR?fH*~fb5)Fm-RncoG|pQ4d50Mg9*;wNQ3O~%0h9zl_5Eh^GOGhRNt>D?^E|MO>@!r#Qrs+;lBxJwj~+_U@*!gW1JNJ&YNVqG>q@5iBiPg;Bf*f#$p88EqEFaF@Hj$UxV3PWDH$fGhr4IJv3?+9ofT3k|3>sy}VFrxr}4?e@U?{B{uhfpxULS6y<8H_!ipSQo)%%RrWhmQKA6?t*G=NF~f89^811p(*J3MPsZTcKle{3#Dd=umtnved8c?!W960QO<r&oh?NogIboq(o48l>|b@O@S8!tsfL%$ib|l`6P#=lpU=aj}}Fy0B?=KQ3moyXCA~7{opVMunvhV!wBGPle89B;j#mwAaUr1<TXGf!~!79+zfh0BupqL5{;gO$}lfh!|znk=7p1+A;n<IngVhtSQ^8BCR2-E1Mo6c`@Seg!S&z35QmmmGKDklF?du->Zz2=E50fJJX0BP)Qhw4ZIX?>{g90e`MJvs%SQ^k*drXT)L}m=Jjj04V*~M7J(5&gF&wbQp<AAcVEj6m|C7N?Y0#T}%cS9T$+KQkxm!Jo4T#GgwGOZ<ANgHY>DPr)O2<qOqX}6zmdo_H+)YAhlI07re~KVzE#U#!$xy2zlX^^z3oro+-dhREqM(pD1IoC6Bi~8D6P`F_8*G8dwa%a){1YddjJR)`y<Ur3JfRbZ@!AHSR7;FJR1XjV#%Sq7$;!yQ@=DmwLvuduB;qU|Ggd-vg*mjk)|JAr7AylQku(@fK(e$eeX=^d#^GQLQZr(LoH^}QESZZ@xosi(hVA4bi%pCT)axGZK!PkuqJ)W+<nePB=#e<Atv64Gm7BG!Tc4J>oN3O!gw$iL0Le{Q5bv}WcfwHthxJPs)~jJP*fexVV9s#9I=MbaG@r?e=k?R#ar_8ok4N%a053c9SE*7JBWV!g3ui*z3~NkJhwITfR|RaRnM@PlQtXG*iD|6?Dxc`xOM;{9P&~KlAm8aNo-67^i$5z@noig7CStl>>=-tLjF;#8jNbGlNwaVYlZN95P(?zF3(6<4_#FNYka#1eNS0QkF8Fmz_*G*mg^Rt;AY~IqBV$s`XB9`g4eQ7_(M|B{$au&EWm0-jE%$-kJX(Kndku@yU{ZaU{mVm@-yAFMX=%fTh_-YZrib-^>leKa+P#tcf)VpSAm=G!8;%FQ+Sm-&i$GPjI|#L=DN<TXDrz{{h9ZxU&jjYbja9@8{FF*~k$YOBV1;JW>Ivz(Sh}(wPnwu)m|<Cgxt7*Us^#^?>O+ROppU~iAIX9NH;ng~GtspEXcjbH`l`_EXhBk6t+QYOM-Vt;YF@CwYHu5g3uh+*906=vSPkCNSj_96FiDy*h;sx8K?-%fa^vAlWt4QvkTQ!SB-sqc*QHl8d{VuhRWUoYN`vuC-N%r@tLsoj2aT{9v7WjI0TH<vsa!TU8k7;{ti*MQiO>}G!U7jM5E_N%n5s;Qs-(EEY5~gc2C@-NOawr0NP&d1D`qwjX&D%gipCSna5$x*(s00tnWfwGbxmjz>1TKI*i`unA0MOWrEZoDi)~y;R8enLgoEUiL@2`}kt`GEGjlEr>6sKlh;Qzk307-R*%t_7GFo{Jg34-*EU-!GW%Ru91mj*&%to4XLU!YzqoB>^U=_{Jxv;ge%AxQBW}4iO#w8bODP2b6E903?saD8ZCE$sdAe5K2qpGg=)x<hMG@%*}nh*MEiSFPpS=HGbKo3BCpfWBIeH*UcRkhS;zZ>fX9(k?>!*Tt=!;+42PcEw=Tp+~BY-*an;e)U=isNE5MP|$dLoTZJMyby`gFW?*m(0C|BH)SS2=(<!B|QfX&D02kog-J<!`SVSQhFvpz$%i|y7_<rA1O`%kP62WWLe2F8SNgn>y#Qc!cvrqB|_q8ChDd3Y%8aaX5llL6Ht`i`I>N5%}ppT4$RR2)ld(}$TYF|7L(%exBLZ}0vi5Fi1*>uJ`wC9<pn2Rx0=jh6`#cWL9M_MsF46rQMh3h!8`bi>rJjwq!jj$7z)UvPS1>OvR0~p4>BN)Gy(A8oc6rf3QE{d<gv4zGHZ?$FAu^YZ7_#U>Dnp?H~YV4Ou5UJQ8}X4j@sTmmI7a$OpPHMv%eTSgL$(&dIyE3k?Qz3F{AXr>%|Mo@TPzuNZ?Z|T@DLYJRt|l4+z#8#L%4jZbHgRWa9ryScq{iB&84bE@VqRN-I%S5~y>KXnaHKz8HF-GgCNWMWKnGXDD87(V9Br<<Thjn4&>6Aq$sg%;ue)*%9X~7Ouv%J`RAuq*%sl{fRw+fJrFYi%yZCU3(A;xoB}EXYWwAG0^*p4GMJvVAu)rZ(YTw3_vI16zVITnm8>gmGn$h;!)S8#{kIJY2{k&XH3i<D<QDN?$7n|5r;&_CiXQ>vU6AuG!!(WaY<o*U_zt1s_J(JmQzBrw8|)#xR0|qL})+<wqHP9Q7O+F9=@AKVg7Xy&2LW_v`dn%4Wn`c&h~1%E90R^@(tE4wrw!06id^9t@?QqSvon!(6tZrv~gn1lT|Esvd-Nh6c9C|eHiPcsznaLpxA5%@%&G(NTRZYMD(u%It;mbR@6U2t8Ph19F<5WZWS<Gf>cX5MSeiDMn__xN>D)60?jNixbKmnG@M_Fz@8+}^8nb_$H+Cw0F-wz63>J}GB3%2imRHcvzB`tEos#vnFE@vLM2m<Z+D{(=$@z;)v8i9f^zWjOX<%E2y(OzCQ1&t0lQEsws7KYO{V8!hFs<8gBTjwAP?z_NIW7)QOwO%RD-jmqgtQ~UK#44MR~$%W>NX<=+7lny*N#uU=iyWvaUrYaK3rrG<dqpeS&igOw4^=JwOttE>jb(b%h5<$XGFc>v~g?(iqW%-v&-w`oilxaF##L?gEUSto7`pv+TYxb^KNoGyqk(KxKmshdJVC0Uxw1WS|j%8WaSAA;uw<t1Hwt095ZjlWJm_Ryu9b4MACGVw9m0A*D;UqNYcc<@Nz99S#n~W@6OJYZe4G#8s-tu4lZw##ds=N*alqNaIu(5gM%BE>;0dcL#UMy<VwK>@LwhX;O|)y3bDKxesjWl#^4bI|{6Toj5Es$HI>0&)>fPqve#x!gvul;2Qy3eP7eXi~kkjGcDyVTBq`#E%X?g6+(BQ`lBF*_$W^j%UD{)hszS>SZ)Si4dv~wK+C+VDo6xPctu_}N5BqvY+Po}4bL-mucW*O#AdNPV7_oVn-pH=(ua;}u^V+z->nAzYOHjZob4K9EHj-|=1WlqO=LTgqF@Sgx;N`d_`_GfvYMSDOEfmj)RLjL6HFL~CoP}Gp6fX$GS`Pu{xDO*%0VLqV4%>zl4;(Wpv?FhOucp+jReZrT+7^NDvjA&j5x2X-<y?e_D!bri~-rY9E6Ydl^*2NRK~WI(u)QQ!qgh9g7FxSLq`N%v|Uit4*S@M1kSQWyvDyvM1)Q{hVHgP_Bf<5Uap_zM8ejIM59t{E+DKJoG(RD%-W$fB(TE9rbBVa^W0Z2p9?PwS@gL{$|AHQ8o;^?^R8NHw43$6=S3L0!D{YbQu-ZzdAd|QOvtd4=M;%}#=29mdsOke&eEo0^}ahf4G&N%7Qt2qqbS{#h5<&C4G^j?CvXMMl_F;|NL`z4c&08bNlq_UA+2?_uVJ9oTBHiLs#cGQm&3isOPOnZzj*Q|NB{>RZD~;QxHAd)3{|<jA+VTm0|=TdswxU&nS95ucI00p7z+b(OT#sLU~Q+vA3L*p`qLp*I&gp_^TcQlsxn%Yg!eM3ah+-$N;9CgpPb}TQ}Y&1*0I@m3Q={!Pyn)`30216ps!}x<0{srOp<c9TM-)H@!h1GM|m*Hba7iXy5j>8Bax2>Ac2Q3h;$Qopcp}zN@vrKBD{ky6%XJwZd@PGl)thO22h@)(TaGvg4}modZ6t-0<ID)gjDMHd&6V!zK*I3!XFJbQIhRmi;X0xAce}TK;kEB58)*;C4$}ze7emnee}%yzk$(QzlyUJz>HJp<@YR^4~>Zd0)bv-xvIr*r9?6jAE|$5=Zsbdzi3!XAy77UYW%JDIE*NLDGFIi`kRI@I-<bCo@#)K3O`AjL3&j}w(>x!myo&Wb{NBH$~r156-v;ObaY^Q7L$2dT2)Z+kvr9^cCx=&(FC}KuZqBn>Kau}lpO<T(pokGuB9I+oIsrgi=m1QLdoe`U5;N4Wg@!Z>z(5SX{*9=u&H)=F+CDs8hCR~Pny|*n?`cu4paQQk>(wZQdz!ViW4n)k60dkxzBVeK~Hwz>z53E$E>=T&ip1~H<FfHY$>!^2&uRh_`=0La2|>;Ei)m886>_5mpd>aKdDJK@RYP-k1)OCVjsxlNNobe<PGPrsMuUc!=Gr?4v->^)D@KAO+r#(&}InGjF6irgl4re!q4jhx>>(MH)&mcE$R9K@)lnBme5V`CHF7p5!J`p;|5Q-a|womoMDWbldr(x!J&JH7pWb|c5;v{F;sk=)hN8da<c&eDUzxT4Omhx^vlYEis#Lw3}pk+v*5Plo%B$*b*lX)u(b&B8_b6fRk|y>iYd*LkYIRhKUI>FifAKaB@B{OPPUkyd2~sNJeU<CD2j|>z1E0IKI`^`*Jvd$!Ij6t2RR3}1j%ykZQ1TC^(j?0pn?tXbx0^$?s%TArk|N?CKtl1Ea_zKgo<fRI>b?yDazPGv^AC9%}+1CJ8E(p-Gqd<=@via=sZ!u2hrx%v_FP9Ir6zMuH6FR0ZF`p;9?s2SOQ}h_!Oc}E|P62)h<$6O*K7P7$JV>Y^5+WqQgYBfjfaY6p;xj*9KW&;3O1<Z$XYoWVQ+C;L|oeHw1N6z)Ap=3KnuL<d}R$5Gv9$Vm|tiL>h8p&zI#7!N<TTkElB_U-JpTJy8NzCTNwC{BX9{Dj+ISpaY6z^o|Zyn*6e<1*BhSTkPgKHwNje7Mn_U9*&gpk1g&xg-%J`G{*lT3>k%Qp9F$dnI4qHFTt1=BQ9~WiJMwgfGaE6ZqaxmI|HYQRMohuydqV((QcjBpmiH<`5M+#QdAQrf+5LLmM$4tyFCj66(UlpO%3VTFLrCx;l$<21-h;<qLxt!ktq#Rr-=8*(fT&!w`Ec)mg1#ziZG`HwgKtm6`2lD>g&KJxy^+1<)z9s>J$hFLX*pMkW`F=V2*yv*9J5-G5~2LNJvUo=?O~Gc3NhX=@DsV^y2)kgbYj>14fHt9Vbs{zS~mT)r3d~>K4BbhR^S+e+^HOoS<oqqphG9@0_e}jrD^7n`&a{^ORP3DZu7ByJBd_A%<ABm9B1}gb=z4iYDn2tiXy(xhQrUFw0m?;Cf$Ex<#C`fWC$=85)BpW93}Fd}UX)VgamZmCna8Aj^JLj4+Y%as*#_x!Sib{t9*H!mg4VO<8M_sS?BJH(&`-5e#>`b5@}&p3l?|5lhkqUy&(Mq&+45qp9go9XCn87${aN?}c!-$jzBUJYJ}=H>B~OyQl<vzVcEQZ6~l(hs!>oK<eOqyRhCjr6n9-97&Jkv=-n%i<9#+)o#0V(vnFDvIW^GU4?muNTW@ihZI$a&ZJ%A##MS929}OMu0n!1l)K?@!JIhLZTpK)mRhwN-*Hk_OQF$9ScoQVwUhh`fA($kz5%S)gB%WK#7fRI9ohL&rqyK$GXZMUH75a$TWOyTl4{gH$mc1oGa<ut%p3DdXw&+ibEhJTXDI^Jl3JooVX;+Sat%i$ZDCKk7lL3~)k+{y1YF%jy;}vHhR5fXWOkZGH3=mIElt$_)tC*>I(rg3dVN8t%qFG$z?$Ds&`2%`6o^ObNI>b97?w&LL<5+2+^y0tDQ_E4@b+vdvKjbbUI?K8gA^&OTA!6h!}aHlf<P8&LoE5pG+`#$T(I*vLNhSDaGcYmpN`0HCBdE3FapZ)YImE3mS|wDZ9^?9T+>l0gkt_jk#=<yDY>E(Mno*bB1Dz=qfoUEk9Hyn%sL@gv@h;5xEK-{52LpNuhv+v20^aaKFdWJJm4qNp@1Sdw&~K+ZVGjj)^re4O13L-RKa9hrG;OCnzguXtAun(@!Q&BxLj_^o*lr&n|b9A0%~nx%;w-gU*aBGBLL?rT#SYC49i!x5MS;S=>f_5rU5lVr~z~}j|Pz5YbzF2!)I8|(UhycW0tf!VQxwj;U8V<B&4oQ-TqW6Eh_=!yzx7UF*s|DA596eC?llF6Hx#cmn5Vl6iTWyvH(nI6%8DI8?DPt162!34wuOabz%9DaaR3G?wd`r>sNLrBPBh=3v~QgbntxJNQbJj=G-Z4RP=^Ci!?&7UP_iZf^HRrEYow5QXc}8FQulyaqZjIb;zPgR1D1vF6Fuu!tazC@m!_Ui9F*WyPa1mDF{iNS7iZlw$jp<Q9W+xAf=8aiLdH(ZKCf%h+Yv}2=cmk<pK<ZcjAF0m-EtpNyg^jFI1@T2|&;SDk8pVblonc7VD}&wzx7vm19`;T57b;YVBwN7OTnfi8=xeL*#f#8tn4yA3TBb?V>hQ(bG(<6{TyT@o$s(Tf9>lClxI@C8^YG96?!^b5oL5n0+)m4e2^kl3WSaAx|Ft&SbBmr>~-vz&bBTIr84%T)#_&ZWP3dM6^Oo9B%f_P&*lH2s3`%r?{vBc#|#D@VvK8<Awk_VE>H~Ne<S9q&}Ecd9Q|7G-VcXr^r+EaHT4}RHn_q42p9*R?fn7BI8osx#BPS2!0P0+Z=$CXr>2=i<Yf*+JwmUXqTg;GoKM=alomGY=UeATBM~nzMo?O&Mogv3auo0P`W}s53D>7ebrR-K)Ij`undof1b$C!WPAV%n=_~2$qD`dQBvbP0{s<oi=KqmZ-6b<N$59?zS!E-$+qlB4T;ZFQxwEQ*<co7hi8qKmRTgq;6yT|ak5b$o28obkH#LxWr#US8p~|Wi<E{N4jrca^TXWVO~y58Hy4%D@i#CFO!e28v%zfw8DTKh@K&oiL1wwu=C$!xn&|_qPi6YNe8Vp%*_GM3Pu|O`g#-BnCtjSs!xs*nVsW75NM2SMoDSq9<Hu@Eol@>h=K2T8LEwaP70<O+XfYj^EGbAk@Cn_&Mge;>2Ms7hE)(9!NHTBPi1E`!7R7tuXitkQf*KY}gfEBKn~W|)s(F}uW1tblQep`ujpK#Iq-Ct(7Wb2xs~wvCb-T7;Y@f<Zv}OEtUBRT*LYzqvQB~X4<-TBVC$ps!tM9cm=Bijxsa|1Jz8Y8O7)nbxa904;iYF2i>Js6js)N{-ili#A4Pn`MEmQ0m>wpm`D{>`Fz0npt(Kg=C_BoB|3yZvpV~<2kgi?sKmh(*#X$E=4qF}57t-@HZImx-A<=#rbwa#w>wzh-pl<$a~VNW{N8kpAY+F25hMb`OJM1krWe=X=Mp~OeDZ$Mn_C-EnCLZT5#r%btVDIiY3WbbUS<iCcqqcRvM7u{9l+5preU_hfNj52w+3+v;NV#$9<m6JE~@C1XhNR|f2Wi73=cB&<Wjtfz;CMr(7%*(4VU{P1q*tNt9&I4`~1p|w1N-Sf{F3-yH*Uuw5&&iiVS0eIp$94^wfo_#9Ag2E^BO<;Q8pl#q6W$ugYPjX-iMnpQ2R(yyDX@P8N7HUn@zT^}kL<{f46MuP*W_v9M0CRymJA()A)n#N6sk&qtyJ49q<AFgTqqFpjGjXYT?ix8q)!}ILoc3^YF}voCWa$Z`x6;sLWBvad_`d`Z|OmLWbC^7HdMK;^aVl2m0MI8SVE0at*8$l2f$NQ+3&-u(rU=8$%tu^0d&`c0)#i}H9{4wekH&eqTn`z0h!fn(q^kU7)g^xM#Z_k&59Kr)Q{%Hiby7B4Dv31=l#tR$ccrO)6PSgM)4_+L_*n|0fyR~F}O<E#28MHnYAEaB_rk_<@NHt(&9z;QC%KEtYH@;{6za$nF)YoW7iadwi5+28Z-7*ndWHJ&-Mw5mb6<fQA=vTN1MI!t<)DWBh^+qJti=dQvR@}M=o7yb})|f%(3C<fip|im&7EWagwaCWPTqdG--XF!wxztQglRw6)rYNii&Jn+@g&nqI(kq_rx!$$-og49BPhe>$jexK?YO3u^_HtQ%Zw&L!vLguUVk28FZf<#u<+c`KO%*GYuc-TIpv->i#rME+$V}hTaTo%N9$yj5JAehd_mV?jzOQ9wm`$@<?6Fgpw(+)?k;83Dh`3mYh!+S#5lXP4`BI<04z+90b12g&~SbYMS;~AMH;Y-U90x=|gSnuQHeb;O1pvj8jxwd37(lP9mSdfrw%(vZtfurf8EJcx-JV`OfBT#+}ARGTf3WP+{~}+S|J>+5zc3Dile3a8cH<`>Imj?@r~H=5nU~k;v&+kqSO438$PkN*pa|AuTjfw3tCf+jogwGF>T&z{Y_~)0{i1%J38u3FT6q1yfrx$UTMiF>38M)#`dCDV7<XtaQt&wRT;i^;T?js%Wi~?&lh30W}OcHR9l15fKdNmVlHaWvt7QRpHqMx?N4n@g=y=h}>*f(_bz?&1UVyEGBno7+5{XmTq+Kl^ez`HHOA>AuWltNd1RN&V2r5Nqh(Zt!#(9+|XV;!{Bj^d-RadaTumvW}-D`H)6sO!FVyF1}J5~cx%fjCg|pGNlM1OI}(eNq{A81tvJwH2E*~$!M5T@J>ZeC5IiauEIoti?vmWL*bWJmpo`I^Hz{&JAlyvelMtgtd0aU0Z4L)=#mWtsPcb5JwYV$d^c8E@_Lc-RU>QwfZ9b6S*-i0|DbxGA55_G`UzVMcD?e35+4A6~(#U*&9o)8mcyPh~|JYrhe#GWuD>U#cX6X6e=~tp0J3@x-QI*BLCS~yH25>3MQPkSlxWu^hvE0Ftm%GU;$EE{3b0f<x?>e{N{6Bif{eJ;;Ng2!"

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
