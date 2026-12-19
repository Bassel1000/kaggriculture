"""v73 portfolio (shop-routed: plan-0 opening + 12 continuations at step 144, yarn-keyed) on v72 stack"""
import base64
import copy
import json
import zlib

_ROUTE_B85 = "c-rk<O>Z1oa{Mnk_krvtDbhEN)H@@rW;oEtHr4}TFo4%EV5|>g-wgkEOJa9bS7l^GWL8nywfCeJ*{pisFEcVS@|XX9@vp!A{@1_!{^Fm0dGYi8`}Z#%H!uF}xBvK;|NQiWPapsK+wcGWm;d_o`Ii^pef;yUKfil;{qfa@7n>J{ANKd3{=M8iZhm?3e*gCE{AbzMAOB}_{?4Bs-hKEXf2sZC>(9UW;my1K3-`n4$K3z)=EwWbFL?EEc(K`rAHV-$zyJC3FJ`TN|L}3z>Q96B=G7lR{(OAY=La1}bL`^zr|GxP`#gKo@WrR5OkR2RIQFjZKE8ST`qxii`S9^`*PWL=4eI1&v!}=ozP*37H~JUmfA**NJ%|1K4_`jKx))tKe$ySb;lcB9k9*<$e*gN@?|<CCefSA1k@<M>7JTaSPalS-B|n+Xj%w27yh*2l1xpFM?bNix{fGU#`KK?#M27tjpIb6{!}!PJlTU+ftyQawPwQdw-eE@bu^zuO9ij51$JJ&HZ2Z#G_;qG@@*s2k$KS>MG<omo91i_HKH%(qry~*!{ONQ#Z$Vg4-h0D%$LWs4Jb%9$=3QZ!*?h<0o_%|baR>9v#{KEr<rmLQh36Ugt$r;TZ@tmjRTw)61{Pc(&p4oDLXQnluPqGd_-toD!IiXVK<BS2J(xUh_Mv49O$Rx%Ftwcnu0Jr1`i7Y|6#l4jV~@=`{?2$xynlzkJ^sph$iv&W`&S=+{los<hc|EE{PX;X8=eHeSTT5k9iKe&WEsqU4ENp9X*v7qr~RHeF5z<7-_K`wyh`VWs^g($R$w-|yr;>lL6@Dg=Cm85bCI5-MhElvgpur>E8}CHr<q{?E^6;^(mbuLm0LTW4olAJWZx}V=j2`Y`6_GNE{o=7<(n?f@IRVTzwI|y3XuwjyM&zNeM|8ay~g6z%N%WXab?D$x|iAe<fV^*Aoe`DF314S+|I?rix3joK6^Be20>{wftk3hwbpVa?)<{hTxv4X#>&nkxED0{^uQnP-~FkFXOK}IRzb)4vW9zT_5wH7o`*Ad$Z=++jl6Jq1EY6x2js?7KHuP`xWa*l!8=eO!8FFekG94#p=U6_59P432LcrQxG0QyA_EZHDGd>_J-!kmQ7}z*Whg@0A}mN^eX2zQQfoxq$RQk9K>w@nDxPa=y$8WW@q)=d^ritE8I_wij(KeGI2MyjrgurIxd`65!lKb#H(hDF$I3j#KH__}jMm0$?>usayETu>npXh};EkWiQ1_18VBpV&6WkE%+9jxO){-fhjC_IWOVE2ZL=9Vp(9VAqJ2;?4w971_<%T8ln>zg$_V^r3f_Hj?8~7VzcwNJSU{=`p+?2l}pKs62X>dUxlDw^P?E|aLcu~iU%eX3Kv+jD4S?8=S7U5Y7a-w$7Gn-j0>uT7&7K$MuvN*<h@TO;7&BAEw!X&xP+5?@y^X524$p!%+NW-owUoOL#15<=sRVy2`(GtnRCLIF>UE?%j=7wU3^D)dQjj45y2>=F=RRTJ)S$F+RW)ekN=~8kI`M3v@6$1EK3xb&hxCAdUa2_Z4%AV&oypF;bdO={y__zh5Pu}zT-NVmS%LKRp*L^sP1EI^}<lWcHZDU(t&cng<%#6RSiYJe6d=z%%7PD_=jOk_s5S%Wj$H6WoXU|Hg;iBl>@W*k8mfNWr>B+j?$RHzlWU<jV97S;?S_ps5GuDjOvD17xCENe({(k@A-TmRa{kwO625TER2kL#xItBm=5rZpG#UkQ))_c#Kk1ZZ<lN>XypS@mmbu|6CjekDJ6*I-{k^3qu<O(K!6`Um}>Yguxp5?;O?IviMtx*4rJ1)$H0d9y-HfVN9f0l9hT5)ZWURO$(vy2}nB?egv?0Qe>%!w5<Z^Ah5FmfXK)3X*1*QCL`E^V>l!6{O-fwllT7iv54d}pNg(56XQk9#v(2%zincdDPG`TFqi>7N_J4nG0X$3MUgI7^Sh2Ep9FCymM-pCSA7)8X-2WvGsSUGzN0p-;M^OrGHZN#vkIh3|S#C)6Fpe1PFV_#kXb91{lEj*-$1S{dDRkY)?q@$I@7*9a0Ms8r5<G82z3-RlA-BuzprIfL)~M{yhrY0#k!;COO~9xM+!O$XWdE=z1ExE<#7e8W(Q*{AZwVB^t9h0HkBi88S9bO)-#56$W9yfdAFjm76+J|VXuZE}mh>f<?^X62+-HELZW4FEXCbk_@7dooKqmvt%DSu#_MkwdoPnJrm!*=Q~>bvb<^&m17Ud-UfLoDhgX(%ElYcP7(pS2=ey^7ysp4sW{LMJ&({wk!LHy;xP|lx<!n@+s$rnm7dp06nK*Pb~HAV+WHCwrO;ynC+y)|NhN|qK;(TN{DpCjL%MxJ-=mbe@=sU*jyd+gM$U4{(?Dh)NYM4C1LBX2NsRX+#zOuR(qGaO@W?{6@TK05(^Owi!0tc`E3)&Ot2Bzn2Zsznd35gSt->HHOHDGaDRwh2=<1N!Rh1Qz$F&k)Kfe1agwGay+_eYsTh>H#H;qdGe&erJ)PGm6D&;_FF@VflDZ5x&FAOs%y}<nKrr_LwP@UeemwB9Z9}3Kq&b_)`|fQvq8_8;fS~!y0>A~=HRotou%*Hj!QO(OS?oRytfTlP8}CJ03JebeKjJrW!7&DEft~{uZk}9x#hik&BW10Of@!>Jd~KmO1r9{2ML8iO(Gb{T&dJ1oWtSKD<*-L`RJO^P;OOpoo56s_5i7M~uzJv|$B^UkKK=2{+dm!yR+^-e)7YOLbGc1}Qa8w99#m0lft(lzj3GXN9tQ=~)Y%yS7|ADEF%n9qQ<k)Xmt(|i?9zO%b^vj7702zv8RHC#lcCU>nZRO-U^mPNK$SS&uAd?k{Ye&CoGYwy9DE6x2n46WP(`m>yS}B6RGkX%Q|e+bz%e0&QfXTWtc6c~Pdd22fz6x@X~<L3&|=hWY!V<;sZpB4gq>lEyWu>5opT-W7<rsp69x41tH8{pIROZ~T5HM2j08NZnEyBY`e_DMqX7Ur-Xt|{sPu5QF0|c9`HO778NXaClmv3ph<cPxvE4p4`JgyBmfnf1O@0fct~4~#3h%bqrRWplUM$WMf9}v-kLL-ZGn%%U=8dq~3VJwG@@L|$RB2~%;~8z)GT!PuO6jS5E;VWGR25)8Mo&8)E1D}L6cu1{t#Y-L1aQlpY6C66PuiQVU_}0k_L<Wf;BR8HcCe#n8}NC3tVDB##uI&>s)+?u4glbtPMO44T(vS;mJ|BHt-+RHLQ5{HRb6f@_zEcUBHr#vPASI}p7l)z3c<<Mrp`lRYZP{%<iu27!3(HJpT7{n^lZRN9~Li1bz77LnHC^&)J#Nb2+_8eS1uS8eBQG=ze3inuM&?PDUXjhI66thcS~#aRw!##qOJwPEX-$eW8*|bP&0M&fS(!FWM~mhp79yf${!sT&v1(~TS(dsUY1c74CU+As`=7PKIV>V1={##>4&ScPRR$hf%t7NDi41D@bG>wgK4`$FN)f&)S<m@$j3u@KTxpo>+}emJwE8icy(?A2o{wRxSqy+f#MQQd1d(r{Qi(BkR*e&pNgvD3)y$^fev&jRQpK&WD*706SC>tf;0Ttjs^rJyqd`u41jZ_3W}}5sVEW15XG5}W#euTF&*<C&i(*ztSf#lUuV^o#wRDqU7^8rfY2Y%hXB=ZljeS^y?4cH?SjMp`q3}$dfsTTMS0J?bDleUtnZiG3bg_`wW!sU^vv?!=i}2`%GcH%;gPYPj277`n}Z(tO{d<-zD}4-PDEYDAd++MDIN0F!(0MK+VGLebR0k9X1_Lp7_M<KYdT-2IZ+vK@T7;!s}?7VSLDsISrrtHJXH@N5pjX)#P{aLBiYIao$2SyM0&6o!JCmN2+s2H034b;TX3|r6+lo_519M$)YQ8+oj*?Xsh{Ji$3o9AM-!yU(c+a)Bew$c9rzkCn3v?0MzPs|yJcg<iz#eYD~UVH^l+y}WhTx(tS}EwSzW5%6@CX|q4#BB3#$gN^P!f^D1oDJ!V7aP!G3l%1gVgUgb+LyW#|K6To&jEA4zsYMOB27ph1)-{Dg_BSH-+KoK$HR#u)VZ!3Qp0tr51%Qz>LRR8ANvF~ewz5n%<4_nJH*XG%b83)<LHrJ1Oc6PyJ*mP_yU$(5sCW;|!3M(nv4#8(V&?_}-Ykjm4WMZ{6TZo+*)@^y^LZYvb|i;R`R@&QlE*O4*h8Y`)vCII|2<gr7c1oO};1zeZq4glO-QQ>J>X(8t#1#`QXlVL&nmFamNYjpJyb_0e(k_?y=&MSn)lTQ-4=Vx}G!m_Q(J7G~bzByQ8n>yv?e(H;haoUx?XGkEcpVh$#_BcLZks8bcU|o#>v7{na-9E=yUBldwH#5GMuPKr*Yh`2CWb$=rGOtv(QBol~bE%&$e~?9m@Nu11cI=eA?9mdfVvzE;`5ctw=gb7U=tfZK<-8BZxx7p@fvpExXQ6T$=t4FNWEG4}x%4FXTVNTztUFBCiuj?KIp~WtQ?L{@VoKmt5w}vy3vAhFA7VlWRkf%LLu4x`#xRI7`QKzWNfLh<(h4g6fR~d%rHYsYC{9zLiT)s)J}kEQE1#eW*E4W8Xxdifz8u!6cVRCoX}pq>;LS}h7ZW=Sa7hr?!Y2C8Q>_zvM$tf*5%ld`i`Lm?T!5xu)-8Tb3Q9?(61U(aKTp;(H&ugy!_AE3RF$gacmQHwJVZdtS{16npxBEpqd*oju~uJiAmHgqfhqm*HQH|1&s2^k&3RcZPYfjC8Hw^#a-yXI2(I1uj@ZV$etT_C*h`LugG_&<A&V~4J^US!2jv^m`yj?7YpAn!uf|5`FctbfBXaR>R`VgX#z%}d=lcRfLohxqh0$Z^uvz}b%Ai33h^+lr<p8-#lcO>XbOsE6xMnp{La<0V$l}ONyOkv=Af}!;W+f+yr~(2WCKwA_b<ZvzmXJokj?xFZFT+j2XSTeSOHCtNIr@78nIW#YMir=JkZHy=;ZCra1C8L9q|ad44fP&7CdEWc^p#PkJ2FY$x-N;e3{{Aq?*bYx$Z9T^+vo+hsj{=Z2D{tYlbSY1&LtK!RRTF#ou*9snS`LgHwpLH!He1PvXbJlUzaKSOplrpcEMs!sM0_SN@I#1O}AW3;l4Q28th}VF_!hogA;sYgj>lLef<*vsPw3mmc5f+Ps2OD5WH6dU||q*Nx`k%SBh84RSb^ZG>ddA!XohdFkcutmM>F>bELszg8SCWv4V?{^`GjM5P^`B|4btqJ9%F!75W3?M8$w{#n~Ymy9ab3MUaRAHk!7)tCTp&jaINkgAXD70BN)`rbv{V0T3HW;Za4c%{oh?vY(Zvd5jjvDJ<mqkY4QCdKD~v1Yj5to7WJHD|#J+JE-VhOnz*pm9hKY;Rh9{>az~5yE_zj-rG>CIHb(5WYID%Q9>Q=S{MaQjx<L|<Qt%v4IqS8i#QbH+McSMQF4*rp~Gl-d%-MdxnyV9HIz+vrb`fz#u5`B1CSxZ_2ptKiUp?g%hn$HYRU7WFr`TSamhb^$%e(n#yNJx7GH&C$Ie;>j|^)|>q8mG**N=I>BaQa#DzY61VrAa>vL`Ee?(2UP2#%=hxbYaTle38f3!QlF;SNg05b|<V%J-GfZVga3Ne$rP^!A84w$RYO>>!po}U+^w1i)%#-S@v#Oa(&Y1m2PR#lTaC8P|hDGis)R*-^G(Kn8=7ZjHZXW;@9$SzJC)h<+tCMtXF%hky<wWfT*BlqxfV}{9Cx=)yR4EHNYC$bdBOfO~~a}*Iba#^aWfmf+4QLrOe&39zQ#aH-@@4ah2#HBnP3s6CFSq_8m0j~v>nniW<H30k*fe(2WHd(YJ<qQ=7i<88Vp0l1-#@P2yfsaR%Z+HZ{!zLw2n>?Xy@0!UgVpLk-mVTL<Lk=l+vQOf1@9U$ye)B!pKbE*p!!DtlnK}MaNv)SmXiLychsUiZE{+~iBy{!g__Py%`^V;@OJ3o;sxt5ZttY|PZh`Ie;8pQ`8Gs=W8#e{d6$)-mbI?Ef-A`u406TyWPSzYX*sh5hz_>XVMO#22_N%WWhg_sJN}v0VO3s<3@+h~IU2)9og+nm<8V(9jx*x3^Vh=wNiC_&b8<$PxgaJDYSZH8@^aFwd;F>9v%pppB)novspuj|cL9>IuQdP_sr4al~V7qjpVwc#J9Z`ZVt|q)Ei3BAWg{71?Tx6<*buh6Jn9-}|kUAUf8f+{82gY7d8U!Sv13#dJD&8Y<UE<DV>ud!J^&s=xu}x|PogJlvrp?M@k$COeM-5nJ#D#u}Ra{=RE7Xdkgo4&Fi)BzRKQo`NL>DOKkf@00%-<}h;e7S5znN-%+>|I}py3rr#U;f!RNyk^7TaDF$6^Xg^a)lEfQxn>&^z|(rj$_0{CTvfZ?yA<(!SiIa|3&M^XLWL^9GZOrlQ6}UT;@WPv?y=FJP90&l8#`e(l?KT_6U<3eZ{W@-a@xAv>H&Ip$M%+ZRkD2P`NaRpD!-=-z$-k7G4{#%f6n1-6bVw(+d+i>ao@0EL*;5NH-Up&=pBe*vMgboraW*SNCjD%X{p!I6#IN&|^TaXKU~rmYxvsga<6o%rCL#<6GyJmc8+(z?Vesd2FcQ%7&S=giHmm6s*_4_tAbD6=0x>p?-$vvkrhv+#*7Ke|Q&KlFWB@}+g5=U7-xL9vl*5RV0jsTjbZA2GSSz*gR_R$-0RgPHqg8^Fn^s;o&HrYY8hX%YqLdB>@+mJ~i1*>OkFZ>G`43OIKcx)KA+cq(S1i%1=I#*!9*bt4WXdEaDL_Vf-|QF)40(Pcu8(lr{LS_t^2%)F2oiLf-j+chSbGfs14W7MHS%M>vYuFy?W%S*wAiVz;bqf)4Yiqc05Srt(B@4g!o;2=0btiP0k!d&(@#o>$q)cih&2!WyLhe0M5$|a%=lSXa(^<Cl!$KqF{1e;WNRZ4jP$1u4b@t2YWbNZ7Jr4P-U=Zh4G8s8Mch?@v_>C*s1Rt((CTJTHMnIVrSTX`v6#HtO?!j)OLOx8ayQAF5$QTu`rH!+Y9K6P8gWN4`3FG<nXO%il{$bIy+r@*+1e1+!<L{opplyq}w6`ZQV!-XjjRTPpUDY3;EDAnBZogEhY<aS-Lgc+xO6egV3%2=%DC{wmsaV+7|LGB7sLTgf#X;7RYR0WIvP!>#+XeZ-ZQ(zsy4f06ie5@vyg>FeXq)D1R1MnMimSP`r8F(LR#_4$L$~@qfvDMGQSc7GpUhS=7fyVAMQfCCL>!xfpH3ZllAu0#~HTZ}$6g|<K1Z{IsQ=MW8z|b=DZIh5xDuNd}4Fa=(z?p&cofu-|$qe5l-Q0%ItWhmkRI-DloGec@5{P4L0wwE6#Ni^cjJ6dyshS*V&a;6v9&Fg;BFs-YiSgWj;4v3=;`!Ng@kr@at#V;1gKM`)#!^xmo_5#;AUO!%;G3c`vgU%plz<omk24UzYLGvfLn~nXue1aRPgsg(n<4jM={rFo!IozplYIg@#?%0j5+9l{NA<LnNfgJ{PV=X=jhBdFD?8YX`!TO(an=w^ffn}?^rLLq|D`bymKrV9G15LY#WNUBMEZ8%8monRn@V|L6X}-~EM<ZigTyT-U5n-DWhO_<dLk)qo=T$Fbr}!AswFJ<pqs;-k#5RmOT4mwxQRp&*hE?&#a*V|v-7S}J(3s~iF^gs1l$`{f5^saDg_q+Wr95vNYfdzK7~=7B8-#mvllWELdQFuh8p+ad=m%va$A#0VI`s%ZFH(nPzxS;r8~g2h0w7@1Be+yNM2g5LJ5QQc~Wdc1Nl3nFeFR%TcqZY14uwRoBP1AGL?%k+!m5eBtI+CF(4y9h`t-Vb*2f*N+g<^9c?%^IAD%<fBEd*JuR^Z-N_rC8N#Y5QYp=?`$LsjvOqSJC!^e^$bpnVO0~o{YP=JlGj+kQn))V&GAd*U8%f(#?S}?`8&#SVn;6DyC3_UGGxt*76xz6nDwYVpaK<Qe-+3ZomR1Xn(M&=*mrUHH)?3HDZhHBw200&JQB5?7ldWRQ3-*oFBBO-$!!ll#6(z5_^UytJ(f<<QAgIv9M>}wt5}T>i#ujWC)X#yIerK=91dV%^BA{d;z?kSd<xN;>IwS7WONPk*7c%T`E4i)N0wQ|szMGY8RfCRTrT%9W7Ae(WB=z}MH&0-*=!8mvMb@gf9Y%J+6*NH4VP0JbCqZXSU(zu*KoKyHOe07KRJu45A?ckTQ0%Ur2Aj(75Pi39R#TpTsLnUC1HI8VL?L(>$cSh${5Y3%B@TM3BD(PoazDAH&dI=cWgJ6`9@q5`%ygFm3cVHr^I05$V=$B4j96V{`}Oi)c-;;z|6tG+S|T1V7u8aY=M}wW=t<f0W1^cNQoC~<4Z&S5wMvx%A!)JVd^EL@Y5+_{l%tt3?>VkC`dgRf=q9DZ0cQma7Ae%bZ=*g6GO+q_6|${R^f54iT6Nsr(%18qaJ`ZUI5+#P8=VE=tw6r!h&r5s4$i>Y1x$UQQ%hbOe*gwcjvjKD9@bj^b)E&S2~yz}tysf>?Oluk2eEy0hYvb<>g4ei{I|u*BN)f!XFf0rNMP7Gkfv;df($dGKk|h{e7Me~Bq`N-1-HsMe<;=-GInTO<UNsJhMW*dS0X^Wevt}4HH=pmNrfy|Rjv_9A2+)8Z_bqEz5miLeWkj(AZ{TSQqxH6sxywqaY~ko@>Gi}kf!+Ar<OX;DtiLnxGFZnG>{L>Ul6HT6JQ}0h<yS~kgiB(0|~xWav)@CB_$Ess;tP&MtyF^OSJ}zMX=aO_P<HVh*@}m3FH%6jx~Qux(RlTTQ?^}q@NVf26{zM^Nes|$rJ379=k%DQgI|RyTlZqLBFV7OFfb`!y!tU!o*Mm<kfPFpN{K-yF}WH9rac`gosOAqz%Jio62xr<<|&d%ytsgvt$Dp&}L#CdCZV=)$>D<CRnMJp5t&v*|CD-6&E>E@ML;<tDzsIo#9K{@DR6YGL|!dxXaK(D;50UFrJvy1BvSkf*U05X0hl3=(?>?^q5*k+87kY&KLvIB)xvDP|Q6w8%s;QV+}zBL*6d3fR$ELm&3U0^C$$jV{eq(?Szjlt!rwLQo6Go>yz`GoiPiOA);vv0-WUZVDjlrmt9JAp<LU%=Ac)NMX)<?NeZstKvH9D0dtR~xiKTc?0DAwq3cK!dTScO9YKzgRj2)@>#tsuMG20&I-OUEv&~og7nI<Z_e^09+9cT<1xzT%!YW~rsDKoxZ(L%D+%^*^jr?gNJEx?W&MR~%8^Dl5T!{}tB0|7a0)$XXtZ8ah9NclT1@UB2WRjmVT>}f^olH3ckGCK}9ct<uj;yy$?l(qU^tWB>i<iVfCR<$Pr*9QFP^+_*_wO48;?!LD{;{?Asm$J?UJ8oNj#(LD)r51a0H+##n(sfilWX4OI1-VkK>&3jYhuN~cCH*Jl9x!ABabIvB`zalw43qDxp>Q_?+=kMYxLyIvYGa(-d0LZmP5VeG@8skt@*?`^S@pmf~Na;lqQHlMV(G*$?!|4LiD40<fI}((o}X58cty$FE>9M=N_<m+)y2K8h~WX0jCn3)W#Gk8K*Pi^e^6G=A6?rZeT72V8JlIox!m&6q0jElcd?%{aJ9cgpVlFMNKtUEaVRKahjXwCSDL0i;x`ICGghBS4r3jth%cadh1gzoI2$^sRw9rh9U7)Shj$ti@#zQGhsQ%nLx-PCkY5q*))BbEa|IC+BBXGsk;QMF#~LAr9U#2_^hG6yhg1&47W_rpm;p{f_$xOdgisRo~Hhy?JlaoJ&oy*Y6+|Qi-7+!9qRf2=An`J!If7DV(Fexox*D}Nlj#klMgj8hdD1SJL=%3`1GS7CZOr~!?hP@IubzI(l0bExj>YZnb%paof`1~ZJoo6&L%Ky?%)=@a9y&%m5bCGEq0|u>LI6n`t;Oy59k0q?at#DBqe~CPgBblddqr7($))iY)Y}ab>%7qfmJ(+PHib#5@xzKl3WA4z$_}0Nv>H2&e6hz##}Fe?@;tAarIb!C0GxY#adFWxV$K!ewe2<-N+pk{n<ut7%IEs7Nyq?k1F6R!pteU2w>kGC85wbv9sZoC4j(_5{LyB!2Cx9Kg`(d+ZAXkD}2%uN=v}xKUpRqn<5#{Nn_dOKAk850}&iv{ROWHuY(-U*%pZ50ze@5cV2B}+u^tv^|&B+fzkgsfSPr^wk2pEKz$ZcMzJ6em6aY|BF%!2(OH4+noKSLnq(Z+u}%v`Q2|J+f$SBW-QMjcbdgVeDX(?q62xRZSZc07L(3qVjgkEcSUMGr%+s>j)&kO!shVt%qXAWbSOr*>F8dg7YPLB9vCm8!pLG6wTbXd=6hr!;Wk@^+1D^Ypcq-WetoDlQG;k>()Rn|C6EhHD%BX(=E>&@d)fWmK>mo=PT<r7p&&B_MFF?@zqc?X^OJNp>yeg6gunQS+xJ{S5c^5dzhs>kGWmn?&;*vvsD{bnHR9K^FGSty#J00|{(W{CVsaZ4B$7H{Z?OlxM%Dg_7IcpL#UxxE>=dO4U;6=4GtH)2IFWMHwM(JJDQ6wn2k)#pC{wXtC_Gt%{Ol{QYtRb$DbU5ifL`Zzy^%=JI`TMtn9-X`hL7*|xURGxCq!5%6OtVB(t{9bvT)?FCj}7>2@{|h)r(n#IgM+jj_D+F!IAS(FWJ1Q2B{MD64P%=E*Gl8DUINV09{3SKK(e4!%4~TSL(+jUd`glEpq=w8r`}*7a!K8=JVs7jyyaTSD2+J)KnYjL<CZM(+s%3@9d(ROe7@k_1Ny<GbDbiD%~;Gh5sgr-+Pc-KJ|Mw&fN4i6T^o5JcS|V{Om(-F4sh_WhHVH?zAUW=Rydc1k?msbK5$i#R)MP8;w~|@l3T<isX4SSXOb~bCWr_$K`0MGWiryjV=C2-1@3GGN27)MGO?}Pg=IY}?aGs&g)}`BW}tFFnW0sZTq8o-bjS)?Y7~zFkg>bSm0`ktB`(pwXVU*pP6#XAe6WrWB7L0T6v#+&2a_kZ`7XNpJ+1ol<UyLeFO=&+&NwIgi~T(~XgbMatHK&Z#g<J{l2&uLTvp7wnN5D38{ou4CsO+Q9!QX?tumRelf@QfV-t7#cDfrhq%u^Q-E{rSG)?GQ^Jn^09UklF#FcU#AI9+ImEM*K=o(%ZtH?S=?^E7_;?*`KLLy`kf08(w!MR^mwLUtCwg670ehi~itRuZvstbw?m@|4fs|#JxU4D9`FQo65K0qR<CFVNgM2q6yPU%Fqc#Jju+hP#Q)7E3k&smy*i2853dl1lv;*pE>v0^o7uHC;1->#I67&lmHfAVW>Ed3`oUQiv8HN3nEK%GmBXo;{bbY@O_BzNj*tw1lJS%>vcy(^7#YYHI;F5*XuEtN8u80*I!sd&I?i6UoeDd&zCLIP=b1b~xT3j&S;G#m5M(okh=%)p6Ws6yk+bAweJ=aI3HWC<3U&ga)VyS$}|L79%w(>JehMG=Ric`y?Ff%OD3ghKGxq4enNmb=J7y1P3cn&B|MxVTu5Fzw}oX$_Zp#Q1Z&!~9Ku$oe?<cW){sdA><S9uhK6z4)6#QDk<yKfxi}3rcJwvCtGZxm-3Ba|Nf^RhR+IIDT;m>!&3yub7ixn21FH6Fg#Khn~P~|L;D&dHed;R}aT)%B$`yB^KjFNXE$v%^Em?tCc`ZofzNUYIP@iVFRNr^8^%myXGliYbKvgOgaE$r`hlNL|&c<O>d!sIfV$YT(-}QdzOl5l3Wuovi7PSsjgK&T%bubjgvB!4KsNHlHIme2eLV%cX@i#gb~aoi)2u)k{x(3ybf?*)Wm&QoKx2PU8n#>7v;=w8^Eq;xAD*?CH%|M*HXO4R>+1u@eET|-J6y?Gq7i+%$A>j^?oq2f>B}Za+^7`Bu#+JmbAOV*Bm2t(o7xV3zI~Xdh>w+&Bm1%{D$6qS_yrn9@G`5qN?@mt!_UG*}~7Xz5p^XK@`694!OqQ3Z&J~7jBw<S^%$H7pL+|DE{<Lu%SRNmH1#Lq_N6wOXF?l3-c<|ag84)f0&FxdH+q}quV+2;qLCHD(7`-%7|=+Wc~PI_%eLd!c9m3q;XBP^n#C6oSSC{h7MM`<Gx@+I-)9rRlK8^DJz=P$uwG8>X<@4RLjYdzn&pkg_&YDgKJwHvIKw{$Bjpb7>huVj;E(_)%TZl#WKGE+@rE-0xZE+_<?vMHZw!VvuK3h6n<2ZXdb?<Ei@XKf)m9InDk5ig{EiLT233T8dNF+3ycZdG~`wl_|usxQ%#zd6>eAA_pnPTzO(|qu?`%=8WwKOtD4a-)*PucB*R2HsQMBlNzB3SU7>6o!@Aiv8Wtp|bH}JsK@O7Y<6Roc!N&&p{59-(ApADxT@D?m3+p;e&9%1CmW+i+K44=((}$xkFiTNwIHpra=EK8}_a7d@m(SP!-R;D}-M@YKiMR?P{(MBTgbz~kk7?u*NuaUuoqL<hJ%3|_=L7e5FvLvd{vYFeaZw~r$75aI!t?0NsX+ukAVY3M9sb^i95@3}WE0?=^#PtCO#kmjdK!{^`eT$Y&#p7@h!m)1K;ZNP<7GPI{|(NZ-VEeLv)Fks4KK|Hefra7W1g*g)L9bh{6E~!$NvS+SiK("

_ACTIONS = json.loads(zlib.decompress(base64.b85decode(_ROUTE_B85)).decode("utf-8"))


_TAPES_B85 = "c-ri}U5^}Bk}UXN^qdc@%&KJ7zOlu;YT-&ML83NscR(}-*t=L@ara?%-!AsQFUkCh2sbw~_Y+B~M-2?nHKk(ai4*6;-Q3*le}1?9?tl5W|M}hj@$difKmPlFeERXbU*G-y`*$BV-~FHe{(t}P|IepieERW!{QH0WU;q98{q*y{efPIN{@Xu({q6PrAK!oYZu8yo?}vAv{`X<`ar1BA{eJlAr{(XmKmYjuZKmJ(%j<6+{+@rS{mD<C|I6Qh{O$0a`@`ptdH2hYKfn9@1>e6OzuRoXuYdph;qdF{|F9VK@2`K%NBwE?e*FHw{_*SiqdtGoc{Xp4IQ?n<*VAWSeAD$0PeYk~<>ceocm3^;AAfrPk57N{;g8Rc?tIy4QfFVb_!RkoKfU|@U_4)V|BHW$zvp=P{lk|ZzJDhk>HL@OtX)5NIqz{V{C+sR|McH~KK%6h3s@q{`Qjt^^vu6}xPDslo5kBvLwZ;a=`yikDS>ah4DI;t!{N8(PhX~qO#6TNJd)Wr-2U<HlP{BPtySw0PwQd!z1KII&-LwZ<}*}&>2bAL6C3~NG=H5pJo_MX{%`*+?x)%JUe4k0+~*INeBb4W1QUNbU8W-l3(EW6FyHZY$7x=EznbP<VVc?dj?=yP>ow*byk|D=r@t<L@iJ7n&%|%_*OK|x8;xCs@d3faf(zu16G~p_c>wBb3ln<#Y-d8jl{7S=%daYZF!{K}53N{eKFL{xspA}Q{ejo0Z<ysk;jbDu_H9__|7LtjynnC%_WYlm4|)CRr^ELj{_$T9zkT@eryu{f<q>!NB>0DwfEUE^$!A_7gT=4mzB?x^lRy2m-?PLeTrP)q%Qt+xN|%AElc8l%U^ct_Nt3SzkL;W^m)#hXi}V~d9x(r&Fq6G=<@Pc687A1jL*u=kG^e$-@@Q|T!^l~k?7M+=PQL41zRDW6%h0=7`KF6+_+LY*-}akFg-C_NT|!RszNL7IUSsj<Wr;SsxUyhT-OKFz<fV^*Aoh83U62W0q@Balix3hyK6^IL0YPatL6|r;T5GwIbbfF)M?*$BSo!b>?ghiWeBj^T{r121@C-7`*HzF-zO3oK4tpStwco=89&(ad86yuaZxHm(?tna)%HKD*DIRg*;hG&NkYHY8;740ynb0#B;D>Tr*#`m?{JbcP_e3Tjj#CCAWP5xiM4}Ly?8;Dtj73<H#QLdL2}q+6aU+LvU;+KFepm5aTkCreOcXDe?1$cK07pjU=8bb62Yj20*(KAvB-OhJ*}1}^(OoxRX}gb=_Y|KI-?L@3HeP$v$`yXBWmVR^3RnT}_7j=v-f<fO{Ka&F8)DtK1U;LzWC|f8U!eLD^gbJ+hOIzo=YJJDIABDy%Oaxjz!K$6o#z+v_!3NlcY1;w_#5N;b&UvuMPawkP5CSG^X+$YnOsnaB;VG!_CeHUd{HNi%eX4#u<mIntaDZutMIG^Ing-i&S6$7y1MRO3&oHSS)Aj%c+-on7G<<`VUj#%?SW3<^OiV9DFy)`NF%N)UoO`<2cZa$s#XqYV<eK5O*#Pzy2fe6%q_)`<m38AX-%zrOaL%|tP=1bn|0UE>`kI7D_u&?As_c(vO)kqYoM4(fJ^X22F~LYU)krm1Fxg-g{L4eW&F5-*(cxg{<qg(tC0yv0iODB76(Gd>g3(8m)pjUz?=^UuV)ebZB;$__KhD!9J$5pn+0RKSpfv6%jM(XBPD0gN~qyb_3rwQ;}ng@sTt|Xy4}bmBY0#u=(`?8aVA;_e=RfCjMm#j^W~Im|H=LR`-k7&9shRt?YI91);3BG)c1`&7yu|l4X!{Hi-_ms>Ai41j`(_;<d|{&?DeXvx6q%*_|tb>2~*rBa=*$dxq=tJ3eJ)fb*GD<7r8KWy9rumE7U*Z&I@y}zzy-q2F)&co-qzztFA5D>q-rCR`BDr#GpulUGFKKIf-JHL%6+nSUHjW>BR`I*QCL`E^V>v2d7BU2F3#DT&V5D>CQ;wp-q#r9`|O95Wu6y|E8Yv7QVi|e)^xi5r<y@>GMCp1DLc&;ecS7-;+V*iO;qB^wZ(-UUjJ6{&g|)xJ`ZXC@SQ+en3(==uqLi+0zAe2Q?oMI1oMvdnHZ?17gQWX$PZ>X*y`L1?l*9-HYo65+tZp&V4c)j~?9X0yZSgN-Q~pZ~Ch^kA*hqFa~fuIYbZE2c5QqZ2XiZ4iwxDOM1Q$sKoA5`Nd%4(MpBvIMt0ZaPV{os>2Vx)5UpbCIcIb&%ts+9z)vX7Jt>pb2jbDNuz2sx<(rSNQ~*O7qs@|E$v*^rC4Xln_`R{vK1$>WG!W*y}&f(^ocx6fbiv`|1QA^ffyv6{kC=AWZLa2-yN+yeyw+hH(j107U&1tm2<>ittv~(Hg6O8lxd(QPJt_co>Q=Ak^1&y2a^u5X-ubB?4-;8{>_D|j%40Sh;+n^Cnv~(-?DZ-r@=cMuHO2CLj<D!1xw&)+#27Mgsr<7SPU-ngqY=7?Oo~)1!g){{fQ$=tVD2KT=Cw?Z<{!0f{n=L<W><|BrdlsE2Y|@;aKko+#g~Wg1upMaQgT+NQnhE^)ilpo@6LV?@{!nR18X8;??-ynIpQRPUki11WOyn3sCpAq%Oll^W}NFNZyMb5G=hwBf4!tzaIF|jv>(q(w<F~efKsSQIFAeKrsBV0&pR9%{kf?Y^m^y;M0QNS?oRytfTrRo9`hl1%`)#U-6r`kQf8CKrev`H%~6UV!ncMB4w?NLTJ2deQhwC0tX`1qMVVDXbEhXb27_c+2sZP<8_bZsBDun!O`96n8Ad`87qzA8ug&BzLgx$_vz0+{`6nZ1uIQb$!YATk9pXpMX5bXn6Ij+wL(s;1I7{`K#zk0YMN}^{xOnIv}z=jOs67g1uw^n+3k^*d$j|IqpLV>AI=zOSez_{*1`l<Qv|zVK>(`M@pk<dnV3(q%HmRCmE+(eWFk<U22&NYZk_s;N>X(yyici%PXUezA(TqTN?<K~>U+|`{S9pPWXM3Cl7@y+x7&~ap-Rot5+>|SQ``;H0(Q=I#B=0vYE2Z-@2>)HChZA8;MH17K6WJFw~G0H*Z+Ka1FO*hKpbz98aGsWI9nGwZlwH0w%?5ZI4qO|deVq`ly0%zer)nVad9lY6WN&j5lCHW7^D@x+hUiZpAh$AxJ&%rrMn)_6I5q3Z8Pl~VQ(ww;mpaONw!j@oyCo3jAhGstIH~-r}8-((%P*mAbgCOc05)zS4b!-z~)+&YAFfeRyx%NT0ow3FjK*Z{1xLfXEY$+#9{3<j#_NM`{r1Q<_fJR`aD$=3#c3bAUmBii66OYWwI=1^n+)EEy0AATvV&N+*t7yP~=6u-IJVBi77nmn+z0!ldDagm&DdEcA(_MR9?X=sK}hZP{H(Kz{)cWFGqD-lm(dv5IGtqA~l2<+si8#%nCm5*_~e@>(*C^$BvZ8N1PnpB;u!~HNO?gT9v44fiMgEncUhq5fRi(-MrvuRy7$~M4M-P2DQpZuZ!n;i?dir#tmMVQC1A)>(=soX*M78#I*u#e6#k$)mf+H2eyIuZ7-Y$e|UZU{UD2JyTVfxwOeUI`_zz+hw^^Fu<`3W5jcB%(2w!z+yM|QDkX58=6yhM3Aenm{sVr0$QDS_LE3LcRrQ7JZ}EW+bSc#MNdII~1vwD1=`w;d^4X3C1SPzh%@+)SbEFE2qr$By5y%kcOlRA;JtC%K{=?)S;Enaj&*i7gUFr78Npn{iFr6Uu59o&g)o_#Me(~OW<X*eruz&jKo4Za24YnwMa_^ky$sT+5hi!#gfs$G@YD#)$eecWp=`H0a>yGfqSf`*xK9tQtkNl>~)5vF?F`1l-x~@Sa=iaFu^844N1dfd1BbDhqf5y%JWCAf<<6<#%zD{$ZGT`9J441nWCyQ6~&9b*DC>(jK9zr7G0@aQ0&5cL8m5;j9&v_H+!D19|ZbU(FmfsG*>yQ@<j#^s*1VudoOFvFSeQDGA<Ey?r=k3&ErDxcq3EJeSdF5&5R$#t^Tq73qlD^U?HXCraY>v2@!e%u~+(oB{`)X8Y;^K!D-h*SSOZB_Le*?A9cV%G<%Y)bXq1MbOfunH3i*PN$es(nksnCjq5Ik08=mTF|7U&EgNp?d;RfLkDL6s)_hKZ_I#k@M4R2de=8uaww0~fE>2;1eY6tW#ECybPsVYJ1FumW!Pnmi#FN<eE1+SpR1nW&RfoCQ0UOYio{l{dZ2c+N(R*l8BTR}3HTZ0+xf^YmtjI4amp_!*FV9iy__3Pt`RV^&x`;7R#9vZh>PCH30`K%Ry&b|{o!9$KY>>sapqz|9pEp4v(aITtCI+r6BO2-0_^=Y6a()koM3m<~xYU`aT42#Y75Byum$>^_BMTa|ahqHcV1u*NoZ%FF%K7Z>BSD}T?BLRP=4gAwd;eZV3$m<PbR8UbQSMXb7gjxk@uJdrm$zQ@-T>6f*-v1>B<x-^+P)oqkii0)kKx62=;sSrM{Q)kDH<z<hSXqiFE|C+yplKh<6Ko`>pD!rUPgK;j8sV1=XKz$Y}r-3%I8IV;lHs$C^@MmBdy{#uqPm1`VnK|eWX{TVRYQ&VlsUmL0%L{DT7$0In2UWGGOhaTVD8?|TGWmbWZjz+_a&0T9<O5z$0+lLa5}>$Efj0VsZu+p;;(zi9s&GAnbc42SMefUS9lr~EQOV$ySb{e<y<AM}Fu;}|ZiG$ro#$F7^o*i~E~Dt%xfZRn%eVl|ysT?}O$?=^Qi*Fg$<LGZ!c8?`kZ`jgIaQ@9B_4p-7Y`9IvX(<Nm=t@_WfaI_C)Vog4HP^*DKMo!zQ)*X|4fx=(w>*q`ousJp3x{zB_~=cfZ*DV-x0@{`?uHjguUcgImpaM8nWoJ-NWAzc~QP0y$@<k(nFn%do?yfhpEud8BvP2UoD5!8XvLVobL+^4Z-@f6h?2F-B|rHsN9f^_OV<JS50wLl!4B-k^R<UL`we^4F*}&xEZCgmITDh6Njo~AQ25fz`6u;VQcIa``W>F(WkYqu}zU>wwlIuq){LolesHXAug~LM`h6<Sowe!<0&1q!~g;$JG&-U7bMZwL7mFT<aX<tBi8#?<$JyfXe}V~Q!bCuD_T?4W_wX~_l+kbZO)ua8fYp2aw0lyhxEGyfq6G6<=BOZ#d))mnz8S>l>JPPni4L->Pg5&paqjLwT@=WEneZF_@*_G$0%W}qmvgN_{@lukuCcAPXK(PeQ=mITiORsFFmd0_^R)o;QwI7a>QM0_f3nFM(_j9=d_h{D{3R~?_tyMzj4<3)@q!Bi;g`H6(J$2AD21=EmQ2|MX99akBsOPtH7oGn+xY2;Z0O<@U+OtyNYp19<G8l7t#rt7Rzvz@js%73;@nZV~(<_Hr<nMdVN;&<+%nNldwYf4ta`QTZMu(g#fGqBJLWBaiy$d$p%^J#g@iqvlzSS9oA2QfWCO3b$5qi#CscRl~k04l&l8Eg-2+rT`P{Dmm}j2QqKlxr91#VAx=O_Fj>TwR-9p^$S=|BY<YXZw5c4~8MZUBnaFg@{xVu(l41ZWWca;YY()vc^!>86hyJwaG-uLPZ32&PyD)4R&M_jk)P%QyNL1NbtALT~+R~~|#&LFg`<bC)dTL_(P9OV_i*0=dZT%k=64pmm89n^)!#SM1C#&|kKrJB`6&JN(Ev;!cHqKZdgNyWlsyLNq<L$>mg3l{7T3Rjh=WS{VaRw$62X^|dmC;eh^~qp|(wes%1@U-_iEmV@py*mS=mz2&+fO(OR47*^s#NVO%*g|@CRV}A@9^eg7wFAxPsDEwr7Nf%vaZBT;$@v!6R|IHC8>GzRxyJp1PRQh9R+RiD}0jn!Ho^#Ql8HRFnt_rJMhz6TN-NDvAxY-Imk5x*5k#`WQ~%hFl5mc-w8u)CQnM>(d}curVbJ|+8@IU$sNKcfz9NJY^Tb-77(zbP1{tw9vb~1@ig}pOWyzZ1K2N?+)g9xpqrN^?NZyU*WPD~!px_~_4gJ>jj-)py{J8Z2*A%{@1jdN;cTcfi~xfp!Juvd<@BIcRe4!FA@CTF^ro5t&t|mepY-leriQ;=Wd|o~4h?MAga#mMn#+_8(0qMAbd+z4MnjoWzfci4BJVbX9UdM_98q@bu{;;f$}PKa^8V75X*K$Kh>7UdYLL>nwkan7*j2s401IRtfboNyr{HTt<n*es8<RO;O1)s%A!Vt`+6%t|zg^e%H&kp9+kO#s(PGQr1L6OdfD_jD-AIb5T-DJ;Lm<6Hy+g`qX&a@ndK#E}!B7w&gyukk5vuZyXi<qfm#woEg4UyKLdRjMRYP{<2%2FmFE-+}YacaWndzj^HH{Sq2L+{L@5xnAd=fuD3f}`t7$m|Tx*0cXMVPJ?_HX9$8~YOf3k<vhp}33|hp<})+2YuXdR0vHh<<|g1RzJ7mF-SXwJ&u&vV<Nj>b=h1P_veMP;TH;?mv1J^L)U>WK`HL<QBMsH@X~zdEK(Uc;1IZ0c$^!>mo6z7J$xLmrQYi4%y*c@17$XX5@eceohs#MGEg721ppIkt<efH7IoWDF2JQ;xDGa8G{dEi$Ne$==Opq$D?yIN2m4yFnP2|DNmJ~!BKMC$^eO0Z4C9kToTIyevB^qrzGR<433pE;2FpMF0~3?Ng#{$g*p=8z0_?Pt-LLvec+1gRFVA(S`YY%d8E@lnbl9UBj_3p?l9A3J(Jdjo+Dp1QNu=~Ks**8f?~jce#zwF4UY15HPbU@(X!0VHh^<c6+V+OOjADz^CAjr@J>=;Eh&63vg3|o-Ap!(c`A1oy3*&$h$&{5is<-t=8}4{y7h&U;%>4ldol&g=ba)`beWK&bd5o$5dyv`vn(Xm9W2@Hw(SE;#%YIZtT9w*m!bl~MYCxGc&W5d(WWDKR0?%ao%k3bD^Fwp?%SIH2f+!VB~l6jb0yvshcn7e%ljN61cuBW2ANplmS`=^2DR;5uEZIRepJL2O^U86@j8HGm}HOmA0-Rs@=tCkeHh-dE2O~G_@)p>+(aNtpBET1e{QoY!FP=_OCE_TVU;iP{IO%;&dQZpxlEdrH#jp7l^06`5km3Ah(q|PbP>^x5fFAV6c;3KdPst|4_T7FwiK9G(YSE0`ZP^^OvyHfZNV8VysnrcRz;zx2DO5UXZh(5tA_GOujn(zX&;3*OARfCbs1#`Hgm8NNgm{`5J|HpYnhhG8D>?8@sH~(pK%0&*;2`qinFhp%oVx;<pd@@@(jRdk~9gXOcluvI$7`OYNQQ#>#8>3k+Id!3R~A$IlaRzN54(Na*4&O#y&RMYy>3i_IosUF1t;HArQbMBT7-sV)qGB=OV7U{S*MHWsck?A-GhuFLVzDW)Ok%1_?Vcw5fS~3UfI~%E|grBV9PwCQ!Fdv&X8Y4VtrOY)n5xLpDn2P934sXrGr-*kR;%#YG&6<jfga&6X%bKN+ODHB}{-ar-yLPNZpp!E1o|Kd%aqxaBHIvIIgbL5{~-e^Csw4Dk(1N(pNAwbJ9*h!esHCcKA4@6Zc#6hlj0K5=gCrh94*Jfb+QVpOwA$8wP2jvm&rEbbea^%TVR$0`=AlUZt2q|elpvS6$ZnTdhhsaBY6iqe5iq`#~Xn-Vk^G*vmRRIGn4izHf65otg31PR5i%UA=J8L!-fZp(2-ktth)c)odfh(vtX4D2BxU3ST{^R8mQNP>$*znBX09SkEKvay<?yalkAWcvk*a|UnEAr8mIaJGF8Le)WNW~Z;A#uS)t;*bn(Ya%Ahb%~KY=W+tI3XbQG0j@2CTn$Yi=JOyWXSoU`@YH8Du?-Ex=nQ8?)`&MGzK}yUK&6@|veEs?1rDAIts#<470DBjKOgkf2Mz3*$Dk>((FQ<60_J4*4|mV*scRifC-=OMgV_;MVau)iO9BdXI1-NuPO#V92`md@QYjD)naGTQoHI?qADh&Qoh~gvKCjVGO~rX=VYX2aRNP-!PnBFxz@<D$u~8V~CL&g%;KBKwEPdx~e_0bOI7TzI=3KyVmqu@$^tzelGZSw<zrvt1sZ6aB%L@vOln$fx^5Yn}$*O5r(|MR4vs!%#a1g|0lA|5DgosTSYGVsF4C;3*%e=Ga=RhlsrJ5sI2(Svdj*|#$Bxf{xddU#&{X#$dbEOkCTR=o3-A}W!t!fYetVaEeULu7Rj21lq>gMfc7N<|?rAV`PJ7HuOTtTvP3iE2unFO6Nb4e%M0DfB@eML|NsIqV-8PYpHpb%ZXX*CtgA=+!*9;BREpw2h41HIWdBpi4d$f#&B{5V%&B?)>e`nmBAa=#U&PPM>yWt>Bcy4KAP%;uB=3cVHr^I6J(V=%MMgU7&|*?zrl74D+J#TpE{LRE5uU@bvWBY{p>7C~@S;&h=n$%Y|DNE}3KcCLdVxW}bYDVq+`)+$a+-^;!L$y7u&njP<6Dog9Zby<yWQ#qV)<~T4UG4FmG&00{%)vvUWZH4NQffLlSPj?Nbmn-3EB^7U;2v~PKE6ZD@eN6^+SOgv9f%6TRdO*j*U5A4J7)y>Ga+n_1TK*pMf_8Vbs75O~F!)3Q3=jw5d~}^(CGFH9<g4*lX~7ue<;OpW4@lM6Ih*EGgo1uD<3{pjMH0Nu{Uk}#x!GFf$Uhc+gN)4@mwZp1m%%DTowfc1E!SF?_{AW*pg_5*<c#Rn*lWk#oHWay{>yXeyVMo*a4lGf8<E&U6S~Lwm5i$CR6P*LQ2ZuQOIAmrFQ-)f?Z<&GL7--;LLzeBb9hpxgJ<wW?&t#fDmfA|p%Lb5HmnG;2v6@#f2o?KSZs@(Yy~j+857UBoEFq$w>-QJ7|qkilE#5;OzXCeh%OZdL3oWm^j4wq8)4FtPiT57@-d}CNM>(JDQsi4zGCtL{&}fWmqcb(6R@cGSLUg5dB^~<qr8fz5HX93Bw{#ia|zAI{2n3vS$1_?+Vx7*E=ibRIvaUOkyF|8!;to0simKTa?KnoE^ns0$yDxE!#qlR!k3@nrEW7`EO!F&e4&R?Dx|?-J~5F6Qr{OuH%Q*iYSL9W12}SQD-=GaUy%+HRk<@pfsRr?Rw(G6HjSl>er%YSK@daUH`07cYop6)-1T`Dg8OkW+;cnSWlOo5#+;N6E$8}@QD<k*V6#LFenGjDoGMHVy{TFyWwuZ+ZtfT8d8-KaN1-jomKygMnj5qB%Z}vI?$XrVnznC8Kcf_&X;#PEukMwigg{-j%*P~O=IizgbK{vmnGYzOBKH@=68m6SjZij)Wj5h8wlLZo7c?R_$qYFo|Foo-!9>itX@<JU4L!n@C?2G;1L7UP`lMW$rXa=9ohMt7PP!6%o$}j(gq_8ag1>aENohEW+BQ?)m|5|>ZJRCbMuXz3xSB72RiH2VwEs=B#mVtzQ}4o0a@iu+L+ymQw7()fUsml2Vbl#Z$FxPiy_&%$yiH2vQV>jA=#q#fO#PC#mOezf1bG$sG0Eu|CEcttF4b2y{e*=SM`NmGx>VYw_HD)Cv0R`n_rYZOV=ZaTsrwBpAKI{EmgyqBDgORRhbjE#sSxw1+P8FxX6K-h+Z7sV^OJF@qiY^7R8*YS{8%;LF?#FFDl&Av{4d^8<|}rxXV7+FJh%;NkOoNFvCPil7XZLe2t$z`YSOG?k#^9DQ%Ze*-47sq7}E!%bp+u}2?u}~qnd3dJ+4EfIyiiP-g5(_GQ%YKA}L$Il*NC-j0zkM1nV5mWIc{~F<(f*rcK8+?E`|IY#ebU5OEn`NvlVZiKk}+^))bRMk+k|oZ#X3WeXCtIqEf%K~*iMbrj+*uxdgGSSa(EUH*T|azy;0nYMCR!{X_4A7k=EEoF7=<!S$SB@C?<C)f#lp7`f}id!2?rtJXaCVi`B$uObZ$lR&8c1XnYvUTh-Qkj69dCuBTtX;iEEs|mz3(^cXeSlA&`r9iyM=rbb{0Fk;&P~MB8imQOrG>j)?8EedM8-8Ix;?uR5`q@WvY2zQ-!W&RPAT*ClXL;#MQHJiOoq!C07otSjMY2<(V^;7k^-`pN3cNjc~X4<a))A0)O=5O6zvy#dW|qjp!-nE6ch&VJ>YflY-8WZOJ{4UOB}%;C5Q>U!{x6^(%}u##|l5Kr<H2hq~3wZvCUH>VRr%n67F>3JO~Fzwpx?pXc$^@RD{}`IwB_W{cd$T9W3565*tS*vqvx5ijZ#Zg04|!TRWm3f{&}4U9<=~`8>MNMScZ3l-q*;=CzxRmeJNu9sQk#d0v-6msc;3qzlZb44uf@3;C)oNj6@V!?splmE_4};h)2b0+=Xp8nm1*jeN2O(|n3hq@4r{KI^%+X}b}&V{j*uEyXNO2TALMWbHE(kVeGZoy3U5MHvlnrHKn?y#ty~ZxIX&nd5Y6bK$x8541gQu`N~r&&r<*WaOvgwRf9D9tleTks`$8@8Uv=LtD<?$wsre15LP*?LqJu*6@S-OA}uzSe#IqSo$CJYj``3PRiym)@Lb+fgaX~d=;z5L1e<&*Y_}tQ8@{~<EW67If*<ai+GnD;ctEDV|tvL;=)ttVri{IU=4F?uTnesN?6A-Rn!Q_)5=tk9BolbSC$&aBjbdSlgkkqtwJ7eD|CpXgB=_XjukeX6PdZw!4a!DL}BAR4Zo+fIwsozJ@)|aw!<?5MyVa0IZ=01WqGQQ7cWT~GA<)a?|y^=%or>d5nv>VG~FdS8UmeSY9ZBh=l}@AF_tLq>LG-ezWITdO&v+>Lrj1T#{H)}Vz4^R^haAn>!X(=*WSN%t~UZNOV(h*s`Ub3vQD7Du(%CO+1OT;Clyx?<(?fD>@Vr+-4xh^@0g;l$SF$3nk86=UZ9!MP#*5H=csSO7%!;&R`tuVFvyc;zSNwd+#AP@naD7m)q>U(g&+W~>8^SeneZHh%a<RREPAggf=&oWbIjBp1xfB?@+Klb)m8tUdZe5(Gn2o9sQ2X1b6RiMzXxYgtN&?DcwkKR!evXW+fS0A3GrYB`7m_*m1(n=Z>LI<Oo?a)usj3YU^B-hw(})!;13t0%|wo~V4A>PULd)m&*R_(Ov=ot8<#LbB{#b&_>=gSORg#9tzw+k$`xy|DXb8IfcTpvqYN4Qs%qUa5wzt&Dux-XguhPPM9CTvMI{sREwje0h{v8j(iaeSCEt<$V~H2csHno<*l~|zbV)(?>~(3tt>$qPz+Yt~?o#=*um=HUB_6q0Jt!LDGKKO12160#V)eYz{<QiELghbfyrA14O^ZCAlg=eZ)EL+nn#9N+F_~-nj+e=4-&g&o-j&8V9)*el*D@oPGCjVB*<VC6I;+Vz!6Cq_rK~P)_W~N9{EARCN)Rv<pplrDR>!sB#;+Zd@o?U=PI-*?$XGVgc!G9M`L0g0)GWefne58xFCSB~nuOPmMjJJVo<LW}WkP7IWp#5*-`~s2+c+^V)2X>0#&6!d8R$>-I&-vghUF<TTcMxF9p2OYm+Tpr`R=}AMDk61NJt?#&Eoe3UszMZ3%!en0FZ3ad)Ojv@1dz!YU0F4g*~W@nHHz8ep;G-@$m!&NqPViT68*#biiZ(zy0y!Pw)Tn{p<Of^6YG-<^!-V%IC?ez#2G#+nP?Tjl!D$Sg>YdE*Ux#P}IR%rhuavO27f^0>Cm_{I@E}!0kV!w@@LRBHZtbq+74vS+WWw-3(x6?Nxi@cUJRofhN%&KT6Ow!sHo9_S{+>DCUgW<>i}ZG+3?>BP(r{j<TbXb%6V#Ca=PZm(tmEP;iGX%0=LI1-oM0#_O4srY^mHrB;fq#0sCp3rv}vG4**euxF)vC3{~A&%qc7hON}YR%vmf#!V^;(S8)Z<``9zcA}767|Bt!hYtd1Hm}^)7-sXSZTm`3P#5@#y1<KXb)Vx{?yp#TeF0=(hA4b_I+PlNE0B6TyY=vGa#FWfBRB1eukuU9{qmJyLxHDMT5ta2Y?fjS6=E_}7n-yHOkQkoTb=gBO#Wdq2j%@YhmW3@&-wDQuc{|qh7y$n$irR#7=Dz!2?<n$AOE(dS}Lt)U61|UfuW<-q<1L9kdETUH7edMr|g-V(cXTjwB_tvR!rH!m4ZN2k;jrDUZ7%ycgLa#H`+L6-2WPtjn|AAuRxHE=jZbpEeGQ67mNpRv&x|f_you0N0Oh|Tn$~}qBVb0j8E03c|p6j&}gX&z9<&bq<_?3X!^}s%W1>4XSkH14lnFrk;hr!pI$FxIgwtDVRw<kM@kW=6%dbg02<4Z{BoB**3tm6=7@WXEF9@FYpf<d7fiJn*3CA}b@>4oFjF4vAt^ZpJ+)c<5nj!C06u>WXC4T@&3TvC2PaygPqaBCJYHdHF3YrNOG0aFw9Pl>0ymWaLskT4Z1Y6s!|TuQKD>rMp04zl=V|Qu^Wmr0Ur4GT>d$8+E6=m)`7y0rBH1lAzsqcMJS8?}csX(Z1XIj(#{V_Haef7HIv(rt&Rte#E(0R?0hw~6>hRAt<skH5%ml_c>l3^{nErAzJugX~{_&J`n@`wO^d@{n3RE*7aQ*}1Wjgc!4bGh28wj)t2Txp-mzI-0|LxeEmsb7coBuk``RU_!pFW8_ZKP=5(8J3&?7+9~BG`EQPbv_gH+25Vbp@u+AM@^)AAf%LWgcIT6H&SAuYdph;qa^119l~?eg3GVI0`6kU;f(B-98N^K?&)1omgX^{^Y|SiU~$!rxu?gAMkRUiRZ(u#<zbes>}^TBd$9f_?hQ<PumsFCv8|F%lYCXxX_DFpO*ZFh+U&0J!JPLSW4jA7-vU<K0x~kRNZ3)Pu8mSh=gQG<~qb+-ItyV^3jQne<aMX$Qz!0kU9Uh?qb0`0@YEKWlH^fbBZsSX5Q@=r+HVHX7;{wDb({{uVQ`{-}6AjSn6<+bB0%(c!SPM=38&H8Yvn~Y${xTmkA{=RJDMnR@3Q(f(9A=W>=d~){HU|qm!6=WeJZ$3q^>ZO7ToZq@#3WceE&pM#iFpdBh$=2pISQuP;0SSY8#=*M~H5*=cY;w?J_+v@8nDW|u$dfGrH!s4=-n&r#z6^X~~W**jObiTC(0b9tWLc!>e}3ZrGZQ~swE6&;60Jk+wB-u{E1vd&l}d*&}Wl<IB&xnf(8|6WOyi{U99QDc^98(z9)^(gjz9TjW(c@6n#kcs(n0c?7ED)a7ac1SlMOdK1nwOk7hXvNta4H@ZRJFGs|I?|WzBD0KKXzb+6nr=YGDnEez9+)D7-i$Fu9$en2iQ~}<rb>c*kGSw)`^wI14E$(oEE9SLTS5_q4+JQ<)>)g^2F!8FK!j|MuY^bxLX+JJYN9Pxd@n2^E)bM@Zv-e6^uPLD#dB?~@8O;b6&9)g8Vr-GnyiH-EYt`6JL1%aw|U8**={jo4H;#$mJobfB8|-g9(NR|`zsY3U`^51eq4f{%~~>rkdZG?eF=J>4N=2ZAhh$pimUvAh-jBZMB{;_C-q-NM?*XgI{FD=r>HQU5wS}V1dGC=$#I}v$j`Um4QQK9id=)&K8V_kFY1JG8CRto);$e{b<XNy6`r*qr=uZabgwY06<slh3atfP@-SHkCt*Us!!QXo(QANCOg+AXIeG1ht49a0F({1>?ikR<NW?d(sC23l5r|GHh9n=k=;j*71ONlbDgh6&S$F+V)eyOqES1=U=~fT;Sp&sP0$hSGGH@QJ_{u)d9e5puFFXZ-DdWct%s%;^tOcc*0zCEMEDnT@)ycbG|4@?{84SF@>w*3_q@FzS*A;Q(7PD_st<X|<LqwP1Bl(u29n^5BdUs50I9G{NGtyI2OP&kxj|P2FKD01craE9{#uYIXDG!LY|K$FjHcUCP4h1>F&Vvb&EIs**Di#sX$<uq`d>rxhHpwyL`q}GMR~HSF);q3*Dee=wUuBhCh2VZ0XUU1W(?!sWTwLGA!duQ(sDH*qb%;)Z8{(4<nqBfdV;sI#U0bx*-BlIM^|Q+~@$GWpl8aT-g4g`%#mF<)Kh>ipw;0fu2Xg8$7AQ&(y9Rbf#APk&xHpN9Hc%?L1yiF^%kvi8y_7IlmK#*#_S|gCq+ehHbnQa@bcnoHovK*Q&&WWOj=v0jqI^)^)9TJZH;cNU@1XWW5^kFe?SzVv!OjMAjiW$UEy%vN%{wD>q%YB?oYQ1B6g^lCMY9q~&cK`gDozY-4RzwoI5cYLK~KH3y*cgj*!Y=994I*Sk>{a^KZxpXv2i0+n^ts^tiM#Z#lUBx8&Dl_=v6OHH8b?zblohcdL$%bw5cq9=TkgQ(;gf{E0dYd`-_Q7vF1*G)?3=S980mzk~hWpH)MxSBF9>S<{8^44LmP<KTp+5;ao6XAUfM^>%PdewN<`4T4t=jI`5P%JK8H(zb+ngNAr5Wec!aB=lP)!eL1VUJbYZK$2M=<YyAC67&*)4^6;nE;mdNjh=>=61$KRvrixJNQ$xIUeOvYANi<%|#9D2-EZy38$5cI)3=&3?rDzav_zBi)aZc~0e7ZA*-v;k7JB>iHi6rrt;y%U-@f6Oxyn~o5W&42!;$B0*+5K<h<MTx)0LEnE@O7=i0$JN}1LdK2$r;{AV;)AEMWE6pnlFn`)tkYt2X_rc%{4u5FD_lz74W6?+Pv`cx+zJ&VOpkfiEzb@nNn|@wUqCV?y{1S1@Rlbig7coA=L2vtb!qGoe>QaBv!ml|9%ZTPm<(?k;Q7SBz1!_mX8!*x|0^thA1+9n+ju=Ho|%yG}H#YljYvVQt?q=5-}s9_?LG(I1?0eALbw1`rd`A^47|V@UQ97nb}e^`Q>d|aNA3SpjvKYY9fsK>m+oR9ZO-&?kY-Ui%9e|F|}A!j?pUzMDT+ab82(fXc(uP%DV^aDowjG5uIZRw=fko9Sc-h4&Mp>XtE32FqpBI<`vnT>s=+cB#To<uEN1Bw~bnhrp7V=u#)}9s7&_V*0l!Av5Q}a>_73f4#iQ&5kjl9cFsva_a#D{%vrE;ObW^?3rVdGvckf5S<wo%h-1e4)kkHrJj046sj6y7Edb=%>C21B&Cz<LifN@=kK^&hK1s|Ef~6ggm9AhKIE`x4=BH_hev4cE&ABQyq?^=QUxaBWo2|4dt<@*gPIgiAKFVrA&VjBHm?oE833KH`T+XPaPAvPN5q>G1UQ@3ZjF=TWK{!kC{Yq^Xlp;l)6Xg2^wv?3b@2DNu>YYc+^>D@7VjQsL{vDTRO&O>&lPoxhd~y;jABp@<VF|J>HdQmX8~)qX`39H|el_O%jjG{jw$Ka3RHX^u{h8HHpUHveR;qcQ1sF3p3)yB8d9Gsg0aK%RP~+HLE{;4!ZeR<A5}rEWt%x769c<}DziX0~<miH~Gxm2C?kz>^fOLb^y6<ca_Vn^TrW4g>@8?@3%@)Mgp|sCM-s7`o>N`cUlyVlRw>Wz(kc86cmFKfOtTqnRjTe>98Y{7pHPhi$l2&w^I@9H4tBe3*IFByWHTu&y{~)~)ZtaVWjQLMj8g5XF$q%gYk~1qks<9{}?gk0c?oS*9sAtQ}mh<a85s<F%)jSZ}r#dLos5{wJXx;~OwQ#`A3L3njNCv#5Pq^Q3jN=AeAjp0O2fXh$MJUa;D+JaYQE+qnDdzlbwKi*rT)z#3U#w`|ORnjta1T<9WCQ|qHV53#rkJ&2PyYelSdaW%eo7t4ub-SW^@Rb`2}1vXeh5T@t@iYb!{VcVbQ7!I>EOUt<WK0G=RB)q&-k#dVCo2iMWd#T3#=1nIX}H6`_v)DNm{wljbUJQw+M4NZ~R&HwShXZ<0FF83^cdKlSuaMNKa^NOKv2r96F1m=W7#`eL{ANy0%3B4ilwZE?ChE&EBoz2&Da&sP{H5O3kuwZZ^_^?$J)<n@A6ndSXbanxt)^Xaf(RKJ{$ukxrw1X?Fm}MF85Sh;1^YWC3nh-I%obKp@G8`F+wd9JPc4ODUTs?v=4w&G9($O02h&On<D037hqLYdLdGuHh}9RrQ_FbZA;EJ3kbAQ>7RprBQ_NEs;>#m7yZ*j)r0bjizxPr90G&HSjXkHg-~(DwQh~_ft|rDH&yw#U`|Kt1v}!Qx1ZF<9r&>dQVo;vnVhO2+jp6Rj7KtDqVXXMeG%CTQ=*7+RWnL`J5K&0JDfL_G4Ydg`#mm^al|PVh+Hzhrj-cozX)(Czsz_t9cac9kq+qdZnZk-P|&~t^lxH+aPj@Myhq$7__p92>xCm6M&39I-f0O$m^M}n7^sZF~R+^?A&Q4F8jzak|hU`!MI}9AeWs<PuP}R_fXtmq&PMmAg8a@mI^r>3%LyI<L3T+HaBE&2eb2vksxj8*X{$!mJ^S1wb(pUS)}&~T91RQM#Jq9@7k)R5Jid0nKX&gDIY>pQEYhE*LyGY<$$G5Bx#S*QwkRAoRz|uP;kuvd*;&ZG%Rr8t!*%3b~mYAy?8mp9@$`c0NpBIJxlMS+KaaUC<YlBf9}v2bY=0I5``=!iKh~`2K^!JEyaM>W0!GV(f%uXv9YE^NDZZ=Z*zKv`(8jW?f>O6(lit?P9*!sn!8N+$Cf^a%+?mX|4Iiw>0)6GF1D@$T+eYiaeoHTz`l-OiM^=&OsLahgVkNsVq%8@wsa|`{JRP`7?%yLWEmyjw9{eq>@uiu91vp8-ihXBSBcMFp?1{I&zWYxj2c<QfN6__r{G+-uLY@kJY3pPO@XRyzgJI%znQGn*Bb~E?Vy(`&95<b+ZR=7r&I0s=2R0%6cG6100`lv65UzN&EPxY7y;q4#mu&sTq@z<OMW&K@YSdaJ3?s~mY4vk+94O6NXNYz4PoV;6Oev!mccB+di#yD%t5_|I*C9IGlq=-XXn+)mdretFa(2P=4l}1EF409iz_-~4ewSz`K*nSB=kn@kG|)ES`g7Cs5hwSX7V0PK%4BR_djz!sum<X7O?41z%hMH0W>ua)&RsCd~&p#SlO#g@>n?ay{YJJ87aIfZxuX~NG2`XuTxKFg~aJOOo^Vx)K+9)NM67QPK6G7n3%6sy|Pnn`~sO?b@!aH#8bWPhi;ZM`0pvIq6JG^@)7gQ4_}*Flez=3)a&NYoM!?)sAU4O;*L(B<!}qHTav6aFR7aHsm0ZZrO5lQJG$%<Eh*>LQ->8h1LkcYI-0SI{rnh=SCzVx*rTvhn5EY7hmHxjP<iU5(ncbG$t5#E#;;hW1?de}frg1QtCji9`2ab1VK&c6`vG?YJY?q8lK__9jFj#!`sha^XA|x~XaS68F#<cEk=^1yh8p4M`M|)DQhG&wIG5HzlUbK02hGO-^b*<#Oy@l%fzv?YJVD-#my0U`gLephL>B0~)KmKMSsI!qQ#Bb7$hDyEuy}a%-^ut(vZWBma$knFOlzzJbSQYu>I^b!w*UF%OO`LO%$(}a$v!{|1yYO>98Hx2O|QvTQVouj0>grp=^A1|YK8iy*`}~(uS#Y>3<t+y2P_g9FZ7uFgqr~7hth<rocU4onr2?U2X`}(RV%Up{=+mZr~g(e$^Ie*X$*~&j820l>jOJ%lTv_!bpXUy-Z~@<C0*!r)mjGijJ=eh1FU|}Jo2c3M2`Ix>3rfg^P3G&QGaF1Huy4boKhYAnl<&q4?mpws$aR59z-<-yP00fo+RztlH>q2m!NSQV3-F9#ytCds{OJ%F<Guuv<wDsC~9}imOmu~H<*9afRWJxnUHymzDi@7-t%HyiX`Q;h1qMbsZmbO@9A?CViHzjDa|d5KEbVy!*^oj=|)%VE`4xWzzJs_&#~2WOq@dF55%)V44iiJ9v#9(ZFNJ<rY!3iF1Rh;z`<P_=oGXVCZ*<9gB}c*xWt28FnI=&KUm<@bUxqz_(OiSIt$rscCsRJ*0G4T+4Mn3vtNI86F#1jRa5A(SXLcTVP^T^nZ`Q29k?68$AioL`osI*UVo()D<>gYJ=G6SP5u#0e~-on5GvN4Jc`ECk(|~INpf&%Xeo47EU%L|#x;c#q};DXf#t&>MUjb9d968dTSfS}<10)&O-|xS69J3o<O!5>ClKXxMV?@D$UOuH+)kQ~q@QAHu#;~w|J_OpLPQ)&4#x6yV?trq=2*yfH7q0pMHogSrSeU;1CAdoj4Wi(_ofY;JXDm)Z#8PsnNKJrToC#6K_FxHbW%#iJ6T)BDJo;O4aylYcTVlrU^h0l=90@Jm@!eo8FO%UK@`wP8&$C}roJG6Yj&Yq>yu~)Oa!izAZ@6DpV8t8N>{q?J3i^OUxG(Reo34co@HffHR?a}%_?wQ=LtVXMkk>rO#eEX0Zf^ZQ<y1L-jonvuV%s0YzN1WY3M)-joDEjky^i>iRr8~lNC#W4YVqkoRNxomt@V$FBf)2dFyq)HFyX6e2+hBYW<On#cP+M9Um1Ug5udTvdIGNc}_PyK^{r+PHSqLCKhQlzY5LFreSh9^PLw!_8(W=7-D-Ww<@B2Xz6G!N;_}fyvg|D^Zzsx-Fy@8(zww$DL(o+Out|&U?kf8)e#83+q8%+PC%(kVL@@Vq7@6(LUggKJ5CB~D<Pf3NLE+5LJ++Tt7+#eJiAYi!RLU@vjGmUg?_8AG6m3FWrCi(l<h*k_51exMQ#uGXHb}AXdH#47RrFO6vz~y+$Zz?95T9u*5!CkG4#m68@JMYl{V~kay!<rN)6;`S6Pk~mIjCDlHvAFWVDF>-hGq^k?09yDEo8|HsIwE^R~pf^V2`dEATVk9-<lZ6vr}mp7>GW9-5}~m_CrW#dQ2wS<XOFYO*lC>4XU+R@5XDMispJa8|gh=>#(ZA!uNe1Qu5~KNat63ew@2y+SM~DNVH1tB5N@op4$xhu8~UB|jN@<P%UwiEPx?nj_scD39ARbgT7V?;ka^5&UAZqq>7;U4l?CLxS>3Qe)kIj#Lv?^>XD+U47Gg3PRDSxCX~nkWo^9M0n9&c4oy0SpjYS-M2R@9HfCSrsm)kIAzO}Rc&Z`E$?%*;T+vk(JN(&)S)25F>kiP4<hJemx_p4hkz75ee!Rw@z)<-e}4DjRig}>;7vOJ?Uz(~`Ijfc=lqw~;wZ&C#vDCpd)k%Bs$Sgn56N5;pl0%*qfKRhGPp)t(VzZK6zg+9$7auO*CSGa5(~Q_$!6vuODFY>wGNVd-OhN}8D{u4+J+iy%Xr0OkoiO%3$(s!kWCfX4V!H`&6cQYmnWy#P(UW%D4NmQUq|~6G4*^si+O-8C?}3r7*WK-6IyUuQIZXMMpxWejdiP5RHyH$@ACmprVQp2(m7cI&&v3A<=fvA^xm-LJbdky3YcR_lR}!5BHB?mW#JFzC|r&znNk&V)=CN?38Fz%g6z4vbVZ4c3#3bC6xjW}8v&l(tRtBorB#9vrF3o`N+;PNoGC~Z$JF6lvt3#HHeob!=Kjf_&(P5!SZKq5EK?0nZiRzWRc&4dj5e9wZk`}@u3o&Rd@z$KV}~ULaB`v+=*aTXv&ZsX0rYIrp@D53Gen9{csE4+=CZe;uk91jIO?rbvhP{md0PYf;qpIqQz1(|_yh-)<YD*!8IYeKEabvJjMZc6@d$|}XOglG0q}cEL$<0^1Z8;`TPBQ%Nm2OuR_`$)s^obLfiu$(bF{RGbRF18cxB0`Guo`|SLpv>-WR5{MW<<}FtD6Q!}=Avd9x|yQqs2(ZS4)A!n%kHsr>LJk7Db3qWjv_V*s=xUnZhPQs~nnuuBd@8RR-XR282FRbLfM$0cA%@t$%c=7HF5NNwv#K{zC5)|UKPPtSuA5=zWCd=ZEgzQuq9+4Z$>N%vk!S$I@=zaT~fZhF<%4LVXBV(i%X6|QM=-c%#WpwcTkh}DvYm|Ri@v83@?2W5Gs@Y~;SVk69JnQ?D3szmbpedX+7j@G6ilE<>|HWCMBi>1Hhs4i9(yB0Sh1C3ML#L*X>VTSzA;xW#LHDtDcC*0PYO#7Bnf@Ab$^KJ{BRtq-GMm*;p|EVMVyr!J<nZk5;{3SxdLiBiF0bue^SfO=l9RX<8yq$$p)P%Wa$1ERwPzx@GSh@$r5$Wj;F;{s>bl_|ewd_(Tl?QW>p#WJBK89eB6HBBNFHAc3W37Z6IsiHse0+|0tZPf73M5>U5i1*7CN+{|(@vI>Sp^6y4;V{DM!6A`(;rLro&Gjc?9N>N`;RUCHkI-7j!5bk#NSH^Bqb+M4AkKUkgOzIs@Q;+;t?vu++%fK^|sk4RVK^2LY+A^Lv%<uqJw~37m|^wPRI;uM6{Me+H|4YQ!D0pi|&i=QKZFx)yb7ZvrQ#>=3#tP!fD5bg=HO6cO=}{1S#?p$f)J*0}AcARTr%}!0w(Do8g!SGyluGqrmUqnv_$p^37^SvbHQ!H{kbGy~E<`qjswu-gN^+=xpWVf!<x9z>%A#n=bRoEfonKP3cF}!Gt!-qq^Ekox2vXh23)=h81BSHJs^xXULH8gMHy;Ru9j^ES*_nQDmlU?}ZuxY}RmtD#}^k7bPmhu~r9A8TK){FLJtL)>uIFuuB@uBP?FhvMzdCT5`Ire7q#WFyx_<{?({tPFFC3*KKmXdkIJ58LCM^r!4QjHU!yL%=k(Q{iwJ-6=Pv5;mHgh?Oj>fZ&`wnwkP=vdz=mK`s`uTu9h1>cM?KYLCJNX0^G+^k5vVlfl#pJAw!jHN2Hnu?i$vwW3B0=mW!|Ri%zLLgnajv?Z=v-qjDTWuM)%u#FpJTo91=l0zksV@c6O<h5B{my>Y@o3IKH$$^Z>DZdT$3S+YuCT|7Ox?B|uPD*SF-izU|4blt#*VIxi25D63Py}X;4qyl~VFVCfKS69A=mqi&zUzFUyF21~yQSGd_Q8?L`3`JI&kFp!`u9ePs0?3evocFxyrPD#eyh$4f(H|(V#xe`*xNDX{mk67E<qjzhI+!g{ZD=L-oKdb4qv9BEheg*DkP)FzR1$!4WyU}nT6)goip=?p@^UPR5plNAl&FOI4j3bu-gW3de5~r~fb>czxtL6bj?r9!+@U-(X|aW%Po?W0)$a*+h4t#yW$_B(F;gmb8t~QSx?Cj#8&IrGoA1U?H_Kg!&NkJ=8C|?2`1OFK>6!3S3u!$eZkrJ$8tKQ<K8vnD=tpa)gBnmqi@hgp=^TDP)^w<LJ#pJ@zSpSw5rM%C$Bu1nZ3D@QX;z8RFMg$m^V`*nc&d<8(=xFl+xl3@F#d=QjvLL*D*K5ya9gO}IM%^SxFpA5JxCIwCd{d`WvACXQUS@cURTqI^bQrgMu|5cSmm~q8Q2(0n$YS%#F5CKaMe2oILfUmHBeqcKDq-oI{Ji%(A}=2_rh^`&5R*Wxz*29R;?Kz@c09N*xm(-ndN~`-$s;}>6afXDEb%9%CkG<p%y15n<bE>l6%yXE`mUr9BrZjdYtpwx9z#hLp8cqb-g;zd>FAL?Idm1s!6?slLvgfe0|xs#3;}uFB0ZB&R6qF%Y0RAR>_b|MMovt7~Us{FpBjTuWsG2t7WK?)v;C4b@VzFLxD&ri<FJa4CTPhu-Gq>%d6W+aq}eC(4MOz=EA0m@<y#wo+bT<0lD`S|78gXxTJV*L`Ts;BIX_*psK&(cHm^1amC!Y+Zlv<-Rv47W0?)CR#mi+yq$j<E#LU=ka^aUFT?Vku^a>!!MD0uM4dci5!Jd|I%;}p(WBOwS|FRjPNV`?t3^35wa2A-`8;`icD8rE1r&~=t`*@SM({X_O*D@&XV>5-64)IJ3{r;lDmzECT@lY2CO$`X?r)4W0UEun^&GVnf<;Bl?0IAN$P4Zbl54GGU|!ZiHYZLA<dikks4UpM`8=5>4g^^#o?>YkZ_^Gd<HHnMwI9Z&rbYKegU4_KM`v6L>Uiq4@$jNVoT%NI$;a^I(FLAfD#dvjurTG$yEJ7buYE-mPA&sOFv4P|GmjD=Sr)E~qL-K~1JHa9yyoKUvdqAyk6VxiTqv#fWF`_0csD3k?L7otH?-%b^ind3k51=yQ!QPjoxVBK+ynikPy;`|1h?TPSzs}7WA_iCnP{xlsUXu8WCJVY7#e80teG(Tom#QoN*0XGqqDy($os8Vy%9>3!UO3OT>W)Rr%os>oIfVn#Mx?zd7+B|Ps3B^X^2>dyrVq3D56?EnH;Cc#$%gilljp`RG9)-_l!v|L!G`)^uYs($X?r<ZdaDDKD+)Z^oD_Ve{?8AnlM>?DlFlW6~JJ`gC53{wp-kB_1K4Wv)c6#xx-BvQ@3+B6mwI4U73u-m|sW3G_#~fVOTxxa3fD08Dfkfk5?qPZGN-$_JKZB_M5$>r?gnldi^}yi;gsjG7xyfyq-8><hfr3Tiwz#<`~hoB#cHib}UUp!RlJm>53}hL|!<9u=<=O$LOvTmk@O{?JJx#zxC98&~4xgE&4hxxy({MS`RlgJX-Dinm1RZ{J*BmAJYaYdIyQJveTzTJyS%o$-G^B^B|Mcz&K-<g|c;?E|(aZ1bou*$Z3g3B!bI#)E7N{Q&f|x;3UH`T$tC^pF<L8xQbNn90%j|%$}t_ZlL2Azqr0*T268m>!*hlH83K$g2WEnML?02>+nd=;NBaf*pY4g4FalkF><{!Yqs;1PeUXy=e~X7_|<Xws)%E>T0w?-<1hL48y7&+XB5xICwl;sgg8r-{u`5{5gf0a=LTUoeWV%sx2!=Ny{`MCqje@l9}$c7t-37Z#%PgxeSX&}n~Yu}NDhyeT~h_~l|z)0j40j#3})=NXU}fSr(~;i4G8nHmpmgl4#`}qojWL~uGiIo3RGyJQv{GMVFclYJ$G%Q+pkP^B2^on^7~fpmF~Lz8t9ZML*wZ-fw+tM%Wwl76Utltd5#Bzk7=3!E#ukso&d-|vg^Fdh@slgOI)PhVMv<EMInx<CeWdpzD(P8GdVBhpbe2zFxp;BAW$^5l>m5ExiY#1ezKlx-gR<GOYQ3vW06m_t>_ceSb@R*V0;F|vWlo0Q=~Fv*L^OgND~WnS=ar9w}=olq`oR#0Vf~7^3z>GU-D?06CS>^x7GSG3;J{!(ndm4lL#A`(4@%=eoT1HMA|R)`Azp^rQgly)2dNBCmU7F%bAc;sT<QK*1^2n?+MJ0e_I_oCuiw)Mko6gr&gI>@X(<bxcCyJA<hA;hi!IBP>xUeIbZPKbm4j?-fpQq(se>r=S!V^=>vF9y!fWI<=i>sdgqFYzh~LT^L-DKhRwt8A4)8*;?`{%up#_8NX1bRK}XG#k&bIceGkC8?JmULV*fy|#a#pDN<pr5d-;6(urNLgu}OYqu$H#TKV=la8P4zwT3<JF`0Vp{oc_-Q$gbw(n=ZC-)2g(a9SP}+|Gg~Gu7P<lI4q8w_pB8f?m$FtR2KmCB@m`j=i@wvFE?MfH10^z5l9S4Vb^c~Il31(r-L-%8lX*OJcc09HFX{)wjN(1(8<A0EsV$t4*Cwll*AQ2q3Na5H$em$gaVz_Pr&-dgfyA4)r4H6SCn9i#*Xl^BsCQFAQDi|-Fk6TteFAclXao+<AOYqd#z;*p0M#Q-_5P4l)!py@9SJ*mOwA1MM4jiTsgQ+B=FktTybdeQ}0THi&b)6Y2k}gv1x`Xkr9x)bM%~bJS{^VnlV<yA}ks!jPp`hv1G>ts5LyQbT6%rH`LW~yW-->5UVPYf|t1Cdt?%EQoe?ktNeDRhi8hhWy)WtzkFo;IkBt{sq8M}ZN|g%Iw3UHvheSj2FeQ{`MgZ0=6V>v0Z6MYPepmndO74cieY;6=1qK0^Ix)OT;{v`inrPB?x+c>xF709W&48HyguD`8CVg~zAbtW0RPyIO~oZr3N6aVL)WP)PGSAD<jih@!hj^5C=)ZrOo1B1xeV7K{q2t*e|rCq?_bZ?R2(x@CQ@tx&@G$KlW&1@s7GctaUfHP+g3V((-M=F38?C6UxbA7&QdoGQJ<FU6Yd!9Q)+hC6v8P&=DM^&SE~7HV_A~$vdP0;wKr;WH4hhP5{Q2Rd%>i<Bs~Aq^gp*&2jv(~OQB!BX~qDLcu!X{U57$O*5UQ|m4;aGPiKrourMvM>MTOrM6k<|sumn1)n!oW=eGHi@JYPD)H9;MPaswIISGfHfA!~JWJS2}5ha6h%7A^_@&H=tQTUo;++mg@vs{=kpzFg20kpx@GZdd=@@n0s^(Ponm%J{k`M0{yF~BQbX?;;C*UQtP)EHcWl+)wZ!?(#v-Cm7ooh8`wmxujQald>e*igc$W^8k9ma;Dut~{imoxbyN@nVUZ^z0udb5P!YbNJ|a`J68=`>vnb4cQFLnE1o>kKsqzn~*?7`0;ORs-tRjQH<K(9T;N0Mvj$z&w%Y374Mc)_B`%(A2aEl%Zj1>vV!t@aPpTt_j1&&3h$0Z5pJ{r#@~@o<uxNmmDvgxs%U@$mXBq|Ln>I&hff6mQVhtc)^%-}Iqe%F6jX&(wpv#zNLCw|2x-zk>Mu0?X07FvOF8Ez4jC&2gco+O$m1;VPp_A;oJcRnpy@d`b!Ldu3W&!#01dZETim6OwKTxBAM$T{-!<tWRui8K{p<|uW}D`^{H{M(6P!tu0xO}Q+?c49o(JIb*Kp>+M0y|vftWj=M*2i4`c#-wOwDDPKGl{f_o;~G18}0pqg|hqNyau$WInw9{O-eR_~YqHe|es%z8-#h{e`3oqW*kk=x2FWJwK+EOVn?`=69KGj;F-N3@<0{pJ0kvciF$@*HnrDQ3cHPDK@;E7J?s;DL1MP|7=qZLjT1~V4Sl)!3%`xFE`WklH}<hdoFNO$%XI{DNya$%4st=Xa2vznbUg%73;m*E|`~>mXkjJ?bw``R{i9g|2oh4>Ej+heG+@xNYTEbhnH{Ifp6VKu<`bvR3Jca==_tPS{m=~e);j|cVFi5^*FJ6x&He1zaI|2dOcuQ(%R>bN{XX^;`ZgQ8U5n&ho_+=C?Wl>6Km|#pM3a3F~QQd)$l3u0WY_ics?wEdHbiL$}Guk4De+iyqx#6UEzGvh9$C`FFt|`z4-KL$!`{KM-AyAmF$d5349yX1=JRbxh_I%Ft^sK^@xOIN#;7lVBMD<SDQ7l@sET)6?wz64>ISUa|U`QK&XyN8kY`h`S&oXORL*2PV=rX&Fp;x0?Pca*Y$3+=3O+5WnWA<!z)g_LFXm&tv6bY6iv*50#I?62_-MI>m-;@C}@z;Z+5i_Wz8t7*nrD&%BX}#p@pJk{Ty$Yf=EZ{#!l^gN=*(?{Xl<+t5T8BMg4%+7oGqtuZpeFLz=kkG`NqT`s@IWDOVN+67fFrq<-CJTS%s3a*>{+#slWxLyfaKA9J5!=JGtf@g9|!>(FSIJ;c2+(q4>}M?BQBoZkL}pR&$aBzxvBIh5*c|G8pYFi~7dl#AghdX2@amnGVU9Bf%VihZBF^erVi8fW_xoYoMV)9bbQcW1Lhx&dM0*l4ZgO49kk*&GcS>0mpoKGr(Ym+d0642WBP@?}l8^r$i(z<v)*kwI@pU=266yipU!qZLe*1o<9u;lcIVUep*&(N2Gv&@<Q)iYR;_K*6=n+PpSkj#CCAWP5xiM4}Ly>{d_{ZL#8eVF~eppwxTEUao-tSHG)k7Bcufv~{V(A}!d<9Hgm3P1eE^7V3lk>RoV|rc}+4`_Ok=%zWKv1FdC-RUMJWW&uyw3+l)>KW@!N>-)te=-I3#QwSOP0@atG_t_9NYz0C)|EsvlABc!{Swu7*SmvF!wdWV{IOymngq@<obVkH3MG!0syM1oTUy+}0zZ=jtn-sYQuYC};8DG>1<1(&FIjnmc3hR0fbEC0cG2Xg!nAM7|khZDOnv>no%$sK&oP-Gh55pvR%-RE;n0kB%bMo31SC0;0W02)&v2s8gBN48y*6ma!A`qQY3`st6(aklE2>=F=RRSJlv+nw#sv&YI^^8!Z`WhGh?7rc&1;@jAoZ>6{Ja^!A6u$5j1g4B1H!%C;d$JakVhZrohqE{kI#ws|e*HsDVq`Gz0<Q=9<B)pt?HiSf?iRCeQmxQZctb>&;UjT9w^7t^sCox%A=ZNfGtyI2OP&kxj|P2FKD01craE9{#uYIXDG!LY|K$FjHcUCP4h1>F&Vvb&EIs**Di#sX$<uq`d>rxhHpwyL`q}GMR~HSF);q3*Dee=wUuBhCh2VZ0XUU1W(?!sWTo}6D1TC`_>Ys5@9img<hWKQIW|utA7>BP_*B0${cU47m{p>PLe7hXD<YLvd;5C1GG4jmyPxWZYEe7=Eft-4b1&R{Hu7RBqaaoHx?#&n>fJX=Zd81Ox^A_B_lrUG88&u==+-%FFUtj`s?Lz%@h`d*ws#wm?$Uu~izYKk%d{Exg>drtni@Koip!P!&Zkr74go=^D&IWUhqd-?J$iBDDJ0o<YFVUu)(_}UjJy;Dzvl0pQ5WfB@P7G}gb>hr8G-~KUPrbCgIqmY;_?bu?C^+<y=b?x{i0W>!aU)fmR&<iAzf`xyz-OWxP#tmTRa3M1H1ywe-7KeiBqU<AsVsiyQ#?)69vnj}leyCSi-}9I=1zXrTiUrCOR>(9H^uljWQR^7$6A8s8QUlgJTH4cPt{A|TrgcAI@@jQzR0w-RlYh}W~{$D@06vz+-fW4X=3A^yq|f!-@b3!(ewOJh`yZFT^>HJ)MJ~s?KS>>C5)V9b9wmF>+of{TSUYQ!~(m%N>fEB^{FA=y1uRY@+2CsWn!&1U6yWbykn}KN(Kod$x<{3IQ#_bwK%8uQa;_8!f%83n4Lx-*+i1~OK~4#g?I|*UEV=Vma_do197h*;Ozdl@$vbh698i}arnAcVS%jexPkJ}yW|XSq%jYp%_30g63v%IsOrsN*Mqx;qUM^Ow-=YL>k9bNdTm~KdEJzx-!LuHxJ0<(#!RU<&RWX%M|W9C$%6QeUd6bX)(~oVepbN{wa$o!2@)&brhmT%o+nB2!pLH^SCYCx8OuisFx^QDX+sp5zD<QOOB-Q54;pHN-pO)rW2yM4FNv5DQT)rh9h?b@xexP?ZGG=TRe5V=MflhB=*(=Xnf&rLEx7F^LLkd+Kx6k~L1Bc^ft@7JvS=x+<6T9)Y!RKFCaV^o$}xH+f(VGv0#9x38cpPMqj`5@UAbvjCZ}_J;TF20Mr46B%i%i#Ax(f`YX&p>(p)2(hrO%hn`CjyXjZto<yKN_QP)^j09La97?sJs+q%{uI(GK!GyqJzu0z4paf#5%t(|icP=JXzCvzKY9Fu|u%feKvtE{l_U8b~xGUAx=e)W->EcdV?OscdR(hUHEc6#+<!gI7<sbXL0cI0?`u}>27gP>~1ccm+$22P{ewE3wUqU7TCe{-%%P3k7y))!_P%5W>KOJ6~tXHDMiV}in>gt=%`hzl5{yd8w-tRW@rg&ZdDT#cZZ7poMY!6hGGw2Cwm=!*wpsToDp;f@C<3(;kkM_<br`XTU))}-Q@9m<`Ka#lRY>iY9{CTt|)T#o5QlY%^@=@Caz-(JP8%%kZov{zXPxjSQirx%ATSg8(BROIew0v+IWp>_dQdKf@fEYgR!$Z}|N-DNh3*6_Q<5ji|`>|UXbi4^#?Rdtq=>>DgWkP-A%GiU`Aya({*PE|cECUz2CU@{7pt$Fiwl+M5;$a~wGuJNX2#^A=**Ax-#O32!LD#mCdoKB!P;tROC8`-krrUxd!aU7kH)bmA3yrrwlsMnBaqNSXgC8Vw#Aw?`Tf=8JENw+mp&mf8)4ffd6$FauI=70RgW#9&lnEb$+EIEsE1yXZuIHgp*BOp^GV!J=-R?_0mTVqg2l>*Igv&_y<aNf`(u}|2i+mTC8?Y>1pFZ-E+Bc1WFOL~I|u<_!Fd2m}T%^G2~>4nvYD>7xfN@NbkfqR1>@Xc##XWPC#n0!plxcq&_Be{NF(lZyn6+B&}NKgL(`d#d3o~ChD_xHuX@bRPXcRL*dTHyRa;&lMDpQscZdk{jOc^F}`Q))AR!Q^UZvI54#?pJtLhodH0-l#bOUTLD?WSSPuXLN8H>IebqrH-?L9z6D^qD>-uZ(LvJEPLW&BBw!q|GJb(;(MI5g`(yv(PqPP!tBIlZ;CQz(`HE22pbpVD5;TjeS^{R*v#HVZEXZbk0h-EMeB7RS+cYMm;A{x89Kgf(5pneiXrF8zT8|#asPQh0&zQFx#|?q?|nz)LQFUE5l`XB(y(4dGTD)O5;Z4QaUiZ$_CedHDr`0Fik%;deV$2ALb#NlYnrAgzC(q`T^XZ+qkEzPDE-cC9;-W0${IkG>diVyIXM>^>^x<v1u4gpf=3{X2Jxq?%aOF0BOQSI8nAo$WF^rEIdWR|519qxaT24Z5jyTXY}hLzwCsozeMgIb=NDhRg6Z`sMmhrJMI`y&yo`_Xk1Rmzt-oUX@zBo6vCp+SG)V<6+r?_V(vq0&78zbw041(%5V=GTl|mT~_$r%-!0FN=fYRWjz1U)gyvFp3!<xDr6VNQnt(}hDGEl&Jrnu7v7+0*#yJUe?#*HeTMoyy!Oa5uavkQ!v9FB!_hBZs`DzFU^4DMiya>Z^D^@{AqiV|MtOY>1FLwcW}^~hOIn!}+j74fdE`u0#^oD~=~MnAqYMsS|#f77G|A%v1pSV^-IwNnZuIcKFXWk<MX0C~N1I}NKycxxMsnB7fkS1(@9un{#vcq717zIv7hL$w!gAyW)XGXC75cszalQ!{idxrQfG2{8Xd+N_BIug6-&rzfyiG(2Nney{@?q<rP+@mphj4F~@(myzbZx@JK8h9QC>v$a{5$8)Kr9kg#8QbvmdHI>@1xS>-Fw`wiQdR^O#%Fl%2$n<K*5-MsjvBLoSrW8~DT?HJB%Z8S&j8bmeEIfL48GJVm2r)`;B5c`i$#7Sw9rg2brWr7U*hCGOc4&Aq$#sudkgCVSr47~SNwF6rYx_(w%KB?7uQw1T+CeXsb6;cZw)v<MD5nDJ&8a4kXsqaywkq%jD$yN?2EcV3zax$jkO(x=iVg~Q$)%bIzOH6NW?qe|up^XEV2L7-N(yonhjiSl@e?}Sg;l)kQG)gM8)un={S|c*fgENG8v)MFtCKA)cdio%2E!c6K+0J-g#4at*y5`VQvKw!HcFDv8?`_Bo(u9j#7r))nyTVz9uD?k0`#@l?}$1Xo-T3u*6(F@PMraB{!EqNH2`ty8|d#QR`x2BJd`dbOAn0{UX`~B#zZ8O#wvrPng;pBR&8@JhiSvHF|~FlHO~te!AT-}A~9d9dS$2D_yroI@$$GWHBxW;p_?TQ{(BOoT>ggh=CjCuM2o-|I||`SEC!lc%&^mTftJSG*9$Z0EwgZZ!t0hKE6q!)CM9ZdHDW39{_Bn|dqhjh>Gf1!%g%s#-$&WE-UpY|RV8Jx$)m7Sn5EY7hmO-W-<!=;+DPOtxn!nr_!Y~vAid$T$}n+ewKBKU9wG-XOe`&FKj4;osXW~zfTcGhrMrt}`O(PPggX#g0OMJVz|Lo6xA>2tMmTytFmR-lUQx5l(3W|db?GF~d<;M@q26b7-cu4d4HV83R1_GCh<J2ShtNl4fxb(Pn=hZGp=mNzlL3KTtDt8<lV&o0M`;i&XMa4FY>c5Zh*ttS6byep0U06J=~c^@EMH=oIasPoM6nA6Qj8KDO_c*pugO+Y4UUuo!-AFR4u+FoafSNM)D&~9;F|t=gdr0JrokeS@j{Qu&qN~Q{7{;3l`}tzUenCWH@a>nvT8*Zz<)!}4`1;udV_9|i?v*;>zL-fP1Xmtu_mPe1?vEaue^0g7)sjHxx%UA0?*h>89Kn~_sodS6Bi!z#8kJL-)w-2`YThm!IyC-lIrN!tf?P<_~Fb~{mQlUplm7F&Gb_C^e*3)BnPNl1C84N!#oI&=GpI4?U&t&$#SKlFE4mQQNClg{3#*0!Th5xhm01;JQ-s2RT|Uuo)_a%Bq^UQTu{Xnnv;|Bd-@!On1q#BN^{GiPjIW_@SV72y3rN8OKnx7gfoxl*y=eZcAW8tzDPUm<~=%ui`wdj8cmL-d#m8KcmoG_X+Y&Thhb7`ZZ+t^aEX_!3v6%N2Me5<&gc6df5^{PXCa%-PF6(DIu_A3n?49>_Uo^1!p9@%@r#2Vi)GbO4o0l9L&+)D;qAcP2tFQM?$;mQ|MvQ8qN#qKut!s}?y1Q?;<g6H1`r-boji)h(~+Fk4M}ovYG^5RRxGcR#8uo7tD=M^-mgW0<-;IFk%?1ztvPX9Mfka6)T^W|rvetw$rC6mOrX~1iaf#Qkb4LYxScc|tv|)oU?<;V{=1bHgorql9E|1Z#)QJI&9RW}YFJ1HiZF~u>fxK_1sp$EcxB3<?@b#xd8jCt-)hvNGoMgMxSa9ngK|CZS{BWVce1vMQ&h%m8<aCT9&*n&ZOLFaHn!%H%OjXEQNa{&aCV6^Qz30s#m1QWf&i}Bg>J1+q8%_1v`&Jwp$2|Nizg^u>Avq6kJEk$9v%55ab9?qm8sRJ|I7iTz;T@?{1_RXgqkq@>u3frWkyb6rc`-TLcsNVd~_wzL2&$-h7P3Am>u;IsrCDrn9fQwS+Nw@sBKP#S<yPTB5PiLxv(V4Td(u2!8_RJd;C#T>yKnCUb__S_^1#Oq{}@an=H_t=XBE(<dG!rw5GOcVv$DktI*6WC5i)?@4NuA|G47D5Ze<0Iv5KOfU39?&%b)}=1s;IpZ}+s=;oVvm&T38N%7IYVfqDI0VC1wuZ}?Q-KIrsaRN$R3JZ#>6|GmO7NUz?-EmS_TM6kLMzXrfE`sQ7SWP=$;n{t93_b^Jo=sHytn^!bl_`M!DiieNrR*c}t>3rjFLHahKZC*~L*pnUwNM7Mr9h?t<vyAB=aA7Qv@XX9n4w1w-nf+p=(J(4liRU|)p)DAU1gs4pWn9wz8BJ@*x#i+04pgGBGD7ZQ1<B_Y{1JS=52{{=cj*^SKw#7Jw!9+DUL7hJn^H#J<`Ux&h&xAEvDng%5nyZQj>-8O(#qsv7#oKFsk6yhqJ<6O(&QU2tfmzB(S)``KfqkQ;-hF>=j}`Nok_3UPW9P>V(rmImBM*D*4IKBcFgeN@Szv)vl*`Nr$D+bEGmt77ve`?ZN|x?5OUbS(hMG%#fhGlGIqYpCi?TRlQt!Q&(+(HV8$d;u;)RK}Jda5#dF9*_jn1WCgVOci-NuaF7PRn3{uE;FK*>R<)t&wY<;KhI4dFMX!`8Qip<!?Z@`si!)3Fee6;ZG3yYJ!lzIE?KS@T!|TuQKD=s_VH3Pb=fC}uN-zKNMEIQl@>(3Fc*mHd2W?NgGFjD&yZ#}WYXa0v9(1&+>`w;QXt(&&--%*<4(QnI`R#f{Do|o!Hze82JY?ylzOmLpa<AJN4?DvQ-$vU|V{I9)cnmV1sAGZFR}HeM0=wa~O{dusRqgWR6dMZ2<QqjZTKns0-yx=+uV*n2um$DB@d_h~cz8k!PAf{XLC@%l8>_Ky)r#u$J@tJ)z{!-sd_p=WOW;`<->!W7dxG8@ww#Bry;1>lENN0mlTt)G>ZUCG!5oFlQ6*EVV$NDgAtXUGh)R$>SC_6Rv2lTP$&3QKzjq_Rvzv7!)1$OXFrt*stwZS~JA^X@sp6PAd~3EVYu_e}M$X(n`STe%Is^-C7?5SE;mNIVaH^`!%Ye})v)j!Rq|Vig*OU)tGG*+rqySD%)B+t@K6>_8zAJ#9O*%BNtz(8r@d@vSh~HfHHuSZ9A{s}%l}h$K%R6stU_V^`r*0}_sRy6npprc7{yziq6NH6a_=mB2Og$bUvE)or)*%3XZ)wO@m5QJ&4`a)O5iuzWKi}#-Mnsi7k0Eeo8e)!?7Ll$48wsy08FfaRmHi6+AI$s0l(y(J?Gy%<^JrMVLN{+VrCdt-HlnS)AyilwaUqo--sDkiT~BmhyLt?OcI3-M)JO__S_F2<VJL%K$A_xo)1d0Bg6X&fEGgboZp1tg+YPC09VrNh<jmTVKkMmvP(nh98HX<dk;1nakRZFh7B1=DD=7<)D(@G>XuwUc`no|!ibISY8^6LeP0pKYBpFnCMF+83(h!qN${?0BKI@<?uM~d!`%P?wc`Y;UZAO(ye!s7rJ<QSC6h!h^_T5I}z-+PfmmJl_%3{~zMr5FIYMVIvqBG2p|5-f7`LKq}7Vw1Inv-eYQc7@)zHHuYq0?%?rrC(++~YrWgrC=xb3Rj;?vB4iNLYv-?<)XI{s}9zPOT#V&6>BfaEh8R*X)?(gAZ!K#SlyPpg1Bu-67^GFNqGEEuxlP3Z?R34l)!V3&O_`402+Ll;VX+=YFh}a6<<`=Yo&V5s!6kX;guPYcgVGL(8N_l5E<^QZlOmVdVj1smLfdf^zy}$-dLyW{TaJ%YXl|rQfD9e%=vD{et*=DS@Qq1d4$=+yIi5WJ?tr@KQWNg_wJ+&a2)w8>Px*Sy!ktr)G!_2}g7gkn2J+GSvy0L5+yka!8vlbbD&W9B<Km(LIW^_^&#-a%i@xM9(~ok4iZ0*s!pyW9p8C8=D|SegYY_ynR5SJ-6zjH3!(;lVUR*(_rR*d3O}}{acfA3Rb>Z%}CakW$Fg}zN&Xve0|hzwZpq^fC!zfd_2&*3lunV({$5iKDnhL!J{eth&q_iMtM|MTd8x`BDS!5&cm=G?4yP={qGDJGJdcxyv*w1d6=a$Yb=V)l<mDxBY@2sZcs%z>-(Zag*evg04l>iM)yTdcgz|Kh#q!HgL#C-OIp@NZ%a!~x0R2VL>PuVRMNj1mCWf1M)0~#&UY{2XgotTDd?2t-PeX7+lm=qNueJVx2Iw(Y$ZII!K1w^EBh@=5YqM}pJ9))!Cjv{Y}(aw1L#gd$SNqg4pe~qSn9E=Kr;{uwmf90lI@68^T1uh`gN=|oz!yib$-z)m4}e;zOwyTGjvprW9U_a_<-25J7?3pE?fXem>3>kR-jP7j=VQc7)Sx2&O#ZWp~lTh+#pL<39O5!Czt)a(p81ujcc*QI-0H<_%LjwNgE<zg1wh_6O&Y+Pygk)^zG`(_wceP<LHZ$8`#B{S2C)d6*mee`;wu^O7l^6L*BL08BYKi5|Q(sSG{yPNSHTi10nhY1=d(*VI6nPGUyUvv#;DC#X$$NC8`ar#GW(CRbo^e<L$8MdIB;c^odFWP_E1vNJC4{d0de>pHW_pB{3q-7Mc>3P~QP#B-6VN{fCcLT^*2K2_+Yk$<Q&HE08;sXC^JS5cH{Z{iFIl;jXY=y}B%3Av|VE#ZCjhx?Gp5WMBh|wQ2L+_~~Z33(?u8nmD72mju5akTg9LUTPt&C&X<tqC_M8SlVaN^#}cE4Rufh%4o6oq%EDp@5h=B)vhOQyUq6+RX-vyxZ&8bt*vb!SuxEjG5W=?^l*N=dJ#_*l4@EeR%BZr3mL{AvB7bpxmjgD@dj=S)f>k;cnO!}7_0|LLezvgb++vEnnx-idDiP{8j;?ig4ZbV<^!wTmNEkyV@VTQ9f&v*`4g^s#{fsURiy^XOUOrez(z-(@DRG&mGoXXF0Yv}<SDoMnaZj)0|Xv_;1AooKrypC@afx#5;OhsV+BS3!dZEChdk8c#ALGsl2me!deTJ@D3ha2G(eAYKKr&kcX_Br*Q%~p=a~;9mZY7e&0007mvHickC(46`<565y5vQ|9LM=;UTK-Hip?q+lBwvZL>t5V1QABD{^HfG8+Nq}RkAv^D!Ptdr(!4&31yM8ahahUxEU7vMRIv{8!2v{<Qm#@Rm5D_R8iijb;`4(|1co;p5nhO0Rfj3?~Ujv8c4+4!vj?HSKJPqOf#;S8+SW{P_LU^Lu4$ofz_&t7LvE~Pow1<-yJf~TJmLBzB87C;3D`|H;br~XDp&xcS}c2FD-i18dD2oGuVk#;A*uf2d4J8G%uegkI&Bb&bNTVQPi~}Jj4hdN3n_KG3M+V{6qq~V}U`+kX~iyh_)-@Im5)~sLuV3u_i#Hx3!+5mO`+oh?zZa>>hc+y+LxVl?=?wI>_e4DS@1_h8mRxyEmUF)5L)wE5%bRE#qz4VP$-nLaX+}*wnP>o@nqGZs6#QOF<n^y*3_Rl!z0xJ2Uwho;<q1(@Ui|F9Q~)+<BL#tmL(?Xu`>5U<gK7>~!W)0wl}Aby4&ZlVt#!&w<xmoL!a~*z|D=(tr!4)t<~m!U69F#j3rBpzDVA+>~BQCh^hf+-|C+i?q`>XPSGUzZ7cV=a=9%+$0MuCT{HhAv6<>wK^4Kx`J$Ag&aczO_wzjX1`M_wp+=9v3Yd%mj!vh^{O{QiBfnVeS)jMZt2tsrG@jyB%3%}Eio^2G2m%<>O2h*>yUSpXBS0O%O{iL6xn!e(`+(7+K4Js;Od?+>1C+X_lZ7uAQ9PXd(-X864qzeUxnT<@a~TeWk?eyt51a`T(SZfjCjz)c+z%@JFXu4kZxAH9wK+RDP!t(?uKG+%C9SvaTxRKXqaY}^e7Cg#~p6usUt&-G34=z1h>s^w%$I_hsu7lxAc@2>sha#hkMbHCQ$|gZ<yB;M~po8t6-~Jdd3_h+LnaTsK$<^X((7-YdT#~C7j3$XAoAOv*Z}vb>b4Dj;4KuljgUcx(~Vye4#~O$0e6psz>YLhK5J0onQ0jij@D?l=)-YAVu#WQC4>Pl&EKlNH&?bi*FueavB(C?6Od{&eP=*Lz93{IvzPK@rXol`HuRcr*DdCQWczJScVJp+WK=y0u5J@%AMn2yq?*!)W;2U{NfkacTCGku44W4kfH`g1XqyQVY>(@vT_|B=^5O6V-!2GjlV%al`clES7yz2zVc~^1m@hgPaMBGE?*UKj8-eiP;dMt-+to)X!?xe+4y7+V3H7LiPC>#ax{YDmGj&n45yDYL;sdFh@;nae{{6Yr064JvA$K8W!xAoQm@bNT4j^bO9aW`@v>{GV7_vQQj!tHJAlEA{r2qHZTXaJm97C{UiOk_1jiwnOSN+c1=aPs8c=}>Ep&<i(j|-_ys+o4O?3N}$xftd!&83Ws=d-(w_gLDGG%By-6jxsQGXe3pkqRLt3S{2VDK?b6QE^0yWSH38Ax`WcNsBM`+13r)H@7GGr1_lG1UY*RMVGf+ioW3g&edYatcP<iwOjZrnV9QuPRqYx4=)<bIrR>E@`QKonkEVskRk;Vj3$j*dL6~fLK-$Rbz@&hU~h}#T02`p)TvXpYRqDf`-&rg)89X<5zyVE9greO>@G-clNegUuHp{E<@T#XlfE+BNLi5dBKkfubD{ur9Qvuo~-n{8GTwcYUgC5ig`H`QYv+0+Qd4Tcl$ko`SEY7L+9iy-OlJ_-{RCN(+eIt^a2-Of;7ZAfc3D=P6^8KDL>~6{+ljb&&1m;wMV*6sOo&FvoC!B&xse`w6>f(hg|PmQStXI+jze3VbZX9`29nP<yG9eO#?QBKL@EeDkA8pc{0**t*Gw-ShwAU*jwx$=(V_Oz+5TFwQet;Zyy%MXCXGpuMF1GHu<NF0yx7No<ZyDW)7cy{*KfCnE=_<oP5*8Hf~y#cC#ZPeeu7S1==+*4+e+Dk@KFlLc<-1$c^d(puPmcH0peu$MEIm3zx<nDLMj)At~${4j@PO0_Sv)CR_uwsf@=E1iGfq!^GC(O9VPO*r|mPS;0ZyL70-b!Y4GnbowTUAcIh#v-$~G-<XglGq#$Li}Z>TOwrg8UY4YW!X88d>bYAlZi+QCz<aVT6n<QgCvvZ~jKLE&-sQWw6_pZLkL`V(OUx4JrL;)sp^_^Hw}}K^JDw{JEq>}<X>hSht}88kaVj>=P$e<~a(9lNvyP`_s6#Wxidck2V})^E3M-cEm;kkgN0siS)$xY9T5eZdJQ-qDB~tJbcYKdbB2LQJ&~laE&h+q1F}6(k>-3k8j6Wxq^&yqrWxUOJcwQ%j##$EsJ<~vW0VJQ7>C{{g<2L|lwdJWOuURjL97i!skKVkA?`i%^_KeGXcVF=~+ua>CK^6By-KcC|@S4}B`z`}3BHFh_?*ZT++p(#*L`tDW`FQ9$RmCZ+pO&22O;8w+q!VRg#+WHkV>p-LI;6k-@#9bL|MC6n`I?GjhRQ^WEdaV@^Lg?ua1Qmz%q9+GDskINCvaL~vN8cxJ?)E-aNb$!rXlLna(%)b!+lE4?wUe4MaW#2Ht0$<Uu`T)5?(fWxU2R?ZLa3w0!;$(FJLd2l$V6(f13X1*6N@f<7p}M%Qwv!;1TcXN~Y^j$jCap9>3BM3;yYhkq8#1MOK|fXqyOjIa1YvgQU6)D*fCxe-b{47npiR6!;0G>OLpokn^wp9E_|87e1n7Fish;Z(ANfD?JKdbBsI8a%7eZ69#mB_#l8bxO#@-b4*^XyR`lUBkGdZWi|g+_c;c5r7Nv3D&=~4I+PlNE0A(}+<N#nIjP&L5v{WXd;apUUn=gGuLK)PIMs}8uFX>RrNWhm6tvTKJ}zD?QInqi!(<N1`)>{(Jujd0<z?UXQ@bIXff*Bjxc)KxD0>qUs0cs)ZB2DljV_8&`?~`}tk=k~vhNwNU8CaNa>|~^-R@&1y>nSHv|m<GUJp+GlILEIx>e!bu_(fgHo*8h@~OOL<ft-R;X)M+P{8uB%y>uzEBf$>;9rUXIn}zZEi<QmLxh5=u*z2JN(ISk0}~-l`bYhRrr)f!oN_7W+{7VcrGW6l4i<Tw1^(&vGL{qR<rp+Q=cdjKaasZKSO=itHff8y^s$x(xb{Q-P4BxVJ;Z9_bD^J|Vcl%gT$kVV2Wx^eiBe!C6qFkiwbJtdeEu5FJeWuiq#zJ;=hH}^C`F$NQ;Mm%EYqjjGUYxMv3vkd^mw%Eb27=;=84RQ*Pq{gcnyC%UFk2+Gu79_Pp`j_R6*3AuMGVx&#LFgv~r314cPoHv(538*qGtv#QhUYG3ze-*Zi7FF(9gdxjw~)m(xP<12W}C)#0CQ%0cMAm<fz?)+cy@F#Y9bdR~$|{bSDsZYsGDJ|YFG9a}kV2ItKGH#l>8Z=hnmciRQ?^3rnB=f54B^U|uHeDh!DIX`{e)2B~jPa7%PH}vrG4Lk6yy9hSk{*wv>=nb8J@>5IW{oOA={`~ICJiZ<$b}!do|Ni&G;a9H*>`Geu{83496j0p0{57LrT>kJhlmsQD-*sY*efpCRe<&tc+O`@#MLyu=HWSZ>1u$>_R8*NIxs3t7?1Pu{p0+ETPuj3Vmh;6&aG@8UJ}vpp;_av*J*1MIaVddsqq>0FLNV7xhz;h}TD2aLkSxhuhZwB;(&K8gCN}<&(5E7Ac=kc&{BzDg&jbk7QAy*{VJ-h2CUt3b`^9PA6{eZJZ$Lnq|Mj}wjn=%2hOz9631@i4i8tuHWWM!AtC6CKIZyy9?lPg|g?60;^9cnFGWyM~HleH;WfdE6Sxy<1@F=uUl&qiQ4O0;5DBakpolmLBA*vtf4{=p061u1#@cP0NfaO)OHF`)Bmz@Up5mcWYpfTmjqCg_vN1oKL`)muzbWASNbJTdi{ClWzR_9~xGt69`r#IfC5_26I?XrisH%8ivvGRzAT9(t>fACY*8H;4k{3VA{z3o3&YzroeD~WP3JVmduc=fVG+mM4Tt4Fc#lb61wL`UOne}dB*Vsm=EHvjHyc1SlMOdK1nwOmO$KRBDCAtN1Zht<bgNBXi|WR?MO%TK<n>6RW<#sk>zfhjWR%?PaF#+El~;&`-zsgfYyBQ89+UfYWrgDKkSFB5tOTS5_q4+JQ<)>)g^2F!8FK!j|MuY^bxLX+JJYN9Pxd@n2^J`j|8@7T)~(EsXpb<IKszlXLil~|+&dzphYb*RZ&Si(Ym&|kd^F4L5%8FC-`Zi|_(`)r`K%&@8>(%3BE341{u`R2#1*=T*gxCA|$wPXq*BVVBU67)VBqK2(NXy<<wSNQ`G(JqUK#skZ|)3)~fA|3}F{e-YnRG7|)*rf=9MPawkP5CSG^X+#7+Gdj?*Wk4eqBi4;I$>PKRVjycPeWl{&tYyfwkyV4cMh{!(G}7*HCl7B8=86Ztb>y<A>d({B#&8ppc7M%?_f?|yW;B60c;Gi94%H3Xk#S8)z!M4szd~$Q;H$UM=rX##xViF0J2KJgKXAaKU6hDE~TCks#IU&!k^tYoVMV2IFD0&WuNB`ypF;bo`S%X@#6+&pL|c&f>KNYp89YW2SUf{<lV1-s7Z_r243LxKz|%kPriMlQqkRF_D!l4S_*H7=rVjHuIDz28V*(OfGxy&a9~DyYHG=I0shgTFUp4&2Fp|jtjxF~h9czw(e|I*-_wREN7kVrN7#8VA(EvhpHamk;yHPGFPx7fzTPG|W?Vmez3S?sVbXfXl`zG9BKNDTlB*EhZ{sXEQFposdXWo5x0|44wnF_gE~-Ox3fvH%Y|!kI=NaShwd&fUz3#56Xs(}KripKt1D9N^nijm~PcKHEx&EmhExE;jzC4gqkFh{eg4i{%Ga@c)QOCU*BLwj1z&~$PYI)v*yO$E?%5sBh+@70lne+=xfUaGrpAM1ts#6uq`576A((#v}Pm~YJds^KY=w?wD^c~cGNWyKCp`B1MGT7N*u5lFTss-8iws~iSj`StklyjQQhN1_np=eejp&r85U&V=`t)Whw8HYv<J?N>Iwl}9;9veRsi30_PKJq*i@dr`eEjDhXYSW5NlJ%GBwix(KbOWj*4!vq>HlK$6o35MXRF8y2j5d|U?|h1<Y1)HhXk{{2dVeu-Dc0P{&w5Kcmt!f`S@NbB|Ay?)N#s~d&^%)srGe*V@8_v{DVz(Y3q)tTZQU1{wzkSwN6U=$SLdCww3l0L#XL=H+>`e+ulL*cO*?v?9}3Zzv%1T}$CY|)^R~Ul->-y`vurL8e|jChEO(2Dc!5}8*H>w(2&FzX#9P<5RbQS&<F!nz)uzkRt&Mj~)l<nJVI*0K1_6hkV7(US^j^xRJ5%^=@E)_%2qc?G5`QV~W2_KQ;an@%V(UGsyp-$!=3^MAnpQB+gWC9rebF0$aho`xU8}i39(UYQc`#n`iZ>FQhtc*CsC|j%%c5BIX0YqZUBgv#mCxIYOV@P;j%mF%FW|gxO45Ot7H(W>TybNjWE^KL<@=+%tfYuR{6?>a+)Q)`Sv)_hV9;9UNW+wgm2=a-UjyNjw0U7|vDzz1{h^HIBPE&cq>i*98cpA(=9ndtu)+r|wm~;#x!bW+j?|Y#%#kP}=G_j?1jTHKIm))accHVqwelqVYkG8MM%7G^d7GBt_7XFY1vsF(`>~)o!U)1n+Gm-z6xQ*sqGz^<PEV6ni%;bky`n*cNNCBYHg}D-a=OvHyRok2v@6rqIpS~&T~TYYz@Fvsoq&+0#IRX|*?(#Fk<HBBRq{=;IAt^|eBN?%skO*#EGqyj*?)}6WZ!LFYgiq7{dHObChpgvgzET4Xf4;yISEL?M6Q$h4>pcTL5yW#s?}#!Sokh?T0t3c%y_^0NKKY|SP>@GUJdC607g6AdokfTTCY^`v2=rSJigc`iTOd`wd2Inl~n_$QEl4%)D4kzu^@msSEaUflYr|>H4SCBm1d>^!{Uc+T6wvXe=(8+Kv^-!Ptdgk(`?V@uvV5O>L;LcCH$w7?Xu6+1-z#~)dg_<DuYl}OfV!nx31KL?GmWWUcVv|69=6m9A?>Ex1;;(3S8A7$BD6P?xo!nMxf1Ss?=@w>9?D)I*>c~)tFy5m;bsB1#vbp!)QWNe`W>FXS3EL`~bbh#wvIsyHspDU^o;{SR66S1&}AEwU?|;Tf!qFKlmzz{+^)hJGuz{(J(eEk)Fa9w1sZ?&O&F&tn4o31+Bx{%RY^_#WtYyO5R%TMBVIl*Y|_B2766~ge2&dx3ipOxbz>T!x}5DGZsp`NwYb$i=Dag78D<*cJ5rLQ<P^7j`GP^_P6%GMlSiME2K84x#S1dxX77_D-eZi!x>0hJ>8Nbx!L_mw`Z;xy1G9hr3W;>%|bPAZQxBZGEjuQubrGXwa^wNvFvAX>N4>bpQn2}*zwmf9&ChD+6rXW2&;`GtioE6{&MasHeB3q1EFIMm7J~c_F(ccx#9Bn8586Bc}X8y_*U?Ak#;=&2k3XPOLz)3S{>CFQ^3cMzK85|2xx)x2O(&pLez{0Aq13%5q3Bw2lE$9u6EX{Z#?XNg=ckGUXmw`qFQ*R31sUQ1}<lGa2o36J=C8ZX9YcY?D<5SME0||UddSnj0<#}2KoK#QhJE*anfpu8kR)s3e#iEPF(h;DCab7FhtFzaY2sK0!b$|7%h*@>|NB>8(;)OLbfm3nFBakJsN{rmJGx)ojAU1(EmgHe<5qgzT8}wZvS~e0ul4<r1dpw;xd5Ibod_e>5V)G>s2I^9V<dn$6*y$-x{6)S}ETN&4H!`u=7K)cQRr1hfDdnRoS1#cc>J(D`PZpbWc=Nq~Gn#V|52gSp%q2-AyNXq!RqE=!lY~NWmizMuYfM7FI}F%#jYj9-RiM-jkJt7z!12!q5Q6HL4%4${?PH4SPi;mOW*n1hV*dimpK-5E4%8$C_OW71e@T4az5CHp;e#zy691yhA%D$3EBUaRhru?P9fFDJ?_yTMVx&fD+d>h+LwP{abdltZX6zr%Ty=N+ge#U5gp=TDvQ*W$JQFK(j2jc6wgRKmqGI;_ek-T#>mamz|lVZcBD?C~nAe8Z}t*Pb)rHV8rBbETl86-IyE8*$~0t4rb>SYjm*FXS+3_gqQhpcT^sb-X~~14iX*>n?k&6t6n%%Y^IC@kSLuJ5j5o^o@XviWQ|r4u+)i`>QR~@!IGS_QW)U~t{LDfT)Lfxbr`(04MxoFCbg><FK5`?86mt8;3{7|OVgg(i?@&|h9wz)?od3QKK`j0I+ozUlc}zk{~>L6#DLdht>V)Ytt*;{u|7G-wWN$_b9#nbIzTY(|K&2$G=v*YH1o%rElT*umW+hV))vh7N>e!L0&*IJBxncMb6if`SOD}?uVb`fFDgG1iX+pj9gC2t#l#K+>_t*c`F9m?FfJQfx-v?+X}j&{*=6wEI3UC<sq>b_mSCK{LhY!ZpEJ#X8Fht-0n?TPPkOlSy9!eEc(}BongU1Key^T<d^1_AuQw1T+CeXsNMB>@wxOpI{idSj&8a4kC}7UV0TAhpN^}RJ0dO71?}%f}4dqvEAB$he2D-L%yBbwtM<}Vi5=DSDg%BNtblj`)6IO2a@crOXg7tQ_EHfh;yfpLA!On|1y+95#29yAS=XJ}Layr-G1A}3HU?3SS98Z2LDLQ=(J5oO_t&NhT`bJfdzUP9p4QboY>#3^jng@zK0D(53Pa^|n=2I<Ic${rhbf2UBm<?#k0jvR)Q<pw}H?e|Pnf{?PCt2cXB=@TDRj>gfIkxC@PHl=6MyKa6H3>4NwjzQ;G6qI{D)g$ulzpwbmYsy-7iiGQ%j33`KE3USZk9AH=*fSg1xtJ45hu+LY@5P}tO1corJDK8u&?!?1PI8NJEC@$X)C;LNgC6<q-rvq7K<YmDeu4T=(0zIrJQ(AEkf+vn0JJfUE+P%NnKS^VwyY(JB3-&9e?QfS_=iFUXpF3_?KKVQxE)#1zeEcaLHnrII}96+k+1=g%{>roL~jq;O>z5F;4<mdNWcYylA5zjhs!m1EB>lp2gVgd`5PQ{}`%=qvrzyM@s1xwU!JGo3~k)D*esJ0K^mOG)Ct=rH9i%;XFa!jh8o?1J7~@eMElfyVNH6@>v?RCQ~&T5XiL(N(VG)CgXQJ3BYpp$72b~$V@j|3FuHT-0%csggl;CEo`!UiDl+g|4p_IQYesOl;CKp9B6t?wvuXaq!hRptblhgT=I%5)c1ilMK62xGXr8cI2JKrk;r(V$MGku1u#F9KwM?hkD}K!^YU$_n~AJikp=J{reQfTxKd;G7b!?%XryHHAT;?P*fg4y0u-zRAina}Az>(KT&Jtn@?2-UrnKxyD*MdjjcQ5c*k6(8CvG#p4FQ$=S0;0VFXJvB)zPn6Z9n|*!<otYmATwO=Th*V>80#>6TdC-1E>=MjoSeCJm`|<+3!>Bm)(iUa;2i@EqFsw*kiW*DOI?^38W5!j4;Ubzhm@O8q@Ti7voa&DW6AN(90BRl#}y&`W%Irgq2uIbIYPnaI53+oj6gt(UrD3>5>MrIkviyiPdHNf#^hvfzv+UqeHl;t!}8^lw}>m1-Hc;IJip#YRWkblTzEOK^%rlT;f44m^=f?A1rWcI-l=<{2@PEorP?+L0J(w>t#gSZ2BOi4Y0qu2_KK3$1e_gES6PAQ<ynrcn+ryZwKzi-2Vlx{`bGV{z~mf9v)3GyQe1qh^D_sV*~KOtCdI5csi2Px*<spP7N)E&Wh!A636eQaDtROxhSxF7^EmN*($GTCvK|<KX*)UmFVSE+TuBR0%bD^bo^ZTC)hS}4=Dn-$EKqKsF)h;<Xg;tx6*<T5r>k4u{_<fP}sFO7P4Kl;{bvp45N`s`KGM_#}5_;CNk)I(*{l+Dw^iE8nx)zClnGcbbR`tT<N=(Mf2jFtgYe{l`-1}g^rGy9fW1pV7ENB=8_91m@$z&G4rm7;_MR7&O+L#ij6V#1p!>MKiyiNL{(rSb)5uhL#_Rc7Ee&R(tY1C^``w2JUa4A;-&%T-Kqb~8>GN-ohSSl8J&chF#YSO2{6q@PGP20c~e|~y_y9}vmG2irlA8VG-gMAL~8whCZ@pBOjayyHfpF-VOF%xt;m{}UoOmw@}}&3Yw+Io`5u4N)cPYCi`OniJ3cBz1nD48$R-Q4=Q-W<1bHOMJFTg0npmXK{3_Hmn_j}@%y(V@nG%iX$J2@%Mr>OI^e9Ksit^^7<n!jun~X<3|4%cS&NuOnjT?}Y<)h=n^b58EUZP!L9ZBK4O^ew21gyFg92AEunzc~%L>JS#<D{^56Vg$Pgm{&~1X1X)nt8s$v-`9ed=A+B8(`L2=)?LdQve-VCaB6w*?Ht!zi-cx<o0lX22Dza(ov{tp(SWbgiL|UeKPOQA=69fUXE`tLzNsHa?6=YO5d!L^RY(Oc&obIW}aK1-_HZS7t*KL-=)0)D`^)ZF%-sJ_Gut&z{?}%ZHbHLr-hVn;Ag@;q%-C(j+5>@A*6yn()hW~0D^=rru@gsbq2aplZ)|fDolW}qCc51t>D#%v&CIaS(p(EL1UXFwzyLJsoZB%!Vbsm6~aMDfugNyMSL9UMASl=#9rts`N>cvpO`vIaHDqDt_ylepQX=#r1C-*Kabn<!UKowsP3Ry_aIc#kYK%%+E};GBUO=AJzjaUS8aec2t}jf8cbI~Oi5i5;YEAdu@xg^1+@8h-`=czkjB24nuAy1lrvMdwW0O3ywA~wbCga+50xoihk}f$V`rv6@cgm8KjT{<VnBA8iCBOL*x}PB|MnVx{o(cJcOPCg60r%6r}N)_Nw=4Oc_NF>e|aseQcPsbCxo`PU0JZ|#a;i9%ryaXCJ#E=koG5obhHQk>F-3LKL>qm=KXd(5*8@Kuv?UDW**jb(&JbUA^F+u9)MkCh8v`9)3LS$SUd)q`_!>O39JU<RM*|`@21mi39@!Mc8W;_#P^ND8m$j@bn_6)&)3432jPOQ;y92IH9b6`1^*T$_n>EV#f{Ziw`xUodZzmBA>d@npg<wJlO_3#0$^9i{XIeN4O<Gt*KMf)K9;O0q*y7E9`$Gzu49fm=BNrPRX}HLs1UXw`b8yJpDR;WRNT0@x@1*>-OngiZwmVXp60B-nI5iHx)LRbZXJRs*)yDXNcGFqaa^-^S^Iurq;%#o%Ae0r<sk@a!{{v2AW!azgHwxbUJs0fnca7uymhXHyrvj26Fp<cCxv}-dKc*L@-er^^6dfCanhlIZ5?w)idcAeMhb5E9*VwFP{i=4hf~QWXn6~64K#?03DwPuEG^;_KvWW&-T!C6f`Uwu3kWeTkg4t?1e=^m%K8n!?=3~zs_qdK`C%NJFd`;w;b&mI$A~zS=U4>JOhX#dQZ~}nV<QEYg{IDEvtnVPn}j)Om_iwy7NEkwa`p}De&}Y>rZ7xNEk`uTH)Id%k}#we#9Ky+jqr(zY**a@kd=JVi5j(`Po}`0I}CS_>-bRBj~djFRlpq=lqDs9%BYwJV!I*jt|NuzkT_afKxjR65K3bx@#*kIAX4}iZxUqJ*HR|kdnKLXQ62w+v<<lFRhKyEV{z!TW8+syr^%F4?I(k}vFIRHOB!NwNnyki+Gk*4LPOYQ^n~R1PvsTIqX@r+j_|%^=3afuedP>e4&0_plgIJzwl@dPjHL?YXhBvsjh0*@1C3MLMCccNX@)4#;xW#LKIF`RC*0QjRr^L)g1z+R5ZD&_ycRs2jd;#I{!>SedQFk(Gdb$+I8KC?g%tC?0_5bMutMY3I<nNPr92DEs5NxWBw9ZBph8^?)pQ4pBOTNoVy-=tsMFcfZrP<!qN3zrMFILCOb@|dCq_*v?s(A?kTn->GXaQV@bNivvaVT<DztE=NUXPLS?5UlPCMyJW)&c{JYXypE9FK|{(}rOaJuVE2|jcA??1Lw<rH$j`!T7D5q~cwu$7!ZF;IsaK=Pez0c8WGibtrBn2%L{)mdkwU71+y3iayLqS2xEi2em~U62hyV|#UQW=JMt%^cEB5ZyCdaq?TVgmh0RtyHWIv>f?u%H}h}<)c!0J2w0_>yW*pH^(MOajQV0EiWZd$IpGmXh{RM9Ho#AhdP*3VcxO@e*f0wxPp~$7E6+~WjW9RbF%8y7GEFrhV2l&8`wf;D<2Q^N(1$i+~Hk~lo`t+{zy}&617aBjq<2&yiz-{#hV$w{vsNrhBN)|3@|c&urIvKm*RPt1T^bpio}=gy}%>@*&5bWMeXhTf=7k$)@nH_qd`WyN6x0qIvI#~cS$gMgd|M*=tVP4OZ&H#rk9i<h74cQzZ%u?>8e=pa!yXCFTra(aWxt4ltkVatRUNpxpYbOAr-f$3NdUYJek3xy(=sGElUv6ekh;7kF&vDpPX!Z>vFg1PD02EE4esTKml3mv8tLhP&Kv;Z>a3<h_3X&UBlXetTmmKc=2_95l@wekZ%>U{aACKRQ71-Rf70{c*r|v)4W_<07#fZA756We!q?uIZhZzU7${K8DP1_%}T5*OTG@QNvNmo{k+muh2M?q2gMqut{eC;?D|PNFkyndmv<A>aG+2B<+=3j>S_w{YAI_05S2Kvi!ZNaRM0DK6wW0kLy-mOqinXkYXLN#05T*Z=RGfmX%EP^Ktk8&?4&J>=noX0W0{|I+(OH^Ohneca*r0rCCsL*Hu@5~-YCn7k$8-^!vgRL4v7FNDpNpNHe)yrEn4THN9N>489kQli8y{})>Hz92aKLfFFy1iK327UKn5n%WlRo4$2hM*3sD}Rv>rnMs#1i2D*uG_!ny_Pa(;yfnkg(h5&-J{U9OUW4Jg*8&6MM(o8^{7XPfHuj4oahAA4BS^h|iEMZKPYxXq;!t^8w|p+)o`^w%|1O%1f8#ru;sdroHnR+XssU2z+6zSpQC6G6%ir;%-KZ3EGaY2t|iGJd6p^V?Odc&gA_(@L_U>H2WVFhq$Bn;Y%bD*K5ya9d#CIM%^Sxa7}ZJxKbZrrN2qWvACX(jmzcV^>v)bR8AEQ;F9gSmn078rT?1Cei9x#gPcGa3wy5Ny@D%RajmOq31^f=Y#0puB14_p?gi9Ay2v0&s5gU8Q}Q%1Ao}w1&W#FfluE?D4FT5A1grn7h21+JLI9}C??z`kff69)swE1K%pLO{sFqI^VzrU#>+!B`dxKNJI{O=_ayB>ZI-i1Nrm$Zd`NwL;km@%(B(H0ayiad^J2_=RcuztkW5WUB^w#uCx|eLB^s}^-LT(fsFKy|RZ*7odK^OyNobpt4c83q!p*P%F%s;n+h1|hCn?Wj=`!Zhs)`jyEnl7`Lx=&n_Y@>%2?)5Pc>6?03qd009v+|y#Nu|~e4BC2-niQtgnHfV8X{wv4XjpG)R?@Te;O^{`0kK-){-y7@}0391Q+JF8eT*xJtG>`8elqlereI8*3w$wqh-xXi!yG3;ML+Om<s9AhJBt+K06ye-xLa2Q5TJHLn8<sMJt*Io3oGb6A3hrg$gOHdX>E-dbNl%4im(qYWz2vn}Ctt)*6*ss>Py4W;V*Po8<*J6v?$#vSKf5Gn*5q#CFQMZc3``t_+_{UkAdj6k)OSmA7eImhoW<zuFI@RnszjqUU4ynxiu=g?T(h-FSFWYEIM>&7^2}I_W}DFO_n=3}Kj>=v_LwlGnbXohX--A*dla931#vgbk2#3l~b!0!<E;rhMSN7pI#g4>k$iLOtNhX*D@BC38T{LBVV9A?UiHojawMk_m-$`oEi!?jkewJ*DRM?k|Nh`S~TdZ9B;Vi@6=UkO&h+!?8}0nXVukdm+crK<j4BU)t~YicMRxrfeRa{bfPkZ@n;%fTR>bNT1+p3tT#NLiOSNG07&*R!dA2U6^<puR2ddBtPUG<#}2WY4yqEICVH4>@-`|k2dJa<h{CQOnMpWe10Ng9(YFf+TL_~yM#a6^;e<847~fJ!z$98%IZ^LA(*U21|uHyFrIGS;*P7wKBOnsE}6(3Zfc~u{lB5!n^N!=QTRp!7S=gU7-UDo5VRzHVc1yioCnM8=O4g7m(UX<DS1>TL8tRuz_$<d`Lo~bEtRLm{?P03;a&`=Nz{VSA!cyJAt}%DE4T}no-qfZwk5eXs{CUqEeaypn)Y5)pC?k$8AjHpNjdI*oj8YRwrP9iq~ETmIfQN(U;fcom&wJS>d}9=@!`>G=j*(mBc&WR`jE(N$b?LaK1!m%?TnQA$B3Mk`P}$MN+z1g*lU;dvvr;>*F&1bmD2sm>EB0mhRb)<_X2%WR6wiXs>2d#m_FB^LsEIT<W=sX2h)PgVx~TBAUYVoxV~dru6h+4tcMhwFao=R9uV6_Kt7g>21)<q-W#J3m2H9!;;eKrN^v#kkj8Hz-w`yT0`J1Nm>j=SE?*U4lvcCKQ1|{N-GAfaclzw&V8CQ=VA2xjvC@BIaz=uim-E~pYNwAh10R<qkfWyyaC8LQqH?9Vr4ax2t-4&}hH24}eID8>n~z>PNb8SRgHw6-l|!16Mk?MJ4E^jkmd|e2r(_Ft%^UM-oIE=?JjxutojZ%OG+zXgmH=i2TDQ<#0uY+8!|(#9yEX*wSEgx^@)E}qeB=8{r{I1K*vpjE@ieGF<VIa~xQ&pB5w89`$AiHnHLZ}A5%GFY08}s8#owjwP^s%BvQqDsB#rT+V#pLA=uk~}s%^V5o>!dEhRC@hZAU5)QkptZ0RF068C@m<S<f{GKe?o()OU)~$fw#?<d|vn!0HKLd<ICfia;Dw*D_S*eHN)mC<_H-*X)Hiw-7v~zA9WXDjxy!6Jx=%^7y2a4gzOytMz3v59l(aO_8R)683GOX_OcIm;haodA#YKtn|AX@mn>W=d38&Ur`W+Ds`6H3_zHP`~8ji@o$S^=PWYan(5@@717@+lcA82GC~2vrXYiI4t_msvvY&elgdy2g8!yl0$}R(mX;-5IaGGP)TNj{fag$*?_OKap2M|wuG09sm~BPh_%UfdJ^cQmL{KYk=B5K3!mfi59+gORv`QIYx<*&^Ag$Z(LPRn45A<5xHGr=a_FA_u(f3aa<FhcF<W~kkYMcC1MogR`56_^DcQXgnK7YsQ|4hj2YTCZ(q8&FSPP=iF@XPq$%cAcZC<p_{;>dabU7>jp#OOu^0?=s!*Bf<l&ZGKr--ydVkF+0w&5)#a4GWZ`dx3L`NfW>U%3H=`2(DgJvtr_F@+AVD9PHG?iLBtDRUuqiTv->Ia5^m?L|j7X>shT3tmRDzuNhlSh+%qV3Z~cW$Vy8>L}3pidHCF}829s<IpIAS8wyb_h%dR<+RfBNY`n{Nb1yC>A0ImtJC~RxKTN5X&><$*MQ)P~yiP(_`da+dyVBrdmHb&+3gfJAnxRT$1mx}<PiM_q%TR}Aj1}Pviy8~#ycB3;mr-Z|0`wamRl1j!ZsLrCxq6OQY)lzqRi#$&qIZ0cOaM<x@z4U6-#PX0Ofj}h*X;C{kBoa)#Uf+C4Wg%bcwQ%j##$C4KGSn~0Yspe>C{{g<2RsZ%$C}sTxq==ava65bV8W%{Fm$*m-+6#;@q~oJ8FVz@Q1n$+un6+vrhM223AD0Z;Rdoz(2NQQ*nuuLU;A?(DmVpQ&>MOIV+r?Fd#`My3341Qy|N5cEfc@fBWOdpWgrD``7a|6~_!!mK1*gH0I{><Qx1P>XDgECCC)-ww0#iw8Ug(0;-<c*H7V0wA3p^RIKItggb^CwVE9}g>Z_{yAs7yTHjY2%M!eo4I=KUz0semdALB6K>Q2%3?>OC=><4V|8r|~P}cFZ6#C_xW-RfD_jCo}btq(H9bVsHX@~^_dB#x$3)7;n&LXr;1iKs|Zox`Yod}iIahp*IpTrAHJ(~^u1kzK0({jl9SAPyhUxW)EQ8F0I44Bg`51^GEg|9irCT2M@%Y_Lix;}gmKpX5mL%ljCuhv~!e}WNV%<Hn6f2;c(15DGE))$qfy*wRCjlmU2IX!MYe4Cuq?bV3ZS%N)(dDt%%_sds;4JCYd#x~bxsW4Mv&qE5@={p}6FP11{&;DUD2j%@YhmW3@&-wDQ@4Cg^kj=o1i9cNb7=Dz!2?<n$AOE(dIs!@;9jpD_fg#p?B(3Ax_Hx&#c(<IgXUquec9NYg|DDT<p*^*N1bcAumpu1!gtQ9pjztk}v;oH7QGVq$BS%o$3KyzqfC83}WyV7)g3*Uh1piVD$f?$KO{X~#93m7{KvuS6S1L$WW0(kO(m(1iH2r3+<&>*X=Y|v+D+PoXcCg6fEbvdSm$95kFUO$iIk&84h|>y)$2tHFH-TH+rH{2Vz_n8HZ~B6YTC65M7dqS-*3CA}b@^R?uqHTDR|U36K_oJ<J2(%(=da<+g9-dV3IegNK8^H=QuL_?rkI+`GJUEoQ|`GD%Lm{@k4L*cCzFhAp2&Q7{rTO8*YL;FmHzTP)1p26^!f`)6-52{%Fxg9ta^S-E0?I>fX(kR+Z<1cjTv4}+&{q-v+lBg&95m<2cim?>r-raIV}V~AX9Es9sb#-9EARhnZP(_eS#MV(_e0;=OxM0KlU8$rXmdCBT}H+vB=ZLcFz2NgEOc11}Zj!w_PwVFD)m1{@bxRFRl8?H~)2>^V7%eKYbE=+DOs9p@)}m*nw}|MX>SqpHv_~Z|MA!pIUPA?|%95=XYP`@%1=ys=5C9_rD(wzj{4jSJK+&k4lQ8fa3P$uNnQ~@`tCPBq$;Mt`lqQ)1Q3!Lovb9w$<<{@&PZmnRq@do_YJHqRK4EZ4B^bAH1CRv|ZtR(uO6noG(6t3%&UCX~}OEZ$}L&m-UQG349w>3e<Lxxh_I%Ft^sK^@xOIN#;7lVBMD<SDQ7l@sEUJ6?wz64>ISUa|U|;MW~KS8kY`hSr0MsORL*2PV=rX&Fp;x0?Pca*R`Fr=3O+5WnWA<!z)g_LFXm&tv6bY6is}H0#I?62_-MIYl4_hC}@z;Z+5i_Wz8t7Senan%BX}#p@pJkV;ygpf=EZ{#!j7sN=*(?{Xl<+t5T8BMg4%+7oGqtuZn}xLz=kkG`NqT`s@IWDOVN+5;;Heq<-CJTS%s3a*>{+#slWxLp{1WA9J5!=JGtf@g9}D>(FSIJ;c2+(q4>}M?BQBoZkL}pR&$aBzxvBIh5*c|G8pY@M~O2l#AghdX2@amnGVUKx|n(ihZBF^erVi8fW_xoYoMV)9bbQcW1Lhx&dM0*l4ZgO49kk*&GcS>0mpoKGr(Ym+d0642WBP@?}l8^tUn|z<v)*kwI@pU^h3myipU!qZLe*1o<9u;lZ^DU(^^((N2Gv&@<Q)iYR;_K*6=n+PpSkj#CCAWP5xiM4}Ly>{d_{ZL#8eVF_`DpwxTEny!HUSHG)kA2Rqov~{V(A}tus9Hh-dP1eE^7V3lk>RoV|rc}+4b``Z-%zWKv1FdBiRvnSXW&uxF6Y9t}KW@!N>-)te=-I3#QwSOP0@atG_t_9NYz0C)|EsvlABc!{Swu7*SmvF!wdWV{IOymngq@<obVkH3MG!0syM1oTUy+}0zZ=jtn-sYQuYC};8DG>1<1(&FIjnmc3hR2FbEC0cG2Xg!nAM7|khZDOnv>no%&lh~oP-Gh55pvR%-RE;n0kB%bMo31SC0;0W02)&v2s8gBN48y*6ma!A`qQY3`st6(aklE2>=F=RRSJlv+nw#sv&YI^{i2)`WhGh?7rc&1;@jAoZ>6{Ja^!A6u$5j1g4B1H!%C;d$JakVhZrohqE{kI#ws|e*HsDVq`Gz0<Q=9<B)pt?HiSf?iRCeQmxQZctb>&;UjT9w^7t^sCox%A=ZNfGtyI2OP&kxj|P2FKD01craE9{#uYIXDG!LY|K$FjHcUCP4h1>F&Vvb&EIs**Di#sX$<uq`d>rxhHpwyL`q}GMR~HSF);q3*Dee=wUuBhCh2VZ0XUU1W(?!sWTo}6D1TC`_>Ys5@9img<hWKQIW|utA7>BP_*B0${cU47m{p>PLe7hXD<YLvd;5C1GG4jmyPxWZYEe7=Eft-4b1&R{Hu7RBqaaoHx?#&n>fJX=Zd81Ox^A_B_lrUG88&u==+-%FFUtj`s?Lz%@h`d*ws#wm?$Uu~izYKk%d{Exg>drtni@Koip!P!&Zkr74go=^D&IWUhqd-?J$iBDDJ0o<YFVUu)(_}UjJy;Dzvl0pQ5WfB@P7G}gb>hr8G-~KUPrbCgIqmY;_?bu?C^+<y=b?x{i0W>!aU)fmR&<iAzf`xyz-OWxP#tmTRa3M1H1ywe-7KeiBqU<AsVsiyQ#?)69vnj}leyCSi-}9I=1zXrTiUrCOR>(9H^uljWQR^7$6A8s8QUlgJTH4cPt{A|TrgcAI@@jQzR0w-RlYh}W~{$D@06vz+-fW4X=3A^yq|f!-@b3!(ewOJh`yZFT^>HJ)MJ~s?KS>>C5)V9b9wmF>+of{TSUYQ!~(m%N>fEB^{FA=y1uRY@+2CsWn!&1U6yWbykn}KN(Kod$x<{3IQ#_bwK%8uQa;_8!f%83n4Lx-*+i1~OK~4#g?I|*UEV=Vma_do197h*;Ozdl@$vbh698i}arnAcVS%jexPkJ}yW|XSq%jYp%_30g63v%IsOrsN*Mqx;qUM^Ow-=YL>k9bNdTm~KdEJzx-!LuHxJ0<(#!RU<&RWX%M|W9C$%6QeUd6bX)(~oVepbN{wa$o!2@)&brhmT%o+nB2!pLH^SCYCx8OuisFx^QDX+sp5zD<QOOB-Q54;pHN-pO)rW2yM4FNv5DQT)rh9h?b@xexP?ZGG=TRe5V=MflhB=*(=Xnf&tq&)(N8w~-`Czsq;#K?F#MJZh(5y=^u#8k^A=PPBdhxA@cq0aR6ZxO+q<q@L|H>jRBV0a;o36XD_EzDo;k2Z<2KavRXteJd!8Fgmc4<XILig>}5IsF!V`)AMB2;!`<BuS5_55nAA>&0V93oNhGlZmcUe?aSnJjxXFoSJa3skY+i2Cm^H=Fl^0WW?!0XWb?51m3)&dP8rP#SGU|sY8G{kWd&d*`;SqX?7OXN4WeUbzfJ?d!s|K|OdXd9t=!r<CjkYRh;uTx!NxHuXs|3ywYtg*3*Ti*D<~t58ShsgsmXE=E5f8ot0CP0FleV&FD5)E>y;|@m2O9l#~1q~F+T{Zc6?X5B5L3?s!f}px*<v~ZvQvus??-z(rtZVrlAbC(z-OOcc`5JqlSKz>4KaCT_rGeE;$wEYKXYRQDgqG?1M)5r4)OnhA$W~D}aJ<mSX;udMzkVirOc@016B$De2!)K(5t5PnHwn#Cl^Ku;mCImuF2as56r+IEWl`5-gvHBu`-pvd%VDN4G@)+7<f-zz=>k<^_%_<Y>0g3&r%M1qc3x)l*-{f#+7QdG7@nGdK&`W)gX>V)+51qj*r`*j+A;JVkC`3x%?tI^V5`A21+nIYqydl9uV{g08dp_Z2=aMeKl_gVoOOYz_AG@;;^$)n@ePTP4jF#MYry&`sXsGimBOMKYIiW~jF~du@?~=IE8|vplRe4%DF+)z2C$v5_^?;Z>4WbelTU<z=gk6k@oMZWK5A)42X1y%BCLjg5@?4_7X3(2dCttQnKDEhmtlYr`2x<UK8xB4OM8Nw=I9xjHijh14t1{5H$+yj_Dg{>UH{_VaeIg47mV6#lZG!J*3pX?*VS?OexS$3onghqqPLtPxh5V^|$|2p(Y96&MHZA%Xxo$7??9{SILAF@@vu_Zi>h`guujUHDe;bdgHE{0HcFvGaMEyjfl17o)?cH{Ta`IRv!8`GXJ`>W2T&Y>hn#q1il+Fy1K~%3m<K+L`=-@vw&p&+2g5BpaMVL^5rR(-3BKa2o1GOw@B7X9YcY>|;fnME2;o{?A#)!hx^zApi1pE2qTwIB6e6O<1BGhiOb^CoX$alv$fLO`?X`xFAQ#kEA;sjF!h{_AVMgTyh#EX(=dLv;)XZJsK;OZF!bu(sX>;pr?s=8bfZBeYv^L<Nou21S00yNjq=U`DK`+=~_PGJsjB_)~iS+J655hHpLXD;u@X-+C#qx9fhW?vGYT*A2jJ*2$%9pjlY26J5&?hmoXYRx@Rhs((mBrvAP4L%mAuX57$}psZ=LWq)W-gq~H+<qe1*BD?%hK=12$N$S#9a@5xHy5{1$}&`S-O1>$=WL#Gki?mBEZD8jVtoD)Tn&A;=>B-D;&6HXk)T6zoB+JXWP$|qtr%C?8U{)%nNLpvwOK4*1ug1w`5v0AT`4WheBhSwE9iEA4~F44$wF1vJAHW7i-3srnTmyb4Nn;G&N*egzK>T*m#vn;oEI(y4N0b@6EM-DKq*i;~wotdTXN)~u1Zpd>QHCXabE8bpU#N==+q%*9knw#a>5W(OMX6F@SAKK}&-GEWT%X|qxDtSon6SN)&>4b*$BHp!Ce;+EKQ^o;Elun5VngbHgGnY3qqag+?b)pY@k_Jz(B<HLYMnQsW26!cxZl__j32$wK5wp8V?dr|T88)m&2yX<q%2&_Uh^Y4BEo6#eNyeW$6p!b(KQu$fl681C6$A4>q)nX|@OtV}ohw3oMPoG94G1}zlx=NJ&v3&D2&VnN+(w#)JjI#a{#3Ji3IEs<%aGaHhHzhLeJAZBth2-xG=S?lE+=l506NF#n1|Sl%Fl#4y)9U3MJ*<F7+`;uV#>d-fP-<_(9)Gr%1v7gM$ayT@5TWkX0x3LV0LBk>=kN9{rsG12F$2~L=2erCU|nnbuU?vs>j2n4b>Dl()N4xB=MWcT7A8NFwqWrsqFiVvD+r4O30iFu{WohK%#&-9|u4LMk>*r)m03>BaRV}2sF~#X*G*q$ObxFj$Vzbup^Y9V2L7-N)K|ihjiT2_z9DnJ$#RQlwf`S$yw%Le?^@{Acq;lMu4;P>SRmvo$CpL!7wK?ka89dA-}g2ow0_Is-Jw;MoAKSqxMJNb3vwu2m<6)Q&n8e!@(X*K)c(Q_dl~Csum<XX0~Y;z%hNy`7^}^W&q;UU(nx8tn5`Lc_{r%mL3`@yee-M42(!7E&85QgJp%p={ZchppB`m=&g{vfDxPut?Mu`pH;oGQ*HbL4bpgd+?HyoxBbw~k_P`hDO0pyX)iotp84TxQ{<7g84}r7Gm9B^<Q^0e0a<ZJpwF_Kh1V@fR+^VoO>)%YYQ$3H{ns5`_K230)9b0-iJbxSzK^oMy$>#_t4hjclSg5vFiWlD4;@EtA+OX+rHw@Xl1pYvh(EAQ3(^}dzYG&+Rx5Km?ICjT$~>2o_5*Iscg&om7Xd8287bXeG|P`h&L-S}&;l6GVgz<QBm2$&3^l^h^MQdQrSyuLVurTN+pJ5+f#zcXdI|MNqw}7Uz-gfHF+tvqm$#Dxw{-}8L>B0m)ZqE@SsI!qQ?(cn$h8W31~h3V<1gujLLAF|8QQ<Bu@casVEFh6$OySpPc2`ve2Hb|RQOFc2vR7JVwB)$svKx~O}3J1aHJF%7OYHnG#vkmE7W(eHWf8{RWbu&I68JWV3Ejpp~vJW+ypQ`lqOu|%#WhiH1qNev73pkT9F0tAEseB{kKv{_7^EgV`!vgbQ&~SAK31ilmZm210cTg)*)diX-}uC)^dwy?4=AHVD)=uSVt8ja_p~2=M%S?-)w-2`jaW!;LEsUNp<uyYwE{efBoRA{@_}AP_q>5W_l@mTCkr>k^|J$fyQlsVIIUs^X&Jz_RH?XWVuq&zZblrDBrPK{*(~hVE$1zL`Dl_3gR*PDvfD*&x>&>l9bODE~sJ(&B?|2y?l;BOu|YmrMYF%C%Dyd_)c6k-RO$lrM9Y3!kNc&Z1o%y+s^m{QG*l%r`^0Khj39_-B6<`%Q}V&Zkso7be9HHj&m3$rRG+H9t@Yb#DiQgc?FU`THw@jK7aY`*ZgdC7P8swWJTnxV-an$<%5uBzy9hbd_004zdGo#SXLe7VCJ>qxwSgH9k?68$AioL`ok~({Q3{-ZSweJO4dC$`A0PUJsBH7*b;T}C>l>ka#}Ye$-$|irO;WiyiVdc#uQGFa=#V@mXCuJMJ7(=wdTZa72)TOp|6s*TnbpcBu}6$Gl5#4EAj-JL+&9s;C9k<wEh%RgPnYv`R`U*5F+AGaxj*s8xsn<HpfDC)3A^X6k!;R)WbK;3pjqTaVe2O-={Wk@>o$WztyNkXFj2ja5>}i2jzO+wJe$!?__Nir>KnCHYjJrY%#SZgWcHJnoBN^V8%oROUl971yMjFZB)g^nEHYMuGxidtxuvIun@FPg0!IqenyKYC|&8k?--QRehD5O`6Y2)c$Sr^Y1Dt_08-$%t`mNYj4nb=nErJ%1DG-+r!Z5hyeT2TUd@K3*$$4M($Ikv8ndH5BDH=$6Vq8~CM%W#8@0`;Fe_T;R%Fe~FBg_XdFyq)HFyX6dXGP8YW<0f#cP+M9Um1Ug5udTvdISRc}X`tK^{r+PHSopO)S!AeifRTO{d~==DRL{9Ns2w46!{Cprd?5D>|B+($1$(pEADq`hTrNH$TO@G;TCbijV#c%P-go7>Ra&bp(R%HZ5X{6Hw|>SWsN8XuU$U5MAu*j+4ULN=WB0lGRmq5kzmpYTEe$&+gM>@Ht@fY=HG@q2KC<Oab&)S)eDcWgn5B{k}bak=w)l5fmmF8b=|ijWVDu1+oMv56Qg0gp4ksbvZ7;3_Wu2#vNxQDYddrZpRu{sdGE+D)YSm{JtIVy^tow{x0nSn50CAL{At)*{6H30dJ3(&n3>CpZ-x^fuHgA5Y3pUIKH^+#E%O1NE_!m(+3i_n2sMS%NZz2O%}#CoiKsKikf7?sDf7?&I<Q6onS^F1PyGGz~Tz$r{bMWK{_0>SBM2ArHQtB6>(*#6HW`|5PPAk<R?Rqd;;nyk&T*HyPoDH9hN@Nk;({JJUni;3lAK!qq>7;U4l?CLxS>3Qe$pEN2&>{db#qZuG#=?5Q;{{H8`$<jFS2z!ix^FGb={O3TX51zJpoeAPsymH3zT2DO;wjYD3d&d!M5X=jfJ-UMW+g4h0#zxAxwPGfV`1>{1ai>kyE__fP)k*ZAviU;p;y+gFV;JOppj^>5!(>Fr;h37_j<UW=m??-+CRpzUc_CaZdJ*FPk4O@NxkgN`<p{lVZG?G}IjJ5j990Uet?zne#-0wor9Lz2zRLzYhJ8*3dT_qv_&urti?ZL|$FX3KcRW03hooeH$RYLHD8*bS#`I?a}-YL_Rc*ib+w-zb{V+FwWe4l(t7J&SdKEhs0BR~S*m!xLI?T2Yb>dPXO1tj4-kE2`7?)c5%SCsPLV3F(|HfoElWyYlVt33_kXavr|+N(IcZq)8!7N)hd-o3ii+a}+K|l}xFMIcp__kOa{nDna&KUAm&g#s$(PGYahf-i-jyZq|`ZkJ2i^h*COt4yBXq5Y7~&ieu{Vt=X>3zD*d7oVkDU=QDJ42o~BfAj?$4lUw2FR8^ao0i#W3x0@$OovRnmln-VyW$dt|08UQS0v%aCdiGSlD}bI&IyA7YV}?la3Gar8-(2=K^tF8=8b`gAO7=b5J8x%TKV1H&ZYpG{2cO}fl059;e*^LpgoRxAhp~E0Jsu&k<V;f5Apm}FX~<TUil8hHW6OjQF)0c^-|9U^M3p>`A#i3IVvd#;k*)(939l>}bw-<&{R;gb%=^NWw&*nN6b6>_Xjs2OH*YqjTuS;jqOH9lR9F{rA(bEA<WX#0Pjp|qdJKSe<jX|VND6&g1a`?`D1%(b$ExDfpz5oF>9_<eDc)0V#5xe$52<aPC<uq-%-WJa^YlC@A)&;K!xw=_;adzykX>I3mvrxyl!Zr?_X}b);HFo7-Jm1IA;yl4U*Vc2=S?+|3@W{%gIFzTh{+{o5K9`Lbx@X93cvmRCN{#nmKpahqe>*dKUB^h=4fpSB6%$PZX<DEwpjX0j_P7%v1@T7GSE1+O&opG8D_};Y#!s|u!hVQ@PxaXlWE^lN^p$cH}9^{X|-X~Jc#E!;6HVQpJ&QBe^8k2j=w}mSco1UDgaFW2@_hU<_JKu=Itz;q9)8WJ7)RdgIaJg#L_(|jz~{;h`Gv3q624(sAZQzsXUm23<b!7@G%5~oLC~Icwy4HA8RGt&;ii7;Nx?|W3DZYDv)qZMyzaTnbb&<O*>giW)&c;JYXyp8RbS$PJb-fclz5*u{(45AKqH}Z7SpE9g);8h`*N-NJ>ti7^uSyAX!PaRIvds#UoURxyS0f>TR=8s!W!3LY+A^Lv%<uqJw~37m|^wPRI;uM6{M;+H|4YQ!D0po9>J5QKZFx)yb7ZvrQ#>=3#tN!fB_5g=HO6cO=}{1S#?p$f)J*0}AcARTr%}!0w(Do8g!SGyluGqrmS!o0L<q^37^SvbHQ!H{kbGy~E<`qjswu-gN^+=xpWFk=|XPz>%A#n=bRoEfonKP3cF}!Gt!-le*eUox2vXh23)=h81BSHJs)DXULH8gMHy;Ru3=3ES*(jQDmm<?u8lwY}RmtD#}^k7bPmhu~r9A8TK){FLJtL)>uIFuuB@uBP?FhvMzdCT5`Ire7q#WFyx_<{?({tPFFC3*KKmXdkIJ58LCM^r!4QjHU!yL%=k(Q{iwJ-6=Pv5;n@rx?Oj>fZ&`wnwkP=vdz=mK`|M%Uu9h1>cM?KYLCJNX0^G+^kEsI9Kq%PqkfBPpBT~%+cMa>;vDS1_%f;9EMW<9ALcaUT?yY9%s2s=8s|4`@v1ND8rgdGo0FW>-Jie?zp?;3MH%=Hx0ie!88K9xY%}U%LOI8W2i>D`-{W9sQ!tchlSYjPb*A09eHqxXGkubqN$h(P2D$u8Ye=dEyy7E1|EXp|gqT~j4@#U3_YG=ib!pXj5D6-OglHHJZt#rl{K!!x*yysOfoemP_P1-<+{y>2>mRVTGU9$|jMA+;HcSv#2!EA|YLo2c8jB=G26~}lxEV^ERj0k<Ak^qz|GX~Po(sLeHWX@-lmt#qch_i*JL?zUBz!=H&u0#Lht*Wa7(kr3lVlo*zMso#nhw{v%#TJ4-m9BqOzbD)k)~i>S#VdrzOsUvuz*m>+c9jflK(RJ$z8gQ?EO#L~+f);0bn%kl*8`H4XTobOr1gZjZAO%6q#sNBEV}-nAFZJdYCst+_MWt*bNKyO)1lh+#BI0vUZd(q1O_)8J9f3T4J0d;StUll_>~^cZ&xqkxk6G+%fyOo>ti9q_#-wrZZtQm>?hv9ZJ~POSO+iRk{pBeAW4XtFsIIzy<YQ31tiaUT}>m>J5=x*CEk2smD^HgU}J1)LeqhW6OljRs&@=<lv`D5puC2BbPsHF^a&54yM0OTh2!#?8AG0Or=O{;S~Ec4@dy66y9*Sv$^)N&jwmtHFF#dK^moq6i#z0@7AGc~C6J_&d(^Wof<T!ZZK45sob%bY?YYZCHM&-Hy*kf)7_lVnByHBJNxg)V2YkGIzU*6K6zGx{33D9ht9hkmy(%82WJso>qY`Zl?-N8A#rlg^w{F<gGE~Xx*sAC{dYy`)KqQn!%Eo1ea^S<T*e{aHtJ_F%^CZ{Mo~t6}!lsJyMy*p`B>jg0x%U+RWeEtlq<C*cN6|nc<{loPs=wlP;AEO{#oV~t8H9S>>>46tnGLK~RkV=2oqrxJ-}vs3dDfCI!}6W69RwG_x4KzGojhX^)w)|cYI<qWqt=*OAe+HXqykr~ML96F$EA7sI(d9?ws*b-6po^<72zR9@HmQ1G><W7*Wf1-*c}TDQik-Dog><=i02FwpQAeWH^!O(jXu|Uj#>)Aq9SJYys>-a754_owN^4PFY6$i6Q=}n${K1^7VO@9o=g)5f~*uzv9yeLX@`~ZVG6A}3}aKvqI;sjW4M8%GcE;nJoVamcu^uw)b7mWV|eoD0#C1%;=Bx4m~!V`nzEADKGB4e%fJwfu-NI$qXbBnh3lf|B__)NG@k>nxj4HlGqCC77Nh|eN~=AYiG%~*4T@EJ4?))r?YSwvluY8I)4APLOBZRUZ_c##Kz}XNz&~Ds+i;UCu$Z{9`-jj>G}h`=km(AtffaHL4K!WWOql&nt=MiQ3&!Tr*<Tjq{no4A2qjA4f%FNk{<@`8CzKXGJ|@}3*=mV-p^E`8!&B#Jh**cbqddDPqFTO~9H+>}W1D7^`N>99nF3e$j7cv;oxU&h!2^lNUfU1dt}J1FcKuc84Fm7~<WPn*VY2#ESi&VMfWe3dJ&Y%9x4Gl$u@C8Hwd)~rhnq5{Zs%?&=BE6*G8u<4zfOi}W=W62uzK9%MxHt{#27;!uSjs){ATOjBYmjsHwQ~kX|ta7`gyz;9cd9|An=BHJ#oaybH56<x}|5#F``{b7>#P|Sek}{)iu-UiYnnmUO0oW`kW=l=&lo&5Op-|E1WdH_0)aPZQu(n`Z_MT%u+pC4>vSCTJ8LrH&>+mzoyI|(*`Me2Z^$>)2Bo|Q$(`Kyj^_rAd}O;IAfQEvU8p;ml#?EeA4mAX^BT9g3EW*7d?GbRFkUUB*QXXnAg^yLlS7Xid60#2jlh3o~1r+pyL<6xV~drPI49Nr^ggEFe12u#17j<K#`T}@JP?#-W#LXk!}190;+T|a=kKZw)2%wLnJWgzJ22O)p7Z%h-0)`L56zcFZuQ-7eLcz6wk&NdjOM!I7^iN8<V3E9Iu?`24OgTq!s$NtwEf;uKSatbtXk05sUS+x-8?yXpwq-e%F*uMlTU0hsVpVse<|B5Tzs|igy5m8T;+otK0H9*(zNF!o2Jy&j^k~GM8%S4hpL4bv2*@6<X*N0i;V9L3m-$U7P3*lgUn`YQs~0->SXRU3Zv)PMI<^o^BI}yQsemH_$Pmyy?$#IvRXT(*$T6&(3=SAOp#+^DZNXYCmsrk$Q(AX(ktiIHsCFhidvV?b^-cypV%7L{7nIdoh7P(bQG~;8o?y=oa|Ndailb$t5kduTzXgKGm+GPfTM42K$5Y84$}9Q8lJWWyr4kTuhNB7V5ID`w4FmA!tZ_Rk#99K7Qq=yMn&t(KHu4d}nW~^<@_H=`y5^gr+7DHZq|}lNbD$@S2IVU+VJ@-IJAmH=|FhM(vzzR534SLQ17>Oq*B-^KQQ<FhBlnb?BU&rP~>u>|2~#WqQG5hhE^~OOS@R2CyD?*(pIeKIP|p#edU<>zR1FrS?eI300jhb@rtX;5qT)o7R?d=aB22D=Pk;WgE};Jxm%lkN^5sVtEy}ZqtAb;m<)Tj*196YMzXATr28(0M>1HA@&yg2YM~;8!%T2a?S1K^X<dJ_$<UG`IW(1+9m&#Q2<vs!wYDAeOSY1zkkR1KNBFknv*|tv5lKnrQPgENMHQ#Wr21E=E2~wIC9>zR%o~b5xG%a0MwU2m`0tC>lnV=eBsi#BSl9bF(ieZ;Q(@SFK|u=X~H!?o62|$L7;2uJS=QI-XqY(!A>oV$O;bn4#Jeg6+WTqrPDV-1Q~<^oz+jk`o@GbnX%P`T%=c&V2Z|$@UkQ|6!stzP|w|ZaZ{|B0p62!q448^Jdt~?WelFM@h;!Zt*Dg1dTj6OTw<0$FQr9750zXwxJ@MR+VNa*Xz^3;N`s44a$RZRi&L>_hANQ}kh^pAoOL{HLmiqiR>UGK8Y_(RQdqHM#{{S~JgRgrt&TU;)pEPy;>i%JDv^ShxZ`_d5^++#hL)@RcBaP{im_$NU+2GkV*EL=tdFVeF5_*+!}B^JG}f~4@0AA1D<Jv2E~n;t7=Hptt1VAOdCht`<T#39di3d2d{66NvS-}pyN8Om+5YaR397gs>qcdVg4eu0-S-(-5z)RKdJh2q*o{raB~l74%BN%3sVYuk{j}uFZi2#qB%LS|GsaAT8pF8^*CGAazkmDdFaPtGuOHV`95YlVQfvXxEt}7iZ-H~HM`kv0AXACkRXTyw5|fn)sOo87goN|XQa24zpO)(r?ilV<YIfHY!YM-Ly0k%8s`+YTS(5Ow$-`Z>H)?Y=4;N?>h<^cl!KAz-Jpc3bzqD2d<rptZq3_?cVt_}yrz@GRLm?yU@Ou18LoE2GGe#m<m=;-e6`?&uu*;FE791qiWl-tow)vCrNxZ<+GorvxAXWD{35T42_2*z@MY!-0C4+IwfPLHc0GjkDe9bZLFw2oyE=(BE_2Gj6+TiLLiqA25weHgT6O5=!UYFJSTixdv;FV5VUsTHV@^mOQ23H{E^tko#U2;;lS0h?y3HJQ{u<sT3%U6O8C7f!;HrK;e_NBs=hZMB)cRp=iEK!qQ{ljDq%KL8(AH8g!^Y!)6^;5ecn}Hb<f4KfJ{3v@95~v72{%uWlRE;i*QHQ$&L#)@xv9j+OuwA3#{dUS;#@+5?CcSrAF|=P+P+pHt{*vcjj=ELh-LWXbjW)peJMyW#X5^?cTj4?#4N$=Hsmypt1uOdSiQr#~0XfyWt}QdCeM5wTs<6sd>q-U5Y6BA?P5MXug{I%EwVZM(=iJ00W2J!b!VVUBoCW^r^)i+d>E#$SJ?Ey*3~`!(c+3H4xJ}yTE`6${0j~X!f7AP}NsqCb_)_R+XIMAeG}q;K{lS{xOrjK62?gcGM6L8=06u>WXC6$X2T~A-x$}9X&y=E1g(=0<T$br`ZJBbPida4XCwe^E^*NbjZ0khk+t<H+`SvyZ@p7fVzN}PVkAMC8cakcI`ty~cpXFKg{FqiQQNID3-)*)zo)Q}~yq&oJfGK9(W&bz7rcw-uDqyZpvEl8s5d45lxlwiaPn&WO`fp|e<DB&g-XKhWx|v>=B+viYbAek*E`*OrfojKAPMg6w^ZyghoZcI#Snu6-!MeP(o%Ho@$L74W>KEVq=XuWWANTqDC$XoE6zv;&c=?7s_||;{8*l$h1p@Sj&OiCNrSbmd@4x-+%lkZjJuU2BuD|}*e;<$k@Or?mq_y8aDk+Wvirf2NGy28l56?qMP(u1$XV%#FKl%1=#RN;+R>P;r2fW;7;`y)u=Ix(~DzhZFF~FC7@OIwQc7>0VHY}0teDM)n=*8zxOMbI?J8DResbptdO5oe5E}*th%ykiBgSoX<tw$szOET9X2J61`xZ13VjejKcsmL2%eULf-oHNif0YY_D(ztY-<=?}kF0F3AIL-UQG_&^&2q^2np6lIc&AVtA%f6U!h9^$ELFXm&tv6bY6iv*50#I?62_-MI>m-;@C}@z;Z+6;*vSySiHsG?HGAiLwXrU-sKgS!UAktB~u~R#rQj<eeKhPiIs#GL&Q9t1Ig(m>Zt72>Pm?kcJ4eleTK082T%9TZdM7)nYsbBZm6_V+gT%_ly@qqdFP~)u5$J}R_xjavAyeB2*IyBmC4{>jdv=?LYh=*F1)7yXWQ|63CvS<F3L#f{OzgKJvCW@0pxfq_J*I2xIS)y&o!Issd*!Rgx-%_HZakf9fX$`SCy<VGtcQ!ku8xSUrjn-POB%L3e&C!sN4z|PUW33~7*)B56fVkx+U)FR>k1FE<?DxPF8T4iZ)^KCX8#Qq}S;16Eknaf>9$c^OO^v}6?ev!kJ%cTwh{6W~6kO}9t!o43IAtJ0w#N@bBnqL)euA24ixuAsONb8yrQSRCas~9i`dwYKkiqYvtxF{qX~ACRC`}z|vKE%GP#^SH?}E!TrD}%UhrZil=IcHiXe~3W>WDNp3wXj_P)EM`aceeO-!Cpf&t@%|LdeJ$sJ;Zf&xWXBD-hcIU&U4aKt#09BBJrYGViplJ->*@K}SC!>=YHIGa_~=f?!eD?Q>K9iu`>0-GH{)q{uaR?SrVz_@Yi2mvL3fVcqjkSl4ry8;$LX@z$NgtX6b|v`vlHoa}~X-aK<~5+(#Z43p$BYY%i{>hT@S$!k}f9v#5OAj{EWazGm+5w5P*?NlWq5S>yCNj`GX%^Al800YP>0T1#pcl}V+5V@3kMyOJKjSGKv-*DQ3<Ka9`@s)j^JMcORUw8@vQ^t=Qn0@j+Sqn-r1$gemSsVx*tCM%X{;?)8G8lM)*8}}=NIm)XjY>s#huJr&R%j`_A)?Fhk+`1QC~7!Vy#uxo^WeaY^wiXn=K}nrL0^;)Eew{a4p^CSMGQsC1ETG}xWAVTQ;w`dL5{HVU_vBIPd=lHMZ|OQ^j<h0M|{0aa?H4X_IlOTO~a)1jw@k``$X<nStVB?xZlQEa-!~X5%eM#hHf`O%WQ@EXIxZ==oGjiKG~qzCC@X);cL~kMSI;{Rnc5OyG#?`E(dP8ST!wp&7a<kJahe1Jz8>$0eyKOrygU0q6D#PU}r>J)}oGkGe!vD(Sd*7sMPYh1@|B&%$4N^)wum=wq?>UFaf%Dp?*I^eo>vOSkBMLK$MQZ41J<}P~Ow(&OkSdx}fi%_CpeGn+)xQijl$226K(0KvyluzIV+#BXp#1(Wac!WHuB%S`9_35()JXzWyps3~dc{;><WSYUn{vy|leK?eci=Gm$t@aOfk?LlJ)v)!ky_MyfWg=p<Qxscwsb&qOz%I^xi)re^bL=>O1lvs~(tkciQyviO}(@ia|)a15<X=1T7`CN9OAJNa2}Y436@#X3vg6yx8J9lD4dYYCcXY@;;ryzKpBs$L7{g6RU$*={@cMW(H-^3~BYWBt{6r!4K|R$DPo6C3yB{mkqA_I=Zip67=`^yNd{<?(G&k8R$z*ZBKM7&*)4^6;nE;mdNjh=>=61$KRvrixJNQ$xIUeOvYANi<%|#9D2-EZutWj;VSo86=D(OVJ?U@Dr@p;+)<~`E+LrzYX4Fb{c_X6G`H4#eIww;whYWc?U6B%Ju^d#Jz@q5BI+ZAD=He0Wc;Lhp%fD7RcI;8z>LGOV02{8uK{XECQ7-(R^8is@@ECJ-BNqYOd*ddvWQyu7EGC*XD(n*G)<K4bw7>ON1+K%#?cLtfhQ^beENsEQsIeRg9Zy4WWkTXB7-l>x^iaAhF_Y`u8*NJV}xlMi$dvN$Lh=EFUSrbSEvO2cpRIb1IBk+6e1;&`=xnPL_KcOT|ZhNyLnZ;$PnF;7m}=eVBi2>w7n<$~!A7!oQ|RXJ$*y<d=78!R;Us0$FYY8oO@=g%L&vc9J~HqNT8o_Z9WBO>}ymtXh03$LN&^A|OHwJhi!NG?CMd=G~2T<)(d^oX+uuTj+`!kp<E$hwlW0Gy#UK8O-cUbB$~s_P&yDlEo>bS>fuITS?8LuCc5DtYrT&DwBP;b*({k?CjTR09bfkhk~i&5}}n_JLe>z026Ue<~G<kCIt<ag{f9oSz+P3OlbvW#4+Rj>LWE-?qNlkRB1J&8vq9F^y<Zg=VZN7#lF(*$np4MpCsl7LDi1$N>@Y;oJO^2^HVoO$;Ive=3JGU)J?jrFU&NQ;Z|Cg3LQ9iNQT?p-bVQ}?c*VlY|OD&51rRJYV<$r-r&St_<w1I_73vCcIyzxz~jjtw_YT96^mmqqMlbzEik|yx}_&#$*JIm$nq|-j-Anff)3_YMc?*99@su85)B+$|MdC7CJV800048+HP!n`+6p#|WT?&+s%t|(PO-W+z|zZGrC$!TEQnI9CjqANVR+W}wlbLHm^c*(o?W96HqEToNfYJ@*5y_CxPIIc1lc6Pm1pR-Z^kz$wFyjtEcfy?rzb-5z?}5<D|zLDSy7(FEF&Mb>%pd527gr^A8~T@0XJH_ru7q9qb)!eu&lx<+N_hyhnBZ5N3b18YdiXL+QsB^*%iWZT_n(Rb{q4^_~7v7w0mX5UcNppuN^;Q9H;tLGXI}kt8H+7$q#J*@JoFH^SCw~Sb%nvT3sQOB3s)1N%wmei83<=g`^|U{5EUh{HW$fx&$a;Gi^uHJoV%jRk!SC5M3}e7@zoiJ5BM|F=B0uwc3(q)(ESeDGd6mXo>CL3Iswh4&1;4(P>`z`ta5}fXT=FiOb(-WRL6TC5>(2Tfx&spketB(C;FcvP_k%7VV46;M1FLO1m5aTHyRa;&lK7nrKeM9)xgQ9!Kcrlz+@$FuB@U@4xY|hY8Q>5XmGJdj#o$(-3BKa2o0rL|qoh9y~UYqD>+jWL)#*EIr|hALl{-<?B|<i0^UIyNNoWL@x{zc+5^*_NFMUHSJhL*?wG*qs&9nnhi$FV>5dfwFL|qhmr94i~i^UzEF?GicwpVW0|oWUp8ncB8I|{m}FmWuI;z~JRpIHMYE)rHj3<iA(|ehW%!8kZ=_OKuOgZ3SVhz|!<J2Ot^5vZiK-^k^b~e}C^lmzjRWCQeyItMqWBKgQTAnw29EBTs+9EGr+KXIKq)hTD%C)B)?0EeG}s=>qy<tUBn6K^7!Bf2i5`=*m?Is4pt=lFy(cRvJIIkU*eYfgh-^vRltwtS>#*UV*vhhPO*98>{v9>X<q-%8Ck|u%wDKa7q-?Z2d5Jv>(0c2y*dsi&b8_r+RvRVQJ8BoJ^=j}2%I&O`bp=r3+6IwJ^q4Y<Y>UjwCL(ZprB)t+!sr3EnIW%xyi!kBmtz8&Wx2J}R$B%NSYs2n!vN#5i792;_pU@_KygE!)2P9ce_Aot0wX4eV<DYk1zPS@XF~*oJD8nUte3)0pY8645?<zW`>5U^y-(13<c2=l5>fje;$2%c*P-e)WgLJ+>68(m2`)#M^WZC=SFq%`)QLFjNxCb+lAN<rnEWDKGr*|0bUO`8J$P#yjF{a`YFBSw&ahiFLU<#<Rla(*E<m*xZy{42{U-gDL-BZi`$IEyEKP-HQ?4)nL)uY^0k5Z8#iyr&S9B#~t$47h0;GK9>Cs|zf@=$cY5y;`k*3jhawX(fd{#U*KWpEo`lgs#Py5bey(BI+(!JZ`n#SeC8=gSh_8jL9dr|qBP#l?F?O5kTEhcstU~`jV%D=CGgP`Gvm9C6ZZrag1dUhFnHx3AK3O{7db~Wkj6>3NQ{G4e9%pf*V0|vnzi%?M(Q8#i0sd_wI+E9(26nilO^Rc7USE;|Y@_GYdq8;>7&Gi{$w;e*2ia6~enbvs)+S*7toTz(LqB{@`fa^GZM;v4BP+!{<_L5753w-g*h8DbRtnhb)Qu8ZO1XA5UF13)3dm2BX!(EtSFpm<f&p$cK9PF>ClL+K6W7r6Ac3z!q39fT7zqB1u$@-<d_SzX(fJhA&Q$P8vjglnvM(vNj=R$KVaeSk_<g~b&hl4$s0DbNCJC^r9^8l(ABs^xesnyRhea!hYrF>@q;?&&F-%YISRVH~T@k*8+8Y#RgZx!5wNG6S?07*3s@{6t7=4KAl?tEivZTkqG7chcTp&L5wt)Ef7vQusR0u9o5dEAy{sJH#l&5{QHJsnZBV5vR;VxIZoYg1v7wHXr4RWpkjw!<#a(g<`_n@Mk(h2s-mw<K9<UQ#u^Pm8M&OOf|qcXZh!T2fB0r(Pp=2F&|D%I5MuxTLNssZ~uLg`L7IwT?e@?66Ilgjy<XB=VPBGLs?vfn{2d-f-<>m^iaqncHa(k%L!ec$~B!aIuVIX5+jFVCl_B>F%Ogel&76;SPirz<3rTu<IGwZ~kYf5ssb@3>+z?SJaU*v}N9AUCRA89|O=!s6iQ>_ml)q1BH(X@@~Amog7%5L+B&2K)<B!%9qb-X?}qLfn2MgXF!u?GJZ!C3@m4VJeF*X%yhGrfDQ%2L{C6QNR)AE`I6;JEHej7b&Du=p+JgJf}^Q&piNOdBX}VIRtnh+sgkj#jp7RR?V~B?Siv>@^$0^I3QU7VBIAV~lb>)Cm_}hmLp=izN6~AVdHHVC%|uqM$O8Be)3BWWTd5@bixi|WG*U7;4VtVE>@`hF0SeXu5MO!gkT8_Ar_)tyS+yI2iLY;k`aN@tqlytZ_E)6yiQCL?Hb6!F$&_vIW!x^LI{KM4_2aL<e(+U)a4mhAQX9l;-YM)^8h<WH4p2)48n*$4d9bU<v)||1FS`?y<w`~KT=0gXe8+0}Q$lcq`A5Zx87&YTVNlGjF{b4`FUF-vQa)R_po%FpCl}}U@;M4I2`jOb=9WdD;8w@sJF&EMqbqio+NwqgXCBY7)pJZdGvg0L4RT1e-634mRyWjW%Ce5(g4^Z|G(`Ksb}rCvcyp^k4~9!z;z2H$yaLG|EpTc%pTGR}Yksym3)yUTvLbTUv52<W@<B+mUw?HIJ|01jUmf&VEUS)kFf(EBtWq7`4&064<H6;A{o$(N9=!oRChW<Stb1<qk7)XPGByAYyjpn_ji+t*ivl81=#|n-p|fInog}joY4-D%`?V;rd>o`GGI1)eH79PX2tRk+bd|K_Qo!ORc>>$bL9J%9IpiLK18yfxN9#{9HQ33wng4F31tB61B?n`9x-p@!YjZ4QHw_EPKoN$~NIiVhyny2e8$(MO^nGdrCyy27@>`8sbmkKZ370cIe^9RHUCW|*@lMuOaf-^AZG&<~r_A)hvShFu8(VY9<q^!7NS>H^S444kK@`wP8&$EfV)NCWTed!#>*P()ItkK-8u%G4o}hH4`@Z82PWvTzbmW)BdEr@BrlwK<nFC0H<GN1xF*3RcHDUVK(G0N68X<+5Qsqqv0rqM(EX{Us{FH_cq|lfh^%1G{`<a-|N;6rp6xgV3PK8;~I=7fJt$$16GXlm4aBJ`m_Vpfr($xAB8H?90MLRw!L<DI?Psk=4wC5$=^aOb%$vds7Jv6aMqxn^6W|k7gfy{SZ06Dx(+!$heB0vXY0Rm7JcjCvdK7IO>@x|BwYbCn*Dc+@Vqj6Gv^lw;x!A`(PwEL?g5PY|35nG&qQkTMl;%Y_f6{>~kVpn&Z6xLQkI){<0uCj|DdK*^L&JTEYpB{tH0h?zN)jlizRzGA4pufrjJ$Wtri2UsL?fHw`9`28zFv-w33Q2900c|OeB|v#d=KUpPbP25s{M+Y>?6`wB?l>b!sg-qdJJzroZ&kOe%=7;9`*xTKb|Rxi^!M(gM2JLB7(>~od$0j-kC@LT&YhqBQC@+c@%9kSn5Q_txa-7^3in7G=Q`5|61SL+A1lilC`wHh#y6cXfy9cMWWuO|S0By__cfhhMj!+YY?8p@3g@TdolQYH9J5!51tq14wt5wDWvCNQ3*``dp{wL4Lyvp{>L`(onpeA?<|Q4LKF^WL2w6NlZng^#9I~UjgJxZVP%%S-@=8);Za+t=39EX!@}{oZ0BsP8M#VKau7Zq``Xj=N4ze>VM#u_i^Y6ZcS>YfJd@(f#ufQo=rmSj1(`$R5qYdZimWo~}Q=|?B8N0Xk-itF#1bysM5i#o!kiz#*{^!^D>u+EG_T}4GjWRq0Z_@Q|-&5)BU!Dn{>t9}rqZIELbM&C?X;&tzdU4l3By&xGn#F^THkJLs;2P}~fBrjBtj_@*n?1jqN2CHJ7Is6D&CElVPU;(L9VGX<o$;_U%<yfr4K-%Vc*SFo`9z%xw7zPPO%>P;r)@gTmZ)l%C#Tp@KqlWPn$g-{NBa&j^?W^xb$~4>CyrMbQN+U&T5wuXk_~!BCvL39x>YNx)A!W(`2Z(V2J;E&oGgK7WqiBx?e7VCZ`g7kzV=E5%(0|NAx%mV?Wmiw@CS1gE=QG2sfsykC54a#(I6^8_FP@MqQu4p(j_wr?Ec=30MBmLkxY-$D#3_SI(H7Glk5=A6r_q{>hP`EuFSqo7>%5{fAZ%ubaV(7+Atu?RKt^7;pkLVo0kEjO=h>7CrF*E7tfRrW-?{$u%rM^PSgS&Sw4F9RK6>Ko=rM5u&rZ;Nbw2phKS!>_BQmjeIgo1y_HJ#J=;5PXJ9{E{-<s#WT^+A;h>T{?BRa{@)LxGT=<8vdQ3eYA+h94Qq~~=es5{WR+WmNEDvMLgb^_*3P0cKJw`;8JdYu8W*TCSmKKq&0~-miEE#o1o0a_v{U6Nx!j!h?H0=}ymh)&>zd|=}Hl<uj`Zl7iy&+Us7jYq#AKv6qY+X-uU%Pq?fOh1|MAS$MeOd%|$zdpiT*t?%;?tn&tAgpc1S~1uQ*OjM5Ze!_ZJj6xhvdxKl0WnGJSZWd#Eioifk@$73`me&UkjIX@0FB=N0s*rVl?2USAE@}BgG-cj*Va8nkMH>HIfV}y`qCyEoq3!C1nsx8lQDgmRAbD{rx63!n~Fl_b#JKB)>mY&K~AyZ3-fJEc<RFabUJs`b&=LVr8*waU(L&IJHe2ebX6c$p35}<KwV~%ogy3yPA_}-%?6&jNUizuFz?<VbeT_=RDv)b%dX1$~k{fnC_0hL`YbO9v><IO#TTITBqg+K(prUES#by%r!e^`QU?Ea52QvJt&SyPj`s9%1fdHXN#z1mqMvLn1c)j$b#@O1cRJdBBgj?(zzdNCEU;f(7E8_bHrn=EsZLWa7{+6Y-pL(NRmxESxROVAgnxKEEO5$Mo><FEZKMZ+f1=LbNL_MTKa7&<L4cb)Gvs?ml8-yPM{d5!wn!=Nw!q60WZZPREW99>b&Z0vr(!{mUTj%IW<FcNI0T{fLs@nk*Q9|3~EHQmSfs<q1#g{=6IX#i|$dR#edbwl|!>lC3@yzd{V+`r-p@P9aDEC+}H#u@)O9Y<?RCs?YUJKtvSH%o)nwmm<BWd%e$k%??0QAQ?T;QYDTiQEK@h&_f@^a;_IV!s~z5T14QU-<<pVgU7)~`o2HvC^T{n02_8-9N7TWDHp-K_+De_f7O{oha~_5jVIMV|<^N~Mknw|k;bm42FT*UIRbx?PrtI#88Ubw9aDyt!S>G2WD#Wo?2T&RIF}g2ux?|Q@K=iOn8q6asUedBIdRtm@x~+V?B*HM{p_2a9sANu8FoM@@a=v>BN8=f)NkOM9@4hw!*;dT>N(%j`xIGnPVJqR;3?A)WS=nz{f{?Z+`3!rU4etBwVbiXb8$fpwLRLY^b)W*=$5M}}0?j}u*z%B}O12|X%>#E0>({Z?bW+R3*ZD=KR31XU`^xUEX6UFK$Iz<;@d2@Ach07DUAO>{Ffly7tU#fDj=VQc7)Sx2&O#ZWp~lTh+#pL<39O5!Czt&)>8ir-#<f^t9ZlB_d>l5?qz#cU!9K{liAgHZr+<GgeY?8yJ-jT+IQpXG26pk~m5gd<#f`$rzGNt}(tMKLkaw+g#uGq>MC82ZRWF?m66Q_XK#2Z8fi;#{SjSzn47x<v><4#9anQkRiE2YDvFD6(l^7Mrcsne*UVw}UeWH>8lq)j^($La#9#>?}XOx#?NsNfIg{DL$)OWxb$@H#6|KqKys{_(2q2yvR89GLD1#*Y-%%sH@f<Be5e^kFG+!fZVSC_>rgvU&&*lEC5m+N+w3~WHLHf_EeKiw>MAv)Vs6K8bslHk_^l9p$}Yb~Vpgt%=+lxU<MOZzOk{-7VNp$=+587=mnw54<S{aDkX+V#Y3xA|V9>PG|yHyk^5wY3c-E0$R$M!)!#9?ox9FXFjEQccUmifrp+A;b71HaKoHH>>O?-oS04dgE9JFX56LgY_Uuh?+2`&X&Di^GF3G&w5==Bhoum@ERrFd|;K^Qf6RdY-vK%frt~4KjEr(3~-cNRcfHThJ17nY;^Pq523q#N$-W@@|qb#o^q$3sjONvK;ZEQ{<ymf6tl_$pMQ=hG1D(URZ#SI&dQ5B<e?TPCYvRYq>_8ovo3-_nH+7R0eYPC*|+Vv%R@D~R&~8P&wLoMB<&<^)~ZRpgp&t+ynMdwTVfRGk{1bc9OtWfrDeS;9;ReSrlO+~Z4B=dL>R^Ti&wX9*wr#r$?Dju=sJ3xilIOxlts$MWrlL#!?4&dlFO^xNOAKd*U+A;BId%Tit<LSQ(h$fhXJ|w6#r!j2)LwpZ$wAYKqBTI9-ykf;&$L<nsLS4xZ4?odfn_AB4e2itX5UDki4CL9xdPa?vQ!bk}t#Zov|GR7s0o>Swx*YV-eN5TRLibY0;zBm|7s4!A_(CSF1%iFtx{}dHFhdd~vpSz6BJHqOKL;Ax7{xicK_+F=yA{Clc5l3k*_*^pu?=+OCM_3=^NDI`=omngESH*Lsdx3c;cxX7;?Xd*l`O2FbNnGB7XeAe$4X1ait6YE%~N-h7@+69<B<6i>0VjCW~=mGNN;tvU>2Q_G@zqQPUhful1n1$8|2+IV<TB2Luq%;aNu^5_Cjua)Aw3|N?Q=UtkzlGi@bgp<p_5R9<c>CB@9NS1}`qUa?i%K$W=1FyL_yDT%X>Ejlp0T)WEJ(-Dw1KtgaReKLX*A4BtDZP|T;-k~K-Be2#X{T?_wDv%ME!4n2UV__jlPs{9xUu_(&`dPe>Qs>F3bKI}atsYLUDiyP{Z6geZY2xG=F!<-7UccbtKJADO5uU@39kOSrBf%A7Ct^E*~HmuiFu)m0WZT-=V^#ohrFXayC|YszL*@R$i`!vW|R5JMpT&sSNDubFGHQaFZ96!iO62t58bXTVSRS}Rp<=^@BZXahBRTa`czoLB`bizhzC84CvCU6<La>w>1MU-A##VCGNx|lZYbua{JJt3hcUlShG}L=kHWBe+~Y=`Ix@r<Lmsb4aNGQ5>)j)LsO&cfOHXODp7r{9ycZp55oI9ohIu`4#K?2M3bwkXXUs98T}c>?YV25=hJw{K)9H#T;Y40IgRuIXCCBKl6PFNmH0>*#G{5!Keb8;-3oZIOF1gH7Jz5VpG(1}E{F*mcr2N08%pcPRDS8Kqva-{sL_JePvdO$%eDffa)4(`mmxZ!(o-UUdS_FL3@yKb3M<jyFchna>eN$AEs^BEUGF+I~)}KQXXt;`0?i>f>^~|27K5n4n7r(f^V_Hsf73-(R6g4m+xPrtE+eJW;mFw_G&*0u0qu7yc{0#!CbTM+hGHbT;l}|$?Fz3E~;`r5Z`KpLxv|2%idgCwo_9quW(`OXV#us}4lY}@+l>Qr&qY)ghoaY8%IDMoQ`nRn?oV>34lcRMeMIRB1^|QJx<Hl%_dVPM^lubr25hRDl%dV+{`Q#9#BqNG<0D~F(?b)l_@;TWmT?4|r>?O|#jzcn+YUd6Ls_S(%paK<I=oA5@OBg|TVb5Kg=nj*~PNZtXQ-0s7z0zHGn1N22GBloU6NtO0zYI6fF`>Na&vQB&d`!~>XdBPYdjcQ>$*%J*BZg`}Z*h@&haqVu7lk;cnm~tY`ZDd>&E&k0gEmA?!DxFifk4sJRs!Hv<;v(5_{n;%dDqD$Ew!&xj72`xuA)y&V+98LgYg*<%M?*HrbuPTuKQd}ktP=Evab6HZxJDANPShf0!}`D<)^!XzU0v~7d(7tZ>#lX7WC;dq>Y58CJ{C=p-Gb${Fv~XiL_tp^AFvVm3}v)Ppd}loNQDvFK0qZrEW}{SO@cNzb7z1{%v*WoSdcG8J+A~oLXgi!DEMB;NnY=hPVc>9(UO(K{-C<=X}L~(}nAqc)O+cNY@EfoiBCvr4Qga@#34-mUHKj>zykq{+?wU&-Xn{8a9vr`c`6j6}N8FfDPf#K`M@l2s&z>jC5Qp>U#jzZFeE|7W)T!E$$mIR|;~??d9|B!@~G1#3uQb!CKlS|CCVxS2)89XnlQH!)L#L$N4`KAiJ8AKXkE;n^vXW>_|vo{O@Ifb_V9b;IKGy-m_L{xC0TnQC$Gkmq3_Cosa7nzTAA_(zqi<M<6jIg`MF5a&j+lP6uhiH9(uncnm?HYwA2KY(3s1(8a+{EsV$t4*Cwll*AQ2q3Na5H$em$gaVz_Pr&-dgfyA4)r4H6SCn9i#*Xl^BsCQFAQDi|-Fk6TteFAclXao+<AOYqd#z;*p0M#Q-_5P4l)!py@9SJ*mOwA1MM4jiTsgQ+B=FktTybdeQ}0THi&b)6Y2k}gv1x`Xkr9x)bM%~bJZ(cAnlV<yA}ks!jPp`hv1G>ts5LyQbT6%rH`LW~yW-->5UVPYf|t1Cdt?%EQoe?ktNeDR#}|sRWy)XYzkFi+IkBvdsq8M}ZN|g%Iw3UHvheSf2FfcS`MfTt=6V=^0!XVZPepmndO74cieY;6=~H}9>tC{G+~&K7inrPR?x+c>xF73AWru>-yguFc8CVg~z8!iG0RPyHO~oZr3N6Z~W7nxFPGSAD<jih@!hj^5C=)ZrOo1B1xeV7K{nx*L`|B_N^Ovt5*Hj!cR3=hv0nja*&y#O~bF4>ZHgO<RiQ82=fzuL`l?kZoX<vkd^UhK?4N;$#>l5x6?o(=Z*A&7jLgu=(L078zYGYZF@UqFnU9~rAb2SeaXcCBj0eiuuyd*sT^Yp*8RtM!6FH52C-?U<YN4%#inXW@2BkS;b{7OSC_@^^QB3PIfS#=emJw&j}k*XFPB-Le5>F2ijlkiErz|=FMz)v7m_c;lNoPYJ_U}QzO@DU}0ams*w+x7sO^eBAIG43$Sky$QG7|`|Mg8<s#>KTg9F?qG_()tsOs7qd#)%siA=NRCXPFi17%JuSeC^ZIGAm#M9_3&MCQnyzlT4xFN{Qj`-75B?mf(<2{YQ{F#!&dgC!j*><wDWg9ZC)%<lV1J9WDd&vZw(*4Y@hS>_0aWGyCIu_854iF{xSS0dlM3<2tWR9O?6a_E{aiyy8}b4*T}K5?-{UNqvHK`%3j9Z?qepscUdvCUsh0Fk52xQ=U$GwRpH&SD8h|4!1z1zsk~<7s4`pOLKO{A!1Afgct`~+`tXV1Uy1=a)w-@NGpBt+go3KD%2w-21<7gy6Cq9dNBxDS->kKqaw+HB#35s)fbhZ&7I~Zn{^|8HmJ{ja7&JZSrp^p;nt*uB0cf~Q+U72Os-*$0{g8jt`>sikv6}c&=x1kGH`_GV<#+wTn&3>L6j%ub<;Fy<^kV=%e+_3IOr!@=5Qw?+d8E&jqECe>#nfDu>2qzFa-WJ=J^&|rJlgd+nPhD1MCRMqzkT`kHT>~%rN6$cR9}yO{rY#3Dv0{?m7$;IS@rywRxVM$0h`}#wmF^>8#BC}xc`7DX5D4~H@~J*42UXVu1~Sy?X(d5fK0hjb@)%4auE7&W&-1!^$Fe}On<tWUY8`#|JZYZTS_j3k4S-P$5u|8!8!B)6V9C88>m?C-FCscytJM4^>4@KytL{U-~8u!&hH=h^8J(8(?*K+4L!Vk!ybI=K7x(6|D^%}dPC=*{M^!b|MK_W{`Td49>1Ozb}!do|Lebx$A5S|U{})G?;n*EM*+p{{jVAQ;_`>*p(H3F{jM`>?E9a5`?q3(rERO>Q{)3)ZZq+GSOD|(PeqkklG_;I%RYEJ?`gZj$4MKO$acQ?2rl&E^QR@h*}NS!q{mdUGcG0YZB!RfTPWtb2(iK3TC3J05|SmE>kxx=UwT|^*2Km?68co+4X-}PoPW+4=$QbaIx1;gI?nR%VN#b?w_lv*ePNo}`vwG*^<U5RZnWlIG>m0mOgO_6C*Gj*lKIvftwxF_=0E|cxXXl+7ut0a%qJ8y$mlmaZ9-Wy$`l)LSxy<1@F=uUl&qiQ4O0;5DBakpolmLBA*vtf4{=p061u1#@cP0NfaO)OHF``Fm%Rq}5mcWYpfTmjqCg_vN1oKL`|JwIbWASNbJTdi{ClWzR_9~xGt69`r#Ie{5_26I?Y4)wH%8ivF?qy8Ez9ZcKlmwg#v<7>f6Ad$Z~NaXwgnT#Nupc~Ptj{EUcD^QHsoN->QU_b<fU&Z(a|{DpWw8H*qmOk&A&UF9nuX56URntEmxAx56<Rj$Vdm<VfC@rk-lsfnPouS@{=!Xx}`^z@c{OFV2TWSGXiV4vE_}LIG(IvswBwwgbNR@*Y>8yV2XD7%Y>f6mQY0D0|5%Ib=KCk0dt%(5Fy*+2O$!L&}2VBO|->|?}a7A2ZB=X9ecR~`d|I7u35<7_t4g*5{tB8FLRWp4mDW|OIWB6`m1-rWtvhoL+(T0Z87t8pAEE@8CG>f8k+??VK1m7-~6~W8?Embm!M~}mP{dJ<O@_^g5GCC)UXu@?ftLfDt{m%+Gi2bcwm`#+SZ<5#N(i&pAdG63ey=8yA(mNDD3vRDSt(NzWr`M+iX(g8oc&F)Mk89CydLuD&?^5c_^&wIn0g5cExz>&S6$7x<cBfMr%%XLo;ulIXDRu0v?7*@|d*;Ix+S54(8;wD^8CNU}KQwXfZjUjgbgfSL=4F5)p__DTX8;x#;GMV*-EyWR-vid6>I?sA`B@N<AY~slLXAKf7-@ZNc$y9;f)qKF=L^9fdDE1%WB!#|_Lr`JSu=rI-Rd_u(uKgpSq8yI=oUlNcEcyuj;${y3zbeEUYFqPxTFn^Y^b6y6ZgW%x*3&utVn9ID;{TZnmZU`BdsYRPi}{?VW>%7+#P%Tx!f%(x<kBIN<m_FvrJ%Z4dO)}bIr*m*D^lBFk~QN<$Sxp;anoR1^E-X=L_Tt9og>guLp(t5|0FvWc$_p7Xus}S68<19H*cex09kqbk&o1kU3Lj5x?szY=N+z_8^(Cm`u8RPJ^>e`~c?yjn6uAg0|iEoz!w_L267QE(9Z$_TE{;3`<xy69KJdjh5u|QFR*fp>-A}(uD$GsUN1n}s<KW|iOdEJ70kP_y~a)WBzel*)M=@*y)UAs`fA0oe~PE{=DXJjBs$6tm%Q9dZ|X?16yn?+sFcToEw3Aas#c0$F-U}uB5#!;ZF7G&SM=A98b(zj?+&S^3miXN?oqE(56dI(>C6(@$ahB|R(92zzBpr>Bi-kf%MJouSN94I*Sk>{a^KZxpXv2i0+n^ts^tiM#Z#lUBx8&Dl_=v7m*`84!@=(<@h^+-s>Xj57I&Zl^qrad@@Rwi?$_ZJhFV$GfWthcmxIhJCbC2xxHZ^#Z^M2@ut%`>)98hBpz{xMarg>%7lf#__vo%<rw)>irIXqmD8>bz5y_HwJOn5T)2d-8tf^?v)lX-CiVLm~R|q3-hdHmS!pZ`*79{UnT>WpjD>)9dhMxm!fU3&aAuzDiR?DD|l!-nzc6`tl?iuVrGbHeHr(J$T1dJ(Ua+Mv|py5ODYj)@yN2@1=aYGlky<?=d@#K(dJ>@wehW#tQKi&bz#Wm@H-cfd=AUL%@go--D0O7o7kYlZnIEwF(PlZO09ihu$S;cq5H@9BmeXN|$K9EJ9Up2D={IH54`1^t`>ebX`}#m)2|Z!prNXB>jeInZ_l;6*p!|y>Zr3zCXIlN=g>QZ}ck0&9sJ4!}GHWhNyK$G)$0K@izVY8F-!~$qOTkX|E)8gEE$n6kxiO7SaPzWcoQ3#w=}w^*m^(4SFZby^W>fqrN0!Mnv&1?{;t|DCR!QKeqL~8&&0<l@;M%)1x!9rDpQWyR_hTkO+Y+w*igaw}Qe5qXRoho@LQeSjYQ{df6sAJx^9GK9ytiN(2!Qp#`4W+%=lW=|=PJ#=3ITzD!Q%_`)r8MUBV;X_mux0z#Sq!`2LD_NBQ-HV=DW$v4U3l+mnkb<3@!W>MEzRsdGA{}`3YzT3LiAUbyT>ofo?ysksR)NzT>%B`Jq5>SANI45%(Y#ft<2Ft=!tE;TA@Li^~f->Tm@qYD@nk@IQB222Z8qy5_gLZoLV#0H>Ua4YV>2~CJe6ddw^Mjyj$9JVGq6SW*+O+wp8=~am_J4D(N=@n}-PRXo8p?1htxJUtockxkfYPqZq-nnniCAMU9S<v6%&<;>PQQi!m)2SDAku3$0D(Lj)I>!N9En@Sf)|XE=haC2tS$of#>-YsQ)FoO%*s211T`8=m5NsE{nU<$^vG6YpC0G0L$bYrf#{l!{Uojb&@x-WE-wbbgo#t3Vl*_-tP#;^Pa9|}5am)&rYlU%gUVtXycjT>RL8kS#_XDcu<2%XNt)bNa4D}M$F<&;fW;<Ztvti<vQ)P~S<K2k+|22TFgh?2z5PlaVPIC2zc9<5hplz6L6*TamB&b&oYr-@pHYCOH4s^6Ex-@3G{R}ttQ(60oFWt4zDB`eAPwv2&owwDRyt(|K;PJHkW<h0V9QoU&gJXY^2_nFzUN`OZY6vF$@SI-UzhyA_7A`8C$NWW!+}L)M{U&=Gbu8j-Jf*NW|8bNV^B!`0nKl-p3RSHexyr~5jMnjbjed+ZBaSPeg;toQ*`mkySLL6e;p&o#u%(EOJ<F*+Fin6t%@Gl{;fa)1mnO>I1pjx#j6j0yaSkg%z?Q4eMZ>0eqPd?7QPicT|^v~{{a0iq9@A~%4)N|I0Zhv`Np!#A)p1$A0%D}KxB#LO6)-hPvvohGEO<f`~{P%o%Qb<4||yKtPUAW(y2#)A2<zRMhB;%UIo;UfA-+95fp6_+2rCHC}-&rSM4|t@-JVvdPIDWlm1K8#U%P!m`G!G;<7hIsi|q#AwmJ-f*fTJlJ;saS{|F(yQnQfz<7v+lV9{W2k?b@G**h*5*5p=<M^^cQxGu)hU6mqa&xV_{pSG*#O;9P@=ib~_Y2YGFm1m_%zGmp!g>|SWXBq!t`WAZerqLkP&@o0gb13xz|IfFhRTHeA1>vWns_LR?@-loU&d(Q=$@(4NWav>V|52gnE_O(CaAM!l5?TK7EdM*kdhfGcm%>|5PwS8nxw@X=>R0tWsvGUSxKEij-0_(F|$B~N#ck!!h2nZ4F|<ImaS)^!DsXDRN<6FAS9ePjP=CIi%1fy(emUK_bfo`t-oTQ@6gW4vCmnpkYMkqU98rt!7C`Yq*m4yK#6M`L@v=|$|$mJE-Rae!0DA5dISoikJn~~ybkb6on2jy322t()=q0|87N@QN!-!`j4PJM<+3xg)Ln_-fZ~Qcr%{6?|FmL`1x8E`$3i;83bfp9&V~pEcQ8AzSU-fFKHD7(CA`ch`BBY4dY_>6$W3{)t)ccV#Jjd?kV6${$~XXt(kUZA6I_li=fPJmuVBe>sS|<KlXOUeB{^rMFbPGtW`Nmn>2?~HYw*@K7%{t>)UMvVoMFdjgz!dyt9<oroqTF9-a@84`c3*PhvM=4_J?NZSh@($rsQ7!hqNma171(Hice3;uIMbr+UZ~u1xWeI)1w9D1P2!c)Bay>BTb{t<Vx7Dc%^u3f7XIeHA-;<0PP)*^^&;QNC$3@YZ{jmZ+8N%*K^!A>_z2gLUCkzwPURkwV2ppfDKBDDgV9#4uZxbR=P4uxoKDK=-FlP-8dk`sr^tvva2g+uTVSc=jTi_U<R>?*U<OiCORmKsGG5ZR6QOpZKy_1ioF<tf!I-Mq|{$qdA)%!(GGg4Zu*R|+b*9<37mG9OzX%3ZEvI;P82#S(H)2ez;ztIBaSh5nXl~$d&#BZ1HOP|L(g3{R`@$YDe{#l0;zT%mrF>;J&m8x;Vw)uiAM?6=bxNq4)#~nNd$73F>C}lJFiZ*MANw-U)rXqr1?@_d+iJ?K%|Bfsh@n-MoAKSqxMJNbD?RLxVF*Oa#~!?!@(X*fWG$n9n1Tl`S?@|5*{<#)Z6EnKIZ(Ha=bGDaca=#?<Q9EDw8~v03}NgjTBy$w+aqGB$LK+ex#ZP`NdXkb2Eo&8?!OBwgm*w3mCzv&<&mT+|Q_9*{L>ufd*;3JZ?+&)7yUNW=Vtpo)#!tuv9kyG0*()wW*TG+6;+qs+q+MTUr-rX#~2e&7`-?!tn{OTav6aFR7Ylr^VHXrO5lQJG$%<Eh(qhQ@;>91Ll1nWrKJhTvAt+)SD)c!cJk9TE`zcme!_BLM@dx68TFmnMn!$z%ngJZ@7LjOq^M*%<Z&?$iXW!El%1GxVPOgvtnKZu=Hl6ba&A#KN>lka0fyQU_6Tv*!7I;H~%x#2uIHc29A`{E9xp4+A?pmE+zY$j{)c<)MSj#drAVQfx^cGc{g6(P7dtKA@mVhph_t3@Yd1-0|NrNRzc5zCe390j#wC2&i;5T*%+DWW-9?53WgD$fQ*p6^VISs%a>SY4wmW`QS3s26r%)3Q{_O@YqFJ8gCnKDuwZ4nqhXm>T%o=NG{qb%xTe1zVaP;*X|PCSywGFv6K(?2F0AOFXW-!|dQCGg-%+}m$f^}t0RLecmeYSLm1KXBf;5IkN=Bzall6i9qDd)0!8!oqD{mbVhLZMlx@s-Eb;e%G&;eGzXO3@FF(SwQigZ44oB7QKsHi`gvJJkBTYgkWKeMKO{PoulzUmLIrLXlTHM^N!%APIp=aS?AwMC$D8(^3RP1!vAeXjkoJ26?VR5ZW^Zz#%ltd>6|1UHy}RJ54U0>Kdm#q1hmTHf<wT#6*+vxN()m_l=MaegnKqY#s@5=&`rS@a2RbsWAETS_;&Vt1*nYLsy1@f=${$HezC{y@|qht%91!bNR$Lye{^>liM$ZQejb%pYv$0_}!3w;J?dxWpwM<bug7ko?gCr<U{i%WuEtXREW2&1NSnB4-_oXqzn`gf#p0S2y9~5%l=gL660<>L>>@a|X}u)Zy*G-3UG&T<+H&t{U#qGvH&wo=nNQ=O+J%roSg+1MtABl}FKd+IGb#AQFXMDZLarE0)(uGK-OBKYzJjivr8XL5d<1r}A2JfSFf-pF57YO4@QMVDXYXf$ip?R<qe0au2})x09x$^{1E`?Bv_bf49<t5D|xxgRwl_m{8cYITo^;hJ|FH2*YTk9=>T_!105PO^FQpKDB|9$BJ_Ktwt?6^9hB7%Nd_PDA)6@WzoENCu^%XMP<ykK{=ySX8K@RGT4oct-0j#2xd$qPt3e4qBy%C3TUK_s@Pbu|7y=ITc6B*@+N4V1ZhJJ{EQY)P`c86-*Nb+{SrJn@=M~p@GL7+)2RQ<0i?ijT_^k)8C`^$F#YRj23VGkkitx<@}`6Udo>%DW;-~3N<#-yXv~iKh}8Q1OiX8`nXFg}Y}7WV!mMbWTg;-?za{Y*0b>NXH3~+lQI;rD>rZ4XUb__S_^1#Oq@6q=n{3dYmvqw;<dG!rw5ImZ#3GI6SD~3%N)!h&-*o}x@HTN{i0z309gGDCKvmp{AHVwa=~KoRU;nR_=;o(*m&T38N%7IYVfh6+0VC1wuZ}?Q-KIrsaRN$R3JZ#>6|GmO7NUz?-EmS_TM6kLMzXrfE`sQ7SWP=W;Msk83_b^Jo=sHytn^#`kST!vDhu@Fwd^DEv){MpFLHahKZ3#}L*pnUwNVDNr9hSd<sq5(myppVv@XX0n4w1w-niq8B&Al?$?aIfYP?n5t}@U2&+pq|me+}l7SZ3kj}jpgJz)%GpYFj1yggz*mpFHR`bT*Me#YBFG-ICP_~Nb;KPucKZJg^&A4uF{I)1DyXP_uGSs34R!UPg4YLW?~3SNCUE8N#~f*FAjG_Xkmiz}R;igz{z>2S<mAr_RBCfe#%#Fe2=I4zVz?1iq9pA0?n38<q)Hfmn&dYYGXSo%CiDkEg^@VMD7JaEX4>JFN92|~pT3Cb%;jk*0CsV1!I<;t77Y6G-EC>j;l;J6AhO6rdYFFMH1tQa9Hpv}Mg4rYaeH1NgL9J~UjY?-pE4Nb4@eU3JqqgyI^rA(1J6lCn)+Iug~FcI{zOGU)2LqH1OKlz_u<FCJc{o9vsUp30`5WGp(zkN@ow|{vie6D|aEsj#WW6aTmwx?a0tm?&G|B%cz0csWxI@(nB2ZL+0Tm1R&M6o^xbZqwgZXS^elvvmeNj5VNSvsk2taXsw>vqP&&M?Eb(KghWE#noBLFN;6D$x3>K{i!jH=MTVG+UyoU7nm`Ljjq5qi9BJe;w^R#MJZkEY<<Gpqw~fVMGxRPiVnuMM*a38J)PX8tYcAs7~Kg-{%9IOc~54q;s+ao|W<K%D2BK=)GafdHC8Z6)?w=CWSO9MYN-C%EBMaQMepcGNmf!td$f(5=4Wj1le<S>538?7f6@PD6so`Hv&AnSw}KGN~;7TO6lA=luoikI8%@+j;X`9X1g-`Heob!=Kjf_&(P5!SZKq5EK?0nZiS;$Rc&4dj5e9wZk`}@u3kJ-KA6drvBQ!AI5|-ZbY%JH*;Dzh0D3m*(7?8i86w3eyc;5ZbJ^R_*Y=5M9Q9Tz+4pSkyq$slaQUCQsgR`}e1?Nc^00^h4aiRr7INVq#_BQkc!b1~Gf7#80QkM7AzM`{g0eh}EfYq>q$vD+tM?cYRq{NBz?o@?Ia*pox(;k4ys~7}8EsbfEA)Rb?+a7fqSLff7+B7uVf_l-yxEj;De2pYw)TclVO_+9RDO7qN3nH1(S7aeF#y_;FB4HCDfDR(*d>Rd400VGtBOy9s;>&B;}Wo>cu%<z>p*Njq_%aUARLl2YfJvj)AOK&gc36jUj!nBZ!sW2c6}{e(!Ezw79LgJFNo2An_l&GgN_u37&|t8g=?CeH`PcosPu{sVzs0pCYO{!ENOh!L0MiY{Py>o*a-7lX571sDv|vDP&s>;qqQlB<gx6#jl_Z3V(BkAs*9DyuEmYWK;zUlar8}Rm?8hOd5n+48ZukJ6YgqGrhQ8(!7+N@yt_iD)rL*;AfEGp|I`tFo+;=2L1DT({t_W!A$okM05JI{OlX~&BLK~sx3h4HnlRVwnB{{HYQe=2OZT8SB0b$9<|;3V4xBBbmR$;^@?Z`!6d()2#}Ev1Vu_UEg-Pdrtd(#>2SDe7kIxa0xwbT_K*BW{v9h6MQX@$=?PMvLRe-SafU#6$lp8@g{jp@<>2EW|?#$(Xcx&mmsf?d@L{h&X{$5HTDLH{+pbj^HWF^^B#Rj|-k5D1z9;@@Jx6MYWGFjFMb>`Fz(IMf84gzvrNJgeQAv35E(OQma(}iwNt(fC&x-Ys%krw||Csz*5HkIg^hw(`Xr=1!WmUT?sk#J)Zq{vSoqn5W1D75ERU9{!^yL(b>hGQDc{4ej00>A%kQcl6jH>(-R+OkaDfZtd34vVjk+O2kY*9{P%vz1RrdUt^WM{b&Ky38lHR3vybr5{lT6WS<G>S`->?pnkacF%bjR)l@jaF+j{Aw$Lw_Jx;OJ-iIFbXJW;k(si)7it8sS;GygC}(|Nl&BELS{*=T*vII;$mxz*V*$~_E@?22uy{$!y6A0b$?3N8@sbF`kcUe8SEG_SUBL)mx5@eLB^-@ss3rxSvb_7+5M*01<0~ojqvG~djD@X)XES)TcV%V2WeGysp5!y^aW=T`vxiN)T5bT{NeEd5CD(xpa34!OrV2Czp<v5HhAP>PNHq`KHLPF9TGL4_7hmTWol<!S`R*&bx0<1&avVdi62u3@mfbm<)^*_mK*GfE__6|p`Z@C6IAI_KfI16hfQA}3D{+G?StYP8o}OIx%cQFczZ=(LiFGtxH}G-TNRu{1!UX#u?<OXxK%f5ox%BPo%J=ZHDC6jhk{j5?msc{XofS6<C;O72$V&4`c0=B^(iu+x84{86o>#qeI!Kr|X#*kp0|nMtW?>z7%`)f`VY46HA;m!lvn8qxt;C))%2i@i9OLb<=z0M%BJ_z$0#L5Z7)V1)&v{&tIiFEpjwLZ7&K8;yl~CUSV<gkN4*id}s;&-5uY{6|$z<pl%@xQU$}^J|TL}78y8co9o^V%KuU=giuMi$HrDCT6UtO--RWh&v#oDy_Zv1q!+=b|DQ%#)F#Y=);4@g>`39q$~))V5k8BwB<ek|>?==y_xw1zsU0cEt<d(xK9;rC-rhicaox83G@jjA6J7~F8|*wxlHkgQl{l^FfvS9&<VUA>6s3Q09B6DzW<kA)25kJ#Y2(cG-EpLheeh3buC9lV4~atzjkBq3_ToH|?fdd(vhkUZ;kHH}E`P{C`Ic=Lf(ZcCYgjj^Q(O$Q=QME-=U-Z8*YZdIv)@*48dJ+RTyCp?7i_9eX+j>~Ii40+0(ex|Z&%>aSNANb?$E>O%W4}AVPqQp$U{8T~F-#IHU?vRICoS1BuK$1%CQO~*v0%dZvi3aF#&S&4Y=PnP`=vvkF>OAvd#FDg=v{|br^%71V@bU8bvTun|pi5pP%yFEr=9QN9s(6@^A(@JfO0+S&PY_`g>n~p2x?xw#P$jEltD@`Zbt;Aekx&*X8<!c%fe*uCzep~xZX?CblUzf4u8Noon<~m1wN81F^dAP~-c$USB_QCE;=K_aMFWYLdw77V{)*dylWE2kbK`Dj5bAZaYlw_xHn3V%(L(Ze{&}=~<GVxVSxdeQ%Xh|h5L^V`>Shsj@{C1P>u%|&>7_-FT4QQ~Yz8}#3S6xg<-pV)m*(Z`<nhJX-uV_#IEuPfgohZx<0v-KJjR?|gP%xXcPubS8PZdBj%d3go-<5*j_Tas7;6GF`dsTdYAFPZikR8+#_o|<+#4j<TFJn?tb=S$oD#?>Yp79KuzT})GEE!^vQj+7(lXwq9ahGNDYWV^j7=?z?uiDE;RcS*xD?d!)NAA6MTt03yEBuI;mM;5JiS(m^D<yz%AI#<%1U1QL=#Rf14A&vVy82Y5+GR?u8X3Vm@EU(d=9+k;_R}_z^0E|kOo{Rt@dOl5)ODbC|2z~1YI|@=ce>hGKr5)=XO&qU8J49In&w${k2d7|9A;*!%eclV&cZ`A3`(HSgTV(rYpz>R>(0l&~#ZdVfH(<V!M?r7@J3De_4?CTd#T}lqiJ<(kHn3>y}QPP+Iu-m}C=Yt0m@zE(W{|Po1YBVjc31^6a9BYWZSvoFW^KZJJHyCmT^^3S8YYCcO-G`o7Qy4<sUcZ9jCovV`^7^;e-c47~f3LmAS9$?8*K374z@1|uHyFrKvC=8mh!KBSw~u7}7SZpxUtox7o!oAT?*WE{r)IvJ*!B|Qqm>T!=7dFsdzV+?t`BEfC*o2_?`^r5of94tMh&3e}B=kZ>2q(zj0z#HcE#1SLU{VLe%mYy-kh;}7mG^(*<X&MSv*G#7?s)Q4H;S9p+bCw*VyG~p})X}uBaMJwNQ};o)fiJY^>$v1HOZ8|y+|cl7wexG<T#@qsnlgV(8>HwRB+AN8pAz*<5y>X=cJa-FOilyij9nJW&Uw0AVrUWYNyj6nB_5FoF5gjK^z=<pO{#*E49jp~UR!?-Nuc2>Qn_;+jMp=JmioAXj$i!Z`i^Ni$yKbM9#ho7h~NqmJ8TyLMOLoEBRzwAZ;WC`w(&OzsM5vA^~$W-&R0GSk-(h$_KD+H$K|Ucj?rob8S0I{<lCQI08O7!JR4u^0ZbC&EK&MzOpZoyymFo!gyHm&R_Nch266Jb?oW=^nG}6QEY{EJvWy#}Me6nWT~jt0y+n{49xuD53g(kTl#+}n-T@3|?6+sHZp-Int8@(r^RkybBRCGpT&kTrD5$R2)qo0AXrWUCkS<{a;e|bSZK69&COeU;4Nv)ftM*EF-C+hgWy;Wax=kSNqW&`6K*xmgra#Z=Xz(#j6QFH8JMRgA3?#eGyNnpB{k+9R>K%rpnOqd&m}&wYs_DzLYd4egLJryxIR&Hb#RLLHQ(FmuSCuQHTi_?_x#nFbm$cNrPB9kwRJ)2kF^v@%><`9gKrB;4)tDlcA-nE#F-4kKsLQ(UC%i?3pds~D;R-nU_?4gT3i^^q(_HZIoxQErms!xK%aAq_nwmt|$b=?MUhreWYbMfusn0)jPgeTfj6SUzwR5sj#k`yeDV4f0ZDJkFyZxTP{P?%kp>uMUZfA6|Z*gjs=>?A+dVz~CK^o#3z<S(erv&Brl%Mkz|4kRJXX5Ra+9O>jRCT`8*_S?m=fsO|T3gPYL#}tOsQ7!9Z9L!iFlpF4{_9(b<yG9eO#?QBKL@EeDkA8pc{0**t*Gw-ShwAU*jwx$=(V_Sz+5TFHMf_~w+{>Bvk;r)R|acom;6&k0bJn>FQE1HVGW=C{vGH4On~faPX5rvHf~y#cC#ZPeeu7S1=<;y2ZO`n$a&9Nq2Ufh<VJM?P+tOJ8g)LdWB79Og-hd(6di%YkQ8=?1IWp}z&RbH3D*E^D&sK(fv&0Zu(0)bk3bg(JGC$(D>&#o2vZVQ_=KjHPTvF(WDp8;RzCsj8xzuG##R$@kzP@PDH=P%%aYVk*n>zwJ$LKHO|fPMcu&@a!jB8`MDDegF?hnpyL>mdqEZ6uvAwTziCF@@lokm+RC49uHj%(<$8*J@#ZSE}4K7y6b)|(bPQ|7fszgRW?#|J3*739rb!f&|5sR>BtT4_?Va1Xi6QI`csM5W(I^IxM%k7GbCqt~NL<(Nwj_;94#7X%YTCVcjnI2y##+E66o&WNQ@#n;{KBls}jJFvN&+CNHSj)n{R~jg<faLSKoSN%l{0ShfwmcQ(HS6V&<0yvd(Wg)GJ*|Jqo^hM+9xC2u`@5qisN#OC8<iajUi12N-)CS&MEiE=JplY;H#QZQNGY@^pN?IpsyK!9(~>j02?_&}bfQem7&8TG4CgXjhxA|n{_U^7{Lf#$eq2*=%uty~u?0Z4Y(7uE1<tV^nc2jFOeJnt=>$$oOjahKs;7Ms63#nI-84jfTCPvHW4KSL*<DizrwEzr(gt0r=BtfmNy5t}4|mnxsLj<pT%buH{srs>lk$@A{Lj<>(pnvqW4tVdzJJq-0Uq(5u4K9ng^aAj>+vfMvEZN17>QtET4dE#g!T}@E=Q_baFA4&L8YJD=1;;W@d8uNhyp)>RNdz!9CH5EpM#MV;lf9h48|z~_HEk(XwswbHOIKaEJtR!FkwK~hYtd1gR5sKKF8$Mx=ZU%FrqGbT~_OFb)RE^S2}5ZQ7PBU)1lNDT!EC+<JQA>$w}Q_jcA=E*z^0tzE|8YUkNspaH<*GTn}5>mkL)NQqa!d`LublL`{1250g14@4q#C^s;@<*VjYWPwj?m24+nB;rhq$qwGycpd$SEw>8yKHM%H99qtYcv0fv`%D!j7c8!Yn+bMe)ce{_7^xkE~(0*A#c|AJ$OP+f<>Q;q!$D#-~+5qG4$fxp}k)z6Ng$q?QKmp6AGUFi?tmwlhf`2In<W%drw#=ON4G{{e!YW&>D-|TG4NQbI=^ynMntrp^a>}Kga}$S*l>)*GJ6Pm#7Wk*v%UDjNmt)ZMoSQl`#AyQJF$bXGHffu?^r@Bxxb{Q-P4BxVJ;rL{OQD~gVcl%gT$kVV2Wx^eiBe!C6qFkiwbG9P`201Tc`%V4NI@Xx&gYRnQ;I$nrW8|iS*FjmWy*ajV)+1^=<#UR=VX$xtrMAVU;p;y+t={N%a#86vQm9L{`KqMNva^~&sT<imS@%TV_LaH{RV7)x7p@+N^H#VcH;g6rkHh?{onkWN--d+fVn=!hPTr~@B=dCM%CdzZOTFDznKY)bJiz#gE0N+W_n$cJpW_Q1#T(15I!OWsvTQ7Z3gGe|4%q`dT*d&y?5IM>+;fe($~KooAc7DUwreQ=Q+QB-0SyGVow_>+Bfv@@(p|Nt@{Wz-u{;g1n3Q&fAVun<NeFufBV~)_j&w!TG+i@fBmojJ|6$!^?+STYrlU~QXB;oxA(th^oz?Mo`;g4g!H@4tg-KZ^6lS>36{34hEI_Xc)88Q^I-wZ+dmamW=U>ifG_*t?YyV$3LhtJSR&i`;v=}wi_f2y{ATlZ)Q}!i$<DZxz_(FdKy9Iz>mtMkb8D?yk4Q+CWUfOD)_v)5wOJDz|48UlkvF{hAanjXXP{>SgzBiIap^eAzlTX(THSten)iiiX73viP}YAv*Spc0chNAGeKFw-Pn>vz&P(Q7Z?qaInwSFxpyDnQN?vH!Nid&K&>*AV?6e7G%_viBz-2jQRKlasLQ%4QjyFs}q@#3Wr*=N2CWokgpg+V_sYvLee!%MsPXLxz#n$LCO<eXG+(%G-c7Vo|D~ke&cprIEzwWauB-1guNY7E@0rT&n##x<@xz8|jd7j>QPfE;nXtdiN;@%i(FUI5%549|(xBuX$%o&Sh&-^KeQoZeeuh<q$6eo#tF+4@Dv3T{eMB9*qEvrYd?~|9lr9?;LY=45&8e(&Ly*B^uY<5UDAWR$^t+iZ9IzKp@qah<5Y=_myT1Wb_U1XL4am!D>tm&2>RmKC@?|~^Y=*<YM;l`FXYT|gZf~k@q-xDr8xL(_v8iOg?=`Ry{23tZAg%1QMxYk))*9OdS%0Pr{j~|3c6hf2z1U1nXE4~+&5FZFiy?5;83h00JySio}gWp42mr5+sg1yX9nmW{EEi7T7KIpIB1(#_`)eN~0eYeHT*L^n7T4q?)5ov4|@Pxgfj(qdu)@-!CUtEHo%~~>rkdZG?eF=J>4N=2ZAhh?timUvAh-jZhMB{;F-f3HVei4s@j($SeDJo27MC?)o!J@F+=cfD>`T6#{0d2EMk!$eU2T_~xMV&A%<EoUyy62&=uIDf}8rv1)tviQVt>_AAn;NY-*$vISdFJ3GObB=wCdp&g9_Yl><2#s>*RD7{I)IHqmZQbwfHp=VTwSf(sY*m3I;9wreB`2=GmZ%W29Q+(9^_%}`k|^Jaw+wUP^J1B7yj(N;j{(E!+D(IEBicm;B^$f@Dv25j2|~J`{aAF7L;NN@Z5*9I1oBkC+~j!V@+aYFz^De2m0fXdh+cXm5S~Tvu{$Z&{B9qM3><saXq(D)NrVJ2W%nc!GRg+si`H;1^7pUz9=7B7%WpAurlL{7>bk!MB9IHe=i%R99f5g9AW3dgh-a2d`1<Ei09(zy>LE`_<Eb<m~s8=^{T6zhDqxkSHcwciQKQUO0Gh1zm2oxMBU{g=tV9J-EM-G*$VZ~xTp@%DR4u4vO%*;o@b21*Q#q*q|-h#m5P}%`cV6xN$P`B-TZdg2cOyYF`Tehbwm8(7!g#yQm-NS$jMCx6z%5>0-PT>;RT@$8G*-Nqqj}exE%>K9?C4WZ8z?<>Gb=V@yq|SJ5b{UN7oZ3`jcy<H=9v|jJFh351*Ec6Z!ml=W1qcuF7KEv`J;fSMv%62dAsI9_jSNxr+>e^ss`HV|l%TZsASyDdP#$yQlKb){S`vo|KpZ)#!F35ojgJz;OlDbebH*su%|=y7@M3@(l8Fo_LVN*B^aOv-Su$RUR}9b}`sG@)f6W;e_%7+2z5e9=m(q#$u@ibP`*+aKQJlNh@TLdzYPwULAF7QwdP^Yt;~1OX?wJz|xLMoJh<xG4*>gr7xdwGO($eEvNI}W^W*aZ_;dx9nT~iyw!@YSS7PCzuxP`rD<pP6XeBNB;w{CXE99bH3YNIjR5-Qww}>GOuj^Vq_Z?3-YSCJW*2Rn!>aW(54Jk*D#oSS8jJ|H2FhBieI7rptkeh1m@H%5rjB*Uk=8^Eei0JBBU9$52Q)?1edIC!i=`u#G;=gS>^nMsn(`ac`(2iQwyKk0j9zc0gk~Q8ppwL!y!7wpiYj4A<#zylgGRGl`zc2rm~IaR)lt^-<8AVHn0w~+ULsRn$?{((ALU$yRtTLFl9Yh`l)xE$9D!5Z*m>wp8H!30CfK0U(*%0%m>0Ivzsa<2Csn%BS9TRaA)D%@r?(lrf!Zk=tVV&B#u~)_yCi<69Ei+f^LE|`qJbm>J5TIqtwVfJiBkA;DD7{O<F^9EyL8%Y29X&(G2_~}Hb^>^Rmb9nV?zXYKO3R6p(Wp*@>w1bmG1g@)J(KAlIs%+M=QS$R<LL6--R?EP+0~2pD0afRF&h16=0ouj>2M@?KN&v+3EZ<BN?`40(z3Xt*tqAQ<6B#%vnaF)^+YsU0)P&8ktWUSPuXOv3(dT?oixdD?%ZthHGa8#qy}1lK{(e*toM1F6#~S#LV%SPd6gGh#V^u<<;DI5brRTDr&B+g8t%yWE-1s-ME7lNSW&PWC&XmWo<q&Jxyiio5th}LT_rQexayq$li5dX*H$g#?Hd)bQ78BYr$fu^!4oX{JF^6kvA{Lu8A563z<rio;$w7y7N09=j&TrH3yJjXW0j%T;;J`MLai4fitd1qqTKgdt_S1rXpNdkmCdOea#Q~l9Rd|%58LXG&<xiR)r-xm*hg_gS1LXiGQM9`Qqgcb|i{k;hshTxMKk*!vWgu>k>u}d?HCj8%0vF2a1F(GNHF?+i125OvAKszo@QYXIp#_j4{z5KA<m)hZg;-?S3AmKzJ+WKB^kv8yEQseuWf|nBs_FlOmYOEeVgeveiQh5;V~QvkJbPyVbR2y8wm&)*9_=7?Sn^PwKOQ$(+nw_D9nbyEr$^G*2yaaQ!)^9pI5><fKOloISXe#6tO2s+66GalN{gSPRs|w!thtcZK%oYIN1thIBU)r3h~-UBd43Tc=5~#d__Lce*01cVfPlexM;fT0{fpHr6nD*=+|KWu%>Q4y4s2`n{WFnlANyH^S>pb-jg4+Eg)xIkReft@AduxMuD6X#+W}X3IQ|#fvuT95D;g!B&OnFKmOe8{0t*mk$j5U1Xqv8OD@_>yTXFk`=(f(BcoMASQ^_%TaD#5Pzz|*wJ^Pp|W}&9492{Z0lI;F&=$CUCa^!qdPg}Njw$gh~_WUd&aN=cQyjd+=LgU)}!^t!M{ZR0Nf1MdGT;OJp+#&GFZ+e4$r_EV{T6`<9^US+t{OwS_bURl0xN!n2*-cqqpk8dQ&tOGQ=8$;6#Z(lp0#D7;>q+Luxvr%70OSGi)E?JF%tQ^&1XT$2^V(c*+23qYws#o%W&)O0fIepT|dtcXhTo@{+tyoPz;$02Sl7NmZ=Pp~!i1ICPBl*cdJ%u~N38Tg#X2D2TX4l9_thaX$*ak6-d;jU=3qksdk`F^Rjav1(~YH~7_gbN%J(*MAfl8pTsQ#tNU_I?`3EAOsZ{_pPFR7~b<hIX{i4pWV9t41_623^^<}i@pDxu*r_;gWV2A+PxU+A9)jCpV^xAG$-X6PvXrLJRcc&WZOzcA**=Mkq<~NvJQt@yK*5?;q9@m?h1+A4wYR5QUg919C&Wx2`!qK@)Ub-5<EuSJaP>JX<Sz4ZYj1nLyy~sR<JmKu_O02Hu~<)5j=SL`e^&i?Bzw*1C_OvZPTf%+En!?(y2`D9pSIVswai>%x1dBItkl5jZ2g7qr3A*RK1<#{Jd0)c1X|ojjSV4s!}&4Roc*mn)+Lbt10dTYI#U9twP{1aaDau_2l9RQ;Bs|qBD)}Dl4bB9Xx)AA&fCgN|EWxh?XYpiK1GJT(Q^Il7hvJ97UjQD3t#t^zs|m8aV!`?m4Ooss$JUqG<~#MyHW^hPZno-y$Tk31FI1g(6FbdQ#31Ab4(f%32Jb!eGZnZM*d$5bE#~_&}Jez&IZqyczR+UQ_T7VNW3Q7^@i{k~(VMvuGmLsKvg(TF5KZ1Wwq$bq!`>Ra>ze!EA!3-M+A<t72+91i%0MW&5sKqOGkg0|7+PmxQ*`s-w*X6m__Ze|dd9nMrlmufSPAIJU#THFc_X{VoKRX%VtE%W3E%^xAHZ%Abj25To?}0tS_lhKF3#8*Ysj6M&6&G;Q`Fz-qS%TYEzmt+W}A_FqyjbkC5}S%>l#cvmNM3%K3vud^DVicPv2)8o13LFX?wnoFbrL3!p_uM-+VOh}!aTDSLC7hB#6-}88~R}d&{+PPOugZ0ET77<$7`B>=H<fe821sD|s)BsE5KTJ+J_dhPvG&?oQu3t48gd8TL{W`5OX*xO{+k%_g3)~7rX;^Ad(IP*d8yY09yAGEBE0!e8$i>y1V+saT)UA_ogNqOLWiUbDZctP4pkqREELB=QOv6^F8+KC?w7%c+fUUPI87YI7(O9)F?b)tCSd{p~X{w+T!9z({doCvK47X)-{wk^zAKixJ@jQqr5Z3FczUG51iS5VsR5K$@wCz-&6Xr7p6WWAi2^SQzWw@`7S=1C-@0KsjoM+kAQXgdbLI=G7WSk=_DM#A&Jk~r}aA*&B_+o5Spj&k%h4lP3XDLE$BC?kVCB9>+Oet(-%XedkbX4$pxQf)%jQVG1w)n1V7Ghl)jVIDwnWf8{fB#c*=E39{wS~YcB`TZpWF*%GS$@W9+kft;P~cSK$a;%Uyq3chw>BewDWCzM_Q{ONIK`%-x4$n?%V4D$urOiaVf%P?k3AlyFY|_%r^uB$5TU3Fg<JpQll8SwkV#>{Qq4LjF1mGn{5e^fOiU%N0v)z7l!4S|X~6<1n)^(H<jpmCz3l}k@x$8trj*I}Qk6(MKkQpcBUx;4v8EXq8s+^LqDUNAmVK86DEq7xYb8^%8K(<-%M-m&3s^85*h+aM1qI^L!~jOB%v#<#Y@sq;VuE+_lIH9cTM+~3B<U4o)6?hjoI<tqQ?oIHakr_tAR!U6?NZ1oNz4lb6T(tddxaZs_c}p%D_+&xHf6~-kRqRd!!J9KFH=K9<t)dF*JkEkNa0x>n@TorPi~!yKixeShk(Izp|UNw)Q}Wx2p#TddVbIk=BY8l$KQ)6RCwf7xQeWv%B%$3cLIm%DO)W_>YLvb?t2J;MA;Qhhkg>LN=3WA77h5t071^p9&J~Bpk31%d->coMSSZKgdrP$1QOMPg#bbcUJw&ILZkjqX2mpHTX~I%?FRG!B*l~>{3zNG_<&@|Vd0H!pUZ_sng=)P5E>NbzNPA=O`!di4U9#;7s_8C%mAuD2RR~@OjE68re#XW*7PE6W}Stly_m=4T2Sj7wlAViPlrL?T+d1s*PsJgBx$fs`>h7aIwBLsO>!BXx+r5%s!SA9HKJ`nn>op))Xv8!?}2IE5oJrmat6M4l~dPJT(~Q-cwXVgY3ig~q*_Ljkd2(4+(Fgwm{QGXYOK(jo^B(fWrDG?8LeD+9sgogN1?X|J<2+kiWZ(xZ+ECTy<jk8-vUEE1Y)1>4ug=$(QX^(`4VL=7*3T-4TqOZ=W#__$gLdxhesn!ABQF|ybNxM1ZmuXSy2?geqtj~C~6D!=vb;t@%i{H<e+Sk_&eHYK5tARE2ERjX}GxXMYx`(Qj*+7;;yxt6&61%a}`&vt)@Xw;&7#|!uoTZ5_B!fZTUJDT4&0LSli7egCjtc!(z&0bvQ&II=x^;F3YrMG0w%!^pr$L1`%A|dQa9OW}t+RbpdsNBlbiY_6YLV+8j62>QaReK9O<HZm|r9zK1#mV_1;$mmPp~1t+Om)r&a6aopug8ReO$&jiey5Mb+ADR-3e=@xpmv-#%@{X$fgvVZ%wljywNSbLzsGIe6+3&i$Nr|X?cC-M-1^pR10DIND>JhhKN0W)iR({|ZvsM2jo>5yGY>GOnI`+=T4v18@6c#l(5n!;54Cut<%c`v*}6wiN@rU}N{j%^g7%cL$qkhYMlVTk>Zo2Nw>5gK`#VBDjTG0OnHXDEi^kImy-#seOwrvz+ZrnLjD?_Su#uMaP<?_wf8(m|-*52fM^Q%k%Zvc{xG2rCQFmp_XTokkNg%)cROZjc$h%ykefQ*aiN5TGS*wT@d=q5WG4h=9hP+f;u+$5^kBh6;J9bkyLW!E;XTMY@ulY_P3^g909OGB9HvaBLpSAVn$6g>!??4z<cFw0IRVrc_6ny_HlS`pF#OyO~Q6)H(&rZB%}doYSWqA<F1Bu?fG%py_KvGSQclV;7h!{!0+^araj9=r;QYflNTNt*QseZxg}gGaqP$5A$Mp7c|G)!gu#Hj#7CPDT>O-VF`1>Fd$zoqfdArmXqMP3oSJkytY5}1zV%CB3Tq*M_QBylEA;V1QDxZ5Jlz%TNG7Y#E+!m(;o$>=roWZ=qiOW*omx26T8CmM)@3Yhk#WLSncFFYv_eif?#5;$F#(wgf<vvn5Js;HJ(g7p*h(Ts%VA&Qd)HqG9y0FNx=`*%mQc(RxM{t(w(*rbyWM;!Kv!(>X~ea1|hOY*^$z#ehqIf+j*L&F?gn>I!mi8={l!mq%2*+W`&pTbCAVP^IV(%Pb=DOK9r>txW*iF3rJpLGs}T<l<0k$5j8MjTmv=v8qTJYt)+Gm&Y#LyY2=RT9rK)pLP?y3<=wQ>$X7boMWqV);7K?dUZBnnAO6gchB_H@l(VDfaH`kdMQ2=gxTiSVRMQ3#-|;oT(W2bfW~R3Yg<-whCuB)m&I^1QJ}UG$!wx4Oo7MbS5utD%=pi5)+uywOMeG<F%7%}eJL_Oa&77j%-qJLCoCL`nekLTdk^S&-8Add*WICTY9ETfO0DiOUJikjQu^1>pJ0w;#D#@-j+KA4uKVq$(lLi#=V>+N_aiXcHlC=C+3zE`6V{o8@1n-={!34LuX(@!cK*YyWJQfdFa$Hj?uXugL?Zaj42c@|>L@&;F@wK^%b@D3u$yqNnkCzL1yj_~|f^B9CgD*VBvtJTSm|m+~oJ4F)P<n{|Ja13Z5VAtR!dqKp(ycB;K+K_)W2)BKYV1@;8!P)Nr);3?;<GE+`-P41CM!xc-4C`If?hJU1|d$B!2ODWcI>DIE#G$>HEe-pTA&Y9%d^{7NNW4G*7HOHDi~|zBg8F(Qu%O}jImD<#_)m%iq6S!!@|;|%c3^1h?lp5Oa*wpowLuVP>E?p;y=>vt)aXD4OTHZD*h=v74MHl?Cy?5Fn4a4Q6DN`ME(iw&Xx#BM2XflQt><_JdzP<i4G~HFc32*J_Ci3vW{>0JdCA5twbsV43noMo^5|RFxK<4mkM2Z?rs~4(hFNqgC#{I;{BXGi`F5osz7|e)FYW*-F4-Pr7n2P8VM{mm~XT+BnoO6tXyA$4W;rM+LI~Of@Le)Gi6u}M<vHx@Sd8A^7*fgoE#&(oa_@~V#u!Tlg<iWmQ>{SV06hK$!>7$1Wa#7xaOP1Qk>F|4mY)R3=2r>m>1_`hRY$^MP8RjV#Z-r6*mKyU!oTwRUwOq6Jme6%?Jg7SF4>cJNi}7kONb*&Km%pd+S#SCF*O3D0TX%eb#i5O7L23AaVa?jT8@Es~xxX?PwmChFx%dvx0ZTBa;rJmoOD7R65VM*R&+Gam0C-4<b*X#r>r2qEct1MX6vH6W$n41t7*gTzWs~d}NIZJiffm1ZlLq#+`&wIZuMCTjZ39d%-iGhoGrqw+NF{O5=`F(k+_WJ&7mg#x_nJB{r<0|G}3Yt-wMRDUy;@K-DU>GH4NMafHWdWyy&kP0x6qRhmp^7Ay99?a4M`LgP{}rLas#Tkq{%SJ_Wl^1xaXddtNpnwmZNw03?v*2Sb*St1w7VbVI_*h@W<CoE}9p3Xo>&O#`ij^lltw2i}ByGfZ8Kj+1Y$d&I5A8O!OLZ%w-Qo8g#pBY2xqmbRu)=Jieg-YFi+b?LS77ZJuak5Uh=!<H{O&QTiXFLGP%U?AEA*Nq5Ng_p?oH(KIw%V@S@;I!NO1s}+@_Q)UIG{0}PQd$v>D1O$D&e)mszNi}w3k;h9KD2%!50M?imj_U&xNZ}GxXV%UMDCoEA>d`va1Y|#mZocVG#2%<F9Z3G3*uA3IUytz1EpF`ms7e_Ou6V1&bUag!K40M&4N<eh4A*=+UP<wl*XU$T35DV$9Ya454sc@8U^9vzi+GTBon{NC+b1fmf5;cEB35D-`~M*8-kRT9K&0I_<lgGdSp)ZU{B7(xc!_4SEa@Y#y-^ZT1wGD;d+kFC@5XO?sVxjbsbYV>z6p(cC=P11wcid3H0EnL50?$s9CaxRw=jSp#09@4$*v6%pNV3u>=qAQun}#skp9h>bA<V3OUGAJ4dz)SLHcRHxj6`J|KA<MC(@6_{kiFPb0<75P#j*A(R{m(1l2d0!A1BtEQ|roxT{(!0VMCdL+Xerai-V*A0<Gkd09Aq2wM3o$h|Y9}y+we}^23>S8|yMo66rNmKuy(PS(xI?5GtiR&$<Agkx00Yy9_R#Kenh28vitRd38MgZO4MRTEXPQr$h|FSW+-X|z4K}T+3=`_?B&;-WyWE_-9PP)lwyOHx1kX)I4Q=GG+kljYDkuz0NFPk?IbVzO@=~RENBL2DE<uDP&wcEzo}5OLJ+<njTcU*r+(SncsV&qkUARn+5Q^|c6%`YTni0H6`bbp|a+ZXs<-*5EE{0ys2)v6H3AkMne!Ofl8wXb6&SdD`bz^F*hXwPn05VuFJr9j<RCjzll+O>$^6YO1!F8{#MgtCxr!13N9#S~f;#X7naa7-fadX7f=rv8_II$WWP%B@<D$`fTyZZmq*Le5IWN|r58jl7<>+p>c%!L)w+pC)KY9F|;IO~MdwUF4SA?XJkYC&4Wp6o}(1*WI-VJnbURX!2|#f>|3`(G<)LNla_>Hi3bk!f^5fRiTtmd@xdZ9FkPOj@fvXABF_r1Q9Q7#6qsDVmVXA6CeLkbl;>GeOt~z=*{USkS^j33TrNQX%Qc+n!pIm!&uygay8EA!<-k=sVGh1%bJWUA6`{B5%~6Mg`%r6X2~faa0kM4yTIA+ix{rGLc_Eh#(U_qsJ6s0rq2Ar2nR8XUAgzupfjqiEx@&yMMjn&nc&1@+={xW9U$p#irzMBnVH}iaegRtQ6}C;2j?|V@}@`JT{!jT41J4L1Nd>w#15g<cMBV4|L!}@4K8g1ONxyH(Nbmq1{R8)@Ew3?ns7;SXNZUIJDQdd$Qrc=ANYs!?bS|ZCaPzyyeD~Pit|$z_t4EtH4lUn~_0neXteFN@N8VtR!W5!GL+#+*LD3Kx#eOp^J%<)8*Dww@HPGx~Av3>3j+4@tkg2iXpOj^RfhDZ^T}$3i^4wdl5Po`xXHbhH*)Pf@lKE^U$ME3O*BdB!r6+QKZ`*z#2h_-vHHF?0_l-!HJV0HKdIoX_HH}Qt0OIP3VGZSgA1b`{exdE4m0Sr~1bqC^$o9buK@sWWGZV{FvdyMAg%@tF-e|Wp|MR#W0l#<VY%%4qq;>-if|WFi&4Eke>U%<?*=z#pO%t>zKY0F7<NsONL-FGKg1XN9lt|5&~Ce$pMPRm^G8WK5ihB6~DN=H_(<X(1_>01x`JH8w9iuRkf*Syo!?v&rv!QYqMe-*qK^J<TUMsMepV4sebv)nEbZ5<ii}dfdho+cZ+q5$reHi3E?AdC2K_>KQk3}8&EHOZV=(pM_QpnTPXVEwZH-tg_YQ^k7Rh9d{%dv6-Y4toOnSMMUlM0@j;rNpQIbw<Y=Iz?ZlgimUn6)jPTW#J}0YxZ#;2c&yZW3#tbwO;gQ@5e%QVB`Ioj>GKE=0pa42q?xo)G0a1LuyLPEB@L*cls@QRL^zAdQ$nzZNi1mYdMeew1aw(G?d(_v$Xeq^vR4hT*$c)+juF68N?Mryk(MnNsOWH)i6E$_x8Fm3&@yk>r6<Sflo*AajhfQ#2)PVYBPS$D7CrB<;sdt*@|8?|*=~vRt!xVkM_>A;_%JOE4DXf4+pSmilPf~VQsGifxN%CG_0<Q9i52X01o#1hd1IudV&~?epO4uT5xyI6TfpJO8{!)b=pTc>_Q&Yz06nyf?pfCU)rhiash_abMo|tUojJCx<SweVnJN0rH(Q568f_Dj}pOswE&I2*@=2Be1C+E7b5n4|P1lYchaSMA(tWmBbyysh_sHkM5Pie+U?JZVSzQkt$?;;#HBoP`Iot7DX$zK549fdQJsew@NB6c1L0AzdUJKY2s(D6M@=Sas7YNzqVIm7r8bAtG1;8&<RN?UCL7fmxzUIGHX#Ke!k{(An7^M9n_X_rW`pzkb5MELzi<Y4804=TiR+WHa^%;FTLgG^tfqZ?<y#gOs6;X$I7qjhY0H+E*MKM0_JBwaIv&QI<Y%PZ+kG{KTI@rrg5ds9`pg?jmWgm$6*rT<iO8$(mG(EfJY^=XFf&_YS4GAl`1g6X1#XI#++gadG^QRte9M>-mpf#K<TFj6&4#|jX)r&)3MeQV+h-Yh6+xYycE?ObfUK$?;0rDp}xxx}nK6Ur%r(($?HM?2Z^`es~dPRECM&RrliHE7v@Q&TI{N75NcPk+-Bd>iU8NA0&tmo|l<X;W|tpOrcQ09S%XmF}gbv57dCU;g>^A2Y1no%gI$9^*YSa7L<V&}xcL#aN|g5o?RaTg$(EO8)XO{H4*V69aA#J!Rs%D%P?H9Lx9j`uaIe%<FP$u7~lbPoLh}!Yz~&s+U8Ks^}H^`?$k<TK|$g<2K(tC_2b;h3xN+nlOi)f<Mcl;DW19_mnB}7%772JplY;H#QZQNGWt4o-FYr19tj8h4s@CGnI|bB9Np9Fd_H9D`DZRTNlRu|Ml<R{`$-R{N?M%HN|{;3tSD*muH9o*pecJ$jo-mzA)v&ntv<w9D3}gEE7<wseSzbhk7Fz=;{CK6VN%@Pj8_@I7RH<&+q(D;<T!bCDt%l4#-=_U9~AoRp#LWO#<;RC{CIrjf8}Kp8l8C>Y!}XWf}7Qn{Lwt0pG3yuMUNbtOMK^H7*XIo(ghaPNr9;PmJ`4BebYY2I98(2!b`EXycXsR-4`jpTrAHJ#BOR1X9GAlTFC^SAP!1rGpC}Q5F~r3V7#m1MBvq@HJQK9p^0g{ID4qJ_w)<c9|h_8k1M+F0DTS1qelZ^L1IRztw#X`>4I!`l1Gfm#0IiF}MP$r@31X-z6t?do^;ZTzr-975B?mf(-?plHcT&$JrGApWZ4|Zb;EOf9DhO4#GdI{$Vl)<^8vYk6yOV`TBY&7RYYKRaay)@MPi-*FT0IWp6?P72(Ift*HV1mHpxFzz|arbsT()jyv1rVZWWS7XX&Rr!i?Uyd|k*sm>dc8Oa14K3rG}qhf`3$D#-~+BjtfnOzxOFHCR?0h{x=iUufP`BY{+fSXkgO~5CK3Vd0Ka~5UZ<-kLP0&N3c(5@{sTB?FCiiI@kAN3cSezVqc%Jo*I8{EzaFYI8E$64T?UN2)gkzS5L)AMYy*$Zx%Rj59T5rBpZFK_PBr&=1|nr!$tJs;+(A{wiSFNL;dhIO+|b6tMdAFK&pM+~^+v<~67@ke+y9|Q3DYdG^@-sq5maQ<FX=zkG@Wsg^wn#(eMt}RnqTcax9F&DVCP-@pqoUyGFnQveJ_T}5x@W;!Q{`#_#WIX=$>)%PLAnMN_NLHR_)$?OoxkTLuY<{^@Z6_r*W_UYs{{d6X47dMpe&hTK;&eRL<(<2&&RhmW@B=dCM%CdzZOTFDznKY)bJiy~`XBwdW_n$cJpW_Qh-s+^5I!OWss~-A@q_<S&Ya#GsJLI<cEP&5w4L<zZ^!1mwCWe%{O5Vj?;rR0>H9~q$8{XW_TX#xd8_1JMgm%`8-DV08QlH-W4`?Tx4(UPpUAJLkKlXt>wo?C@%Rs~3GB*R`~9Pm>L}p2z5g}iUtIq1Jd^|`q~CR>jeY-<Z~s<Qu(WSAe2RR)%XKE659<@&{;4Q4OLiMWeAx$Y=RNIL_&93A64}ldAHjuReEziLH=DPkhV+;UD#oP*zKu%69qTGupzIz)c(PWlM<gsuGS|@<y7|)MYO^Lb{*lm6B5!#0LFW8((m>C52NhCD=hAVOVFyz^wA%gRH17-3%-(mdAM^3obN!C2d2iYk5z_F)i8uJXWWM!Ao90#$kczuZD0!i#VOC*6L5GZfv(qNDU~=5E;+6H3Q4Nnm4+WLC);CN+rK5CXqc%bHDMTb=)51I;ucs6Y{D9Y2o&Yp2)v^<yeweuI-wN*T+E+BDTv-%IB<RSK`h}leA)AiLMS6}J514;X#bCwynEMPf*XQYt_oT!|heo??BJPcmHe*a4@lelldixK4%AB!C`plnlDAn8k_mV9~q{87oL6wW)DIKvrmT0q!D+?B-cq#e5jujjIJh?8&1fPy|KXx{~UY~z=Han~v5GIa|)>^K<@m_T{M?*$B*bc3a^^Wv)yT~j9=9Zs)S<^kk#@K!jOp-xwMqsNow!Bdn$CDLIl@$4&aN*(6l$6@k7)%vUf0@uT*iwopd>}x<4HMZ_ZNMC-3`EHG_(6z7AvD=fkP~gu;(K8U@hPZ#cW%mo1@yoAT~#&UN#8?zmr69!g00C>nhw--Ei7fBKIpIB1=ndx<qT<CQM<>Cb!3#$T4r3-QE6-z@VGIG5&7oFt=VaPzqkZFo3&&LAtPU)`V#a$n}~=P1EIbDRb1u|L`3^6A{q}Y^H$s1^NV;KwDc3kPEleyV`7&g2o{A!C-p$Pke_eA8_+kK6uAbkeGs)7U(^ZXGOkKFta}~`>zviaDm=3wC&x<cUSU=%x<cZnj&WadLo*keIXDSZ0v?7*s3%+lbYk-H9n8t=SDYRlz|NpFKDc8*8zT`euhwl<B`Oe|QVdBxa@EZl#{>Wa$SMI3@-TP(P}vZ<lq{LpsEexP*SPX$_YJ2#I3CX96kplrxdX4G@P(%!FlGF>f!QbDll7n!Q-J3_oW+6Au{wG8>mO?xBZGk#cs<Y{ht!jA->77CcbI*XiiMWK8=|@lABhXPjiQD_)jQw|F%J&RNKZ{Md9J`e8uUf|(86Gu?0}USSJY6XJ|Noui~D=oG3Dqw6!Zu?4<=Ny^yD+DSVTM*Pw$2Eam3f#B*%>FXRlXX-E>S^@3<1CxKHGMl~r;Tiu-MxB`4}G7eOy_Vd!=fw9Hnhf5t_5h)#hU;*$-UUGh9*9KKdvTeR2RRTj-Pw97>C?Q-Cji&YbY*Zk?t$TQnN)uSc17!a5Tdg?J2C~6S94t7SwWi9HsH)DhV9vv9yjcP5gdvFg@!(4f8P?6h@Zd<1P0u!KX7wY#z<QLVciuL@A3`7a}%g`t42jxAj?hJIZs0;cIYCk05w#m>=s2CaSY%te23Ut+i?0eU|GeS%H7H!HoO=d&Uqt#HfDv?lA;p?yB#L(7IC(evRqmCZ*)Jxl&(=Lw(KNE=q1&2N|JrwZ=k=-peZlrS4icXUCm+H0{_)K&Isv{1)YS)cDxK;J+ESG{LBx1CwEPm%xJWbOc978N~o2HeHE06}8#^dUc3XW0E0VdX2@}?O7hV0Nq<XB74JZBpvg6C!LA5-;OI2TMCh|YG~xi2zpZI!Q%mKp1>&O2pkFSpu?d79X`C-3K8@3-%pe)K#)6rwL5>MoCOlX`6Pw!OyRPr}GqHkXG#y$)ZNyG2C2KrFE9t29-FTAv!?tqa_$FHfTJS|-+N(`D(_gLh2TQ^_D<Bw30E0f(Ppy%y*6UdpFCllX1$9<$R3B%4SRe=F`|tPoG)yvsX?$x^l-Xdv!21bo>4J^1*1(F%YunK*o1tFS=UcHBUD=v}ggH`18L(Pj}Sb&2N7B2@Keuxr9yLs4^4&)bVj*L4MaX}vZtyu5Bo(r=iSX<Q;)abu>`8)q%$`=h(8q+~(-Mz3PrOlt@=JU^>oh+1bv!vu*HZ_~e@f#*q*yl}FZ_DWJaC}a6Z0j4`?Aw3X9rhbJnPT$kr9hzXh542HIgJb5<O?(vmvPX87!$(3kx74a5Rx7D-Y$4xSYbPIYDj5EVsCSNxZL6}pBRWeD8XJ_tuY{XrTVogCXtT}1#n5eXa4gWeUcco3HaiDc#B^P6*hvPp&e|;7y%9lOzhC8v02)am7aB8k6JoM#7iT_z*HkH-N6{?e8klvpXxWMpEy)#uFw1WTl<83APQ}<A#jzn}Io#oR)aIp54G2IQU{b((lxHkBk>ZVhJ=`lK0H+1qLp1W17n(d2``Xk5#iI+n0&PM+cV}BRb8$I(B^i>Bmv(uMvpg7NWqx9AqKOu}DZq@e_m$dlo`_kN>rlLZ>r5kWKx2Xx;el$%4f7C6bq-TYxVXx+7qDY7kR^=lt;V!dVkeB=<}+0&zfz^ZOew*(BCdE&u|9j;4uuv*Y91~3%d^H5VkegacMRqBzVuK`^ABF0`|yKF$WI9*jk5ioZDXzsX=RuYykJQ@=-Oc(Y0}rC6GyT{9uUKL46Z3eD;n=pt!2kf(@)2gLaIwqPrlwW^o-y+q*<u~fu>KR@ATqRYC)o`vwoApf}=afgtS1ZjKnt8x1h1v3uqz>Eof;9H!HglX*V1RD`x^4kKFrA#00!9x(-3M(VsAj7vrt5`)H?tZ(M|l_}yYyji7yZMJ1V?G4VKId2P4A3#Jf!jYAqpYo&VPnAl9}?c?)oJ3?+?5;~ZT)sN6#|3}jUJ%^8*-MMOAgZq<^Q^ED_tZNIlqz4s0=p6}@)Q(1~&!sElp@0hm*4D&!&=iI-1r#|&#if@G394LkO@~|HVnR=Eoo?4cCi}<fjh#Y)F8#pIbg*bdR!V#GUV83E*6@2NxzD!*&Y=eR$IzV<kHd)A`f}qf%*E2NYI{vX_21`8$0^T-Y%RS@L~^5QlDJS2o8M|}(JB<i{~wP9-Cb^D-1A!@PE~PDl(2`%6UvbV_!>kzpHds|v)A82Jpmsp_`Ar=0B-}6Nv=bRLeTax!jy3s(;WPf%+umrhSykp(9+|euScUtKhdE>($==P!Jh0)2!epS{UR})3=A6-&iHeJbS+*J{N;;>FZfp9s#Sr$jK>WACHe=fE64*TSMPG<ow0r^`p~R-3z70o;Rthc7Px?*i8rSP()nneIeJ4L2HznKyBP6@W7CYAXLBJRcX<O$O1f4u16#dUqL@M$sOJH``jcPl4`&Y;|6L)Liw%1+j?0M=ynQCL=iUCCXbbqP&oAYUe2OT>D2+6m#9M`qyJUqyB&tQw8P{_BUx=Zm{d{bh>$q?en$s~2Dw7v~do634K#jdmR0U`!2l;;y(gCdrYOz`^51i_B-c*12dQlX#`)j%c5U%lR#*L5rGVYTcxDQ(4pwX$$LuXLj78!mI>QcRGXK5?vzK5N-OvM4JTuNLCMB*U88zBpFDHjkChZ2B%vXY2~968evh{qvdoH667lDtl#0mbLpJMk@K$JsR;Q5;=GW{0uX<pNK?pfrS%f!Ni}wuis|itX4#J0}M}XLYQSLSD9u)q16MINl^bWnFzqgMM>^$R&ELRp(G+W@Qr*lwVpVfSFIW2yOAHv`A6MIdwTEfYc^NWW{@f=^^CLSdEAizrna-G2dkuOc^(0r<0sr4VL`Viia6xIumAr+@dV4;5BVqPI7PuTl^~8rX^mHZfO(CiAT9w;hsr5()$Fh#}XlmmGM~Wi6NGfj}a9LD);MKy(k^M2NSa|iOgpYfly#VR|P)e(#VR}(3)NcaLoWu=+f;ptg7LyZ7^bXH>q8{c{#(z++cW-#9qI8w)~*li?{eYMY@lE-O*M^7c}ol|0(yWJR2GmjHi+OA?=gHfY(z^PQNEOSTukGhhG#J#7Hh>!B*M`Nf(UT?>=P_PS5e4{V|{=<76>dEH35wQ(sCNcYua+%o!>M)Ku!Y;s#fwE^wM-l436^KNCtjeXEls7ZW=Su#ZeJ<=<Dp!MJQdBuw%n=QpkP<2W9J+QtDPW+$EqeRk#l>=kN9{rsG12Fwj15n6!tWTWezxgb@Khf5o(DQMc*@70t3ZzgN?^#;O3JLoNnT-3*Io3Sdvb}BgEoN5Az#&S04xB_pW65TO*m{_YuM|W&(C^QnGgTh^MOnAZ68Ewe!t5Fqpgc43HaRQjEMqDgfykL}&VC9>RsjSdRcvdWfRf6^TCuf;viJWwA6iEbfn2ZDqB1r@dwzTbWkQ;6{a6?lTU%bBWBk2SVpIk)FPd;m-BniDy`=jr<AmD3}>8P9;__I75?7;-+YoVec(<rDGBp%<UWOh!S0k^@Js>w3|aq6S!?<SMJ>ybP*_JE(>3hAMd!aukwgtp2G%A^IuGc}S{NSvO-)W*q}TDu{e=LL-5RFHpziTSMRm7Qt}iY_WCG|!o+R^W@oV35TN{!97=v>TENcOvGQAHGWQ0$<kXOWOD$javMf^PI;A<zqostY^|&X5sjR*DXm_nwJz=abOo)T#Z<Yy#KnR%O25^a;iDi(y}vP-aK3oQL@SB=2fNcB=#um6t)yA*(A5D9g3yfRw94NCD+msKc!3y(i>Q{;HCkrR>lgq5;=Hf-qK0?0k<H`+gxt}EWH^i-Cd{&k4DZW+=0*n7|&t^c0D8eq$T#o{u(?V7&uZ&uc-NF=zYD-x@;<JJ_ewdP&INo?<onK1_~b&RMZ|jW_@=HS9u71L>4Gf1^)Of4Na4&S_}x}S_OFlyFGR@en(Z1sw&$rL;JKfRsuQ{48KAF8KI8vspU(SFR{!VELA48P=Nv|MhT9l%7LcWWGkr#M@oTV!OC<;!`ZO7LVc%hiaC}nTkQ1+LnaDLgGD0ag&vci=|>W)ghGm&f`{{3!6|5=>d4JRR;|ba_-}{^;w!#IZ_o{LOnjcnY8J3n#`?gv-lP<uU>yMQmA4KFLy2D<mqdl(r>0X$bb!_GnK7RyBs}O5s%|sC*#H&wCsVe;m%-H;e=tWsv!;Ih_1Br^f_`!tWTgbV`Pg%~TYk;wlH>pt;iPdJV3-F{#XS3cuKlt*F<Guu^eJXyT(Bz33Be8KA9amlv_NLR5Tmcsn3ngv7?&bR`E22W8zpW=K<D@JISMfeE3uU3mPMc7R%a@fSTe_quBb|*%K}a~^LUP}p5wTfi8LZ?LbC==yLnFz;i9&>m#-1JMVdzEUcqhi1{#i|U^^FRH@vy^WI1%kC0?>AupLewEpTc%pTGR}Yksym3)yUTvLbTUv52<W@<B+mUw?HIKAw`KQ|Pf+R@_m~uACcgq1CnyxEsO8gUkK;!&QrY^?nxs@8gp<)sN3j{t@><FgAct&F<t;G@g#+v~Ea}gHuCGp|fInog}W}hFBFPH1U2d3M?N7DT+*-%4^Mu+bY7(q_kTe@l_mYAz<;6Jc07Aj{C_Ld4kO$_YfR#J85eB5U?EpB*9L;&HQ&OEeH{DC^;C*(~Sv*U7KSeyStlLFpNfO-<$3Q96$K~?S0E~B*(GrzuYwzKsV3>EO|tjj?6@jOd46QVCPHjzh82IZd6rz_#?8KkIQ4m#TW>5XJzFh!o$OT<9Q;3zWX+C;)IK!MlCw?358_47tjZRjM>vkiHdi!wu)0!#%!CEGa9cQe4Gji0M!7|noBN^V8%p&0pR595<93MZB)g^G4%xjT(b+^TAxHaU?D?X1Zh(Z{EQY)P`c>8FP-taHrPBm@=M~p@GL7+yHWp{NlL(RT_^k)8C`^$F#YRj1~6qtPGP20c~e5bHAj0i11uCAKbD~bDKu6`{fN~1{Y*?}rJ1Z)3T&WNIdVD*^DfDnmtQVShU(VqdTUrVcURCuQtQuTEMB`5?f6KD2#ROV$R-=K=egYU1bHOMJFThRHL*ye`Bi9UMv3A?=DRL{oZfca7-D-OKnG(10#Frq;>VBf@9!(V`1*gXL^topyL8-WoD@GS<kc4(1dK$xzd8cJH=7o*#R({NDJ&?i)@YbPwGdtG>V}iT+Db_0Fp||3)Dot*VKwdi3eWD-WAHg(^K3@7&!pe#SD6Cvj}?0IlBsk24&JxtFY@_tzXyd$hQ?7yYNHHjOMxr_%2P4#&qGF6(7K?nU(1@d#v2cTT~}S`4LLV;!|Hgex?N>8Ru~Nq(Ito5TbL-3BFw%@gh=#+F_e9}hvk0#G5ud6&YhqBQC@+c@%9kSF;A(o@ftLt!aX!i=`npEaf|8rv9g?jqGYl#zUhPsBqnN-1)~aHeK;#TW;(%)KnNPxB!R^h&M(C~n}T#WW>1I(k<vt4y^6Rp<b>0p9AYnYmHbrbkxxLKC9<J}9h|}ZB}Y0eeV!wg5wduA=x`SNVzQ&UgJxZVP%%S-@=8);-+qo#6IS(d)lFS}4|@ti(Wp3s;}T?))E^OEbdsG}o{@U*?mL+k4${Ckrsm)kIAzO{Rc&Z`ZSQlm;Y=G()+=R-)S)25u`aj44<hJemx_p4hkz7*{^Wms9e@1o>rX#?`>IifyTO}u{nPKM^!7L337_j9UW=m?@0fG+pzUc_CaZdJ*Iy)aO@NxkgU&XU{m$STWD$;jPZaBGK*wg!ANC_sff5V5A<1UuAxkIq9cvvV_xe2JVP}}(+h`kV>@DLp9)rv$>KxGe(jc2Eup4&Ubeb(u)h<s?v7vxWzEL!zwZD$`9b)SFdKT*dTTo6MuP~yBhbJ^}T2Yb>dPaBLSdDe7R#d0&sqgavPNoXx6Vf?V0&kex?<qS<?+shd!`EI(z#L1O6w;&=(T=()3x6<2;c`~Vl&YAsR#FH_5DlUTvghj3i4q$ZNSDkgu={&A0zA7}M>0K1Q-TqtbRHZ^C)pvKDM%H^)Zv@iuIzoAFd8{?|K!hS=;#nEv|&J2sfHJ~!mCqNZC(b9Hd)<no*;FtUc9G#Fq0``hb0AYYN8hC$nw#%$M~)QdN$?Iz_uPUM2b&%H^lhOvA3bG?K7fr)LSXC@7dmY2Lt=z@;|w$kfk2{4hKc@u&4hYke@+V$c29xtH;#i5fV$zBvl;(;OCZxY^qcQWqBA|W*8BZqVV&r-eZiYlIJl5&P+qh(b6K)bzmdml_jIjXsfbc(Eq`_FHC8RPSZ{>u$o81`W3o)vnk~g>D!35_J&YlF5*HeKfK8!Y+WyOU%Pq?fOh1|L}Vm|J}m;f<S>*$uH)BK@o7@^Rl#&z0+tl-DK}yrh#jZYw$2oULvm(q$)El7JSZU{V#eW%K&0?31|-O?uZ2sx_abHCS>^pej0W8Fs;?V#q&URbx$!Gp)8xFVMv_UTS9B1oB@HpTq6}h5<FgLRc%|^$-)~|g%xjr(A1bOu@$*x1_Ap0lQxM5x*>@X>2WE?<zvQScCW~E*8<ByIQ`^MRH=SXI{LkhwJ`QWhYynSr$ec|3mQsRa^nLRlf=;Uqo90eD=L!F+BmBIlobv~T>E`&$2nh?(<5L2_)Ss|J>(o91(5!j83a6+Eb7sdZAAC{^ZVa(>4~iqw(;Z^1@>1x)*&=Gyr4W?|Ymgy;EC?S%Fvy7|Qi&H9o%>_0gc~{lIv0F=j(F^AOQQ-TT$2$i8(Jncl4R3PmWo*g2rCa5qavf+2+HY?CHqc)n<;i@F8|Y8OTSHJ{JbNQ`UUa#5`m=T1R4W%xB(<9$(AZM;HB{h6=LpVbzb$h*(g;d%eq6Iximv`NI0T{fLs@nk*Q9|3Ti~Ome;cBLbs<T=6IX#i|$dR#edbwRYS8)C3@yzd{)9~=Z1x4j;T8mZft@S`3Ypy^7a9R_S&k8)*N7WPl?TNOoN&K)!k9x=U+_9DOmYtHKSNtmZ=-?`%3Sy@%2%=)ei5v0U~s^^7)nCU7)~Go2HvC^TjPS5<HsHkEnwQZInlKwMCt~7O{oha~_5@!aiy^%m2@iA>$wRg;!ZUJWsQ9R*gj?Gv#nA)Cgd+h8t8UXMJ0gD2QXN4xkwJF}g2mx?|N?K=iO94dxjZFKJm9y)7*{-Bvyxi7-rgsFc4oE1A<3jNo;fn(rRrXgotTDd?2t-PeX7+lm=qNueJVx0hlpY$ZII!K1w^ll@jD2xWVc&#=eY;IYphHtlM;0dyxJWEGTJ2Wo)(Sn9E>Kr;{uwmf90lI@IC^Tb`l`gN=|UDR^%b$-z)m4}e;zH)fW3>}r@7<!c;J|MR2&e^oC3kLuR6T{=n3KZ)1k@v<411SLHER+cv>bO~n8)Rgaz`A&Pa@o&2T~+wqxE4#Sqv^VVU#E>UX+tDTuut-CVv-8<>AydhzFl4U9$pq@9DPx81H1V0N@lgQ#*M<szGNt}(tMWPkT<P#jwgT&iO6}+t6n-CB+Q$#fe`(I0&6U@u#UTC47!Z4*{|Fo#X$$NC8`arj6G+RtHh`{#@k`h^#Wu>=o6I$pj??bkcO6?>$swFKBK%GOJYQvEi@&HP~Qn-B-6VN{g1a)R|lk5LdnHsGIWgQ0&<7)%%sH@f<8spKdRpo?h5PG%VqI`@R%tTI}P~ia^0?yi47>$rp<Tbr<>(2L}#07;><2y68w5V((+7r$wFFBh}&jFiAMUlw9lgJPx{ds>YxUc(PHmOTRMl|k2M|At|xB0&G#BrKO!)=;n;D=);5r=SZ0+N{o+^paDKab5l;z8wJZ}WvaOGWOyiH(;JDG;tg@f+25t-08^=0$376y;tOrR#)Py;8wjA}EM=Bt7*6V5-k=~)eYm|8NfmLoxnSqV5r3vj0M4XBI30J*ifTP^1QUm2>$VZRBMn|9U5V|`?dM_N8*UT95ln4Dxv1-i(fyW>C!{H`S%qkCj`fWssnSS{>LD9c+R-WA<PqjEP*(`x1Meb2gx(EVga<qvC=y9%R-?rzDhiY`K>UwpZ`7mNh*-6^0Rg-!NClB~|`TnwRg;AhOUL?$MoUhiEmi4N*+a*IX6&;mm<M2K~gb~(Xyt;M6u9l%nR>xMN>*#eV4h15iED{@+8Onio(_+6!E-$x{;^s-Np*>ectc6V#<&9dWJWKiy19ERE{>u^&a7pprh>oIxM9e)rKvjRm?ZC-2^NP9SZf6kcb+c=TjAb^kT9s%ac{~4ow0z^cL*`jay$s_!V><{gf^T)Rh&p-2BFeg3I%;}l(Iab24ajD&6Di<owI~Os_P8`JUnh^x&i1aifWlGKwIV#k2p&hViRLlp>>B(;0=r{@LCKKbW#@>tE8;oB#OJ8a{U>8hfJR@ko}-pRu&9WcJ#XwDdBMFwa;-%M=CKa4IdMuLC)QA-vS7F7^HiER5M-rzilt?IC_Ai-4^wE>X&Rea7TpUC9>WbBopB|o<Eht<hZiN{jM|-*d<;(>UEt{@DbCA)g(-L5q$#U-?K_%qav2zc5r&=4JW7CMS-37jFELpLp!pnl&Ef2_%)q9PTaX4^D6RHnCK3*KHz-!^Jp^4hwC5&zDV4-Wr*pfhmM+px-<)aff&LQIz&~Ds+i+7XurYCC_Ya|&Xsp$#Ak!6O11sbhnrOPrOql&nt+Cxo7L3iKv%f6J`^~G~2qh}vf$|Bi{<_hrGn5uSKBm~j)oK~@LKg#GhNsTc5U~z<M|pNpM74Y|IZly{$2QF-^RtbpG6k;g8B<<{I(=X0gAXJkdu`u!yRwA!+4V<5Zy0#@XNNMR36tqlVF{P200tu-^e~>Z-R6$VV;|DZYS%;L4mV{?-Ok;im|ODeVlob6ew_`|%t(*IuzEb=MxGoQVvHe=S0uP?ezW!Afj(6Alar;Vv{}!3{XE=?j<kp}5O~A9o;YIUxnB*oy3sS%7||gTMxz=#mZqU#b?xbNMU`+yUO0oW`kW=l=&lo&5Op-|D_k_c_0)aPZQu(n`Z_MP%u*h$4>vSCTJ8LrH&>MWzoyI|(*_B>gG5=`=~JSfDI(cq-Y&j*kjZIaoUzM7IXF*OOAIXnKIwSmw8SG4!R0&hMNi)p)ualXWLSm^^V<A5B!PyjNY&19FkY|hS@LlM9l!C5^BvQ2l1r?g9!k`}h~NT=9kz>rA}iP7k)FZ5H%74|+xQy<ROMpidS%vZ*DIffNMO!=`^5RH<MLG_j?robnd*(d<lFZyfTqtVo{cZ|0451>mMHxjlcO;>UOCSV!f^UXEA($$gE)I#_h(1zOo~1t7V8&vS&kc{Me6nWUAt^DdWj%8JYIG!70h=IQ6d>pyaO1_*l*8X-Ih<qR_PiL)@3hwMsOUGxl}uM(4e}Ws{sX6XrWUCkS<{a;e|anZK6BvOm-qw8=ms}R_#f5-DwYW%9Nq;belljMg3*CfsP5~?fyLHSA&mfngDI%+5MgX$Uw5|yvvB8+Rs~DB=0aJ&E%pG$5a#OP)%Q^L%W%r7jn>ss3{n2FD4Kun%YVLyh^T&Zh@by=ghlKE@`QKU1BWqsSb%gF^v@%><`9gKrFk6sxd_>Lw4QgVu~~|sLQ(UC%i?3pdtCHa0Q%v{K`*v1%1h*X)bv9&fZq*%Pi>AWk?$dO-&+fWI~fBFZeOxH4|yS)aUQICoBDKMxR!V+BMlIF)wFAN>MkaO{{}?x8D<3AOE&GbWP6E?Tk+LEl#bNUhvSN7r6Kmq#>>WtcOE&N>GkZ{G2cNce-#r6K}WF9_c!vs`F82U-<x@6ED7LZ8>)ix!$;<;_q3u@qFLIqG9v(-`^sZSGaYX25bm_9;D)^h@hk9$w<dpQQrfwK6e*lZ?QknYw_5Cxk`|0-(Ei7K5Q7Dh1e87GFVH8;!ha`aD_8GgVxu(HGKBVcf9{+0%TWn^1Cj!@u^j5H#-v27yo@(pxp!WU~t$ta^ABRG~9uR+^8-9>dQcwMxBrA7(Q;kaB18lMMoepB!%6>0p#pn;G7Q9glm8{mGKyYK-biHSlD`ek3bg(JGC$(D|pa%5T+!q@Ci*XoxTYo$RHHxtbPL4HzuUXjIAc*BE6ynQ#5vjmnEqo*n>zwy>{!xO|fPMcuUrW!jA)aBKKOW7(BzqyL>mdqEZ6uV|!oc60-z)DJ>FusMN~AZ6bl!j^~O)i+}a5G`LtL*OeB&I2D^_s1g|gxjRSCS;x~h)S($;A{JrMSYe!3!itd{6QI`csM5W(I^IxM%k9L)lOa|qk%E`F$M?u2;-q{HEm!&NOb^c#W2=<E-hcCv@#n;{el2Bp8E<nuJg*Z%V=W8+UTL7b0Fuwka%!%J@jXCVZFwrnYu3x5#!(E@qx<{uJ*|Jpo^hM+o)T}f<IPbMRB?aJjml1e*StR6j}=%kqJ0PS9svGvn45}Aq%^cBpI^I9RpS)qrzK~06BGs{=|q{BF=hg44CgXjhxA|n`P<)r{GY#k{kW#aF+*h{#TEeFvh_Uq7C5hYWM&fwDwViH(g|Fan5;}dRZsgOB%F6vx@m~|v|OKX$8eugv%4k;rwEzr(gvMW^VP<(B;jR~hr4P&sm*B~F3=<p{{r@cNqH%F{_oTO+*%!!W4tVde*dNw1AN4Lx{~QS6f&|7ug5PMV&I?77>QtET4dE#gmyQAU5-?>;2^0kgQTC^=1;;W@d8uNhyp)>RNdz!9CH5U&%wxwaN#3L2IG_g`?l=?w9}*THOIKaEJtR!FkwLF!v_Jh!PPSqpU33Yx=ZsXm{FI!F01voy3aAeE8S^*Q7PBU)1lNDT!EC+<JQ9u#Yx>>jcA<}*z@;?{a$gud?naW!l`C%bKPxaUlOi7q@cZj=i}zZ5;f`79~N^E@4q#C^t^q}mzPu5Pwf-g9GEfVKd!$FKg!;O1S-Oh|GB0*szw*ZsMF1XA=Yc;SlRas*sf9WaXV$t^KSQJCVg~SF|=P+P+ni1{H4yl9CfSU-LWXbjW)peJMyW#X5^?cTj4^A1}I?p95WtD!HPb7BKVhLKu)!;Ys<`O-w>goDy*{AI;kL8ZD1m#DSxTI(Da+NmQyX|T$?yltP~Jl*uf%?v%sHTFJn28UXDT2b8hO)5T_jwk9`0dZj-jTOCPf|z_lOpZ+hP~>0zuUJ_r5m4C`i_=DPf@|F9;wk|+gMLW6Q+p;r1a0H42xGY=-x11Si^-1&W^Pn4ohg(=0<T$brmwoJKC#aKQ7C;E7_>vOWm*w%^6x353_@a^mH%gdGi^1M=gef|5_e~?r`)Ss^m{VLDO^J7}MMEwSAez)1?d`fK0@OI+<08`Am%l>zMO{EwRRlr=IV#C{MA@~8Aa--_-N1JjG`fp|e<DB^fZxE(G-Au1blJ9@)xxg(Y7lw~0fojKAPMg6w^Zy&1IlVWKSnqxAf^~UmJL&76&dqtW>KEVq=XuVbKknh-=Z|8KJ94x?;ls;U9KqKfN3`+tf2l}-UeWa@Kea^OfB47We){42M1DOl{9dj<{`Y^szW&o|0=u%-e)*`PItn;$-+!C&FD}3MK9m9`q~G;U8~gcJzWqm0!OFhX;Zx)TUam9od{_bV^G`*YS+d(0;>$jGJMU$`!pBiNERpSe@ey43#qXb1{ABZX)Q}!Z&CYQtfp4S2fZ9W`7DgC5%&oO*JtARQlDQs&u<lDASDQ7l<1Yz;D)NR`A7suyCk^ymfKVZobS}N_W#GfKF0FRIahi|8G_&^&7%1!C-q*a*ns?DLR(&xc4evPd2A`MAx87(OE1I|i4M@dJCX~F;u9aXtp`b%XzuDa;ly#%*;sY-0DYF_LK@Uab{XE_<fl5boW0!tDQJ2Fgf1p3am8mHBqJF^ZD^CELSK@2*P$n)%jqW3?zB)k1l&gvYiFzM-QorzX2(sxhxhT(3;{ogMq0U*IkGah-Yki*Hc+X1Bb!xQRCgR>0X*0&oBcAG6E^q(IPuXWIl0NgN97=lI|5CCIToiXw<zje>USs3c%Mxuv4>p#MV&5k(eM^dt#@YS^mqo<p^m={%-P!E0Za|ngH(G1Cl5~D@HfKXdI@k`akM)l9b-Tzc1Ll^Wd|A^iO{$Csu-^ldWYC)tc*D&tZ`8%{Xa!S|BHtq}Jh*1tn;L_u+UYM7dInoc5y1xn6kH3ft!o43IAtJ0w#To8NCctDaR)ik7A?LPmJlNd%Ds2|<pT6S{jRQC$mI9X-ld2}8u-h+N>_(W*TPa3>Vy93U2vVIQqGVY(RX{yeBoyUt!0i?9hJsr0Z;e~>d3b~Zp}{X+r=g5*{mfKgp7QF>Pyi3Y=|1R0->Y-Rb1u|L`26bBAO2@>sH(B`9(YqTKWlNCzP13nAlMS!J@Fw&n@{Y^7HL?1Nvr*BG=@#527~Xi#lOk#Z`&Jx~HkIu4gef8{38P){VogR&<5LO^x21>V{_KJp14zObK`zCaGiA9_Ym6<2#s>*RQyHbO1YpEK7@>1KKeX;qq$TR#l<`(J94{<fB&I+~b%4U;tSq;6d*8T|ZPdL@uSC6RMP7<I11iH(d7McsP$!d}W{K4m?NUgQp-c<@j+EvroRK>Ol!pfTup3#evYdI(hf&A2N-R$-oP|9%zt5>dBwqsAO~xn0-@<g+}2GQC)_Q#0A}EQNyX~9q@(N4-TwIPfam-uE0MV^o{zV!C;x}fR!01YA8}45N-d({k`m%a&#R6J;Kg|36(58`HU(yBA$z<_rm#c#Mj%T#*Fi`*Q>5>Iwq}moP;Uv6S-eym0X45ej8`0iMq>0(2HCcy4?gVs}<^>aics$r@#&I$p+1?c%C^9U#qSy+UssAi{={IRigNIIdIFx%EaI`e|j_W%Jxt7Xvr-G1m=OB`WOp@8pN)Hoe^<ai+bFfV}t-69T@1%YAvsOa8FXhTzPI#k=u`MTc-U26QFAs>d%MBkE&A@>-iZOh!XObq0guvRQI&HGtkYVF6cX`{g8y)CPO=+;>ciUgSp00psN;S--qU%F|?#_(WaWyWHuB%SPez15(zaCzW!*O7}^@@#F^vJsG|ox^~(0<vdiPn&qT(7f<qsf9*X#b$nJ)X8>QT|qLWnprMfK!J`>%5>WD+Hn!3%Gq5oai&T=V8LLx?+%HnrEji+hZgJXzgGFy6oF>x){+RD#*OGlSuDb`u>rWpT*?9fHzm?dbQvyBqL^RoAksd@>{1=9wiv)vBvi!57P<*TD*#{AWJr!4K|R$H-76C3yB?cD4A_I=Zjp67=`^yNd{<>76o9^1NYukrgkVdN~EtHYmOhcC<BMnpUy7TEPwnkquAPYv<r0=MeRi)cK{#9D2-EZw^Ej;TDA93+e+OVJ?U@Dr@p;#}TK^>kMfzYX4FbsB+W6KUda#eIww;z^u$c?V;%RP6^Eh<gnIANGHDK0Y5>0Wc;Lhp)2=3uJAN8>kMwBWrjgjd_@D7J*WiXud2$Rc{8nCfpf{T8nyqzPNH-C*Vu#wRz#?byJdl!?H}{65+y)SyFGDwN&qq?y{1S1>-k*72{@FL#W~PSp`GXoDmHZBv!mFe}4}=Pm<(?lf`bYq_l%FmX8!*x{(&r9Z_WJR~X0XdzwlaVJ#1|ND5eKWZ!$HYwQp<p8z@5)-A;%nPXQ5l}$dW6mIx+nBSQ^{H+-Bfyg1<aR`s5^08z^X_l(O2VK7Y1;U<$LBX+keN${Cm3pLsvO7>eaZTTZs_&boHbRXi==$iwjjK3U*@S6VyLz$quBs&%U?cyQF#^iAqIs5KO=*`3BVOAky)TfaeSjeLBV$LiU=|>#WipJi7JEhSTWKQ*kI^cQZP#r7$i&r(8-p=u1Oz%03)1RSG8bFrL$py_i|E5hK>(Cxz@=VQOqj>1H)mG*jLOXZ;nZDoZ1-~1fS79mdE6XWMz|k7UX6r{ThxYB9J5fiZJQksQ5059S<fDlE?CH(wzGZkH=RZ&`hiRmt+YStd9=xavTycht?sGb&~SI4t$_U@U3Gdb_w9b7c4Ca0{83sAlnzk<1=`a?`@&iw5tltOHXzeernD}WKzTWAQ`Z-am=#4qvQ6s%Nevg2EJZyO95(^0O3M6qg3_!mdbaElcdS9O+nX4Jj>|Js5bDh2SfmFL<50a`MAMc1b#n=_ZZ}n1w}k=PRs06%4}LUf5RR(mXtvM`#gW>A7yry^tj`*`lND{=j{(L^fyXLs$YK0Vyh;yh9Cjzr3874y*l1AdQ|J2_t1~i$!=-O`SJKiQUC=qR|Cn%eX*CZ>JXkIM&emX0FYjYIQEirgy;aK8PHY`Y4<$)6XV>IAMY5S{wy3u_d##d$`skJMtBfZb2g}dZ%o&MoBt}4oS1v=U^apO0R9YfJx(tibjS5G98rL7BH^L{R@7IZU(x<yYw%ni~lYg)VP0qmFfe@VyXCjgJ^jSg@xBD;Mh8psB_81gWv_SK#Q*ayu(-sci3?ze4*yG#53QDhV(RNb(8yvb!q{gpSVUWDe!QfqP-fFWWOdDp#3tnhR>`|Bj<50D?MR|$iH6NCLCouV#Npku9iso|tyrSQ3_*U?AV-0cn2k2*GH}o=jvpUBw=7*1OzE|#Y2xx)x2O%(&szDnMLfAeJGc0%thw>Lpu68C#U_9(;hi7#-ZjvF+AtISJj?*yA=;Snr)Qr*OXjc__@UgcQZ4%kH<9b3@84Cx#-Us=YuUm;FzQ;*RDQe6TEjmnhvN~}sLL>3K9vdl96YaPl1MVZ7c+xQrM$2O}dlyY0E(<#5!vWp`pv@q(Z3mE>dbEV@8560;mks)yh|e)>mbEW8*NxnN9*{tcd3Mp_J8J(j%+Yi*pYbDRm2$R|@nnxxC`ondxff@6251@0sjD5pB%xDO$9mDvFkH&dnI0;N?@&$j7-KYWbWc<~rQg-fV|52g*#oFjeO>P|P*I&gbtY0pNC_SxdgmB_%8C$4i#gJ9Js$vf(tff?a3Uz}0}a(7vjCJ!X7UtC(F9E&h+(2gs-h^e`8%IXLM>W0;lydK%{Qpl2Hbp<PmI|p+aCV<3tN|`c213b?$zB1_Kw=cYQ0i62yZCgWnBT3INKm{iN2QnV%xbh*+c|R532Z}K|oT?y{7iWolRYi1!z{~)=sx?3=}YSBX{Wl;~JIO<gzof)I(&8hvJ4hr%{6?f13Dxff19#F-T`vqcu0svmt`X9n8)v#y+&uXV!4v$IE<KKPrPr?-R5hC+UQS9V6bgspk(B)roNc)(n>R+^EaI<&DG-fe=d4v;#c1rRfta$vG>9QIO!80shI+?KG`G;jL{jVs<yFUA=iZ(<ask;k7!BTqLez2w@>pv@1yex<m1Jdiz~7bRa6hco;(Zq4>oi5Y$Zok6o&BBF-0@rGdkb)0s_~2Rc2|4JRO&_J4C5X&R~+@9g%+%>HHgV@uXaW@{V5eWC|P+DBMtNewkQ>v>#G+&}?nOzmSRVlOH`6YBJ~z)6yei5&*mb0tjqj|n(9E*o09GD^8+i^1&KW$@iNAjGV<Eh!+M8fmXkJL>1>Ofz6c9VBAFv^T+%SkC=rnR)^nS<4!nais0{>dE9cleK)kfiTeydZ`rr9%HwSOO?1e6=!cwHGxC{bAB8EQSMHnJFBZ0e8)IOKqAmcYp2z0{6aR+y(Q|^sDd4#L<S>@08>+_%<I{>cjG7Q-0b1|-lGKT%Ws@zPWD&iBmz0iF>C}lJFiZ*bl`E2JKS#IhNkMuC9i##-cnQc2(`a^$!9i7t~{e^fAl>EVz)#Pz}223f^bRQj=%)8yM1~8Gi#!>AmK5yO$z~z>0{2HDK@YNAWl68{oTaMUNOmIW2JZh7Nmzp3a`prfvFM6q($FzX}YYCI6a4D7ql_8iQWpy3mCyEXkCYi`Cip4JJl9aYc**+9``6xhHg)5`=Ohq4E`hE7w~SmJsn%uLHH`&U~Hgd3|Gctpqa%?yL3;Ah=8nE&!o4^UYXuzCDGu>afnSoRvZ&XW_RmYioE^0qsyKt(v5qATA<h&Fz@?_J@0*RNnKUyPGXP3PGL)^kWF$+voS2)wi5YEF1gH+AAg%NEl6)*)uJTbKc)KWPl-_93-e(v+7Gy0-)rSAy$E3G%}D9)qFH`6ayH=(gciVf79+6h898qL=TIY@Js%i25~WwvD067b{G4^xu0Hb^fL=m<)9AdHBybuid`ysc<JIltz=0h?A0rF2mMXq{mWHOuR4oPsa;-qmAn+7ejX%;0g*cY`GPI{zV<n(N!SMDIkWpo1v0M3)<x4Cxr^0WtL6Aa$6r%)3Q*xkrJ{NIP4UUw6VZq9DuZ9a?xI%qbYg19PS0ytb2FvaPED{+n^qBmFo51{Of)uv|4`<P9ntAyq+08^&t;hiUhiO<%|4k~%{vxe~?(c-zM49(CSs&N}o0I|+tOFpvc<Ycbl(eVQRckrOGxk!24zT(?GqIzJ5jFM~()q+~)-V~M_x2QJ8+;jDoo$PRJ!|T(fBowRU-eh6r4MSBg569nWlszCOC&k4MpBZv4KU0H@zFZ_eae2=otP?D3O#+n8ye+1R?D9ff*Z^~YR<=KflNVsjJ~2VE$?|TE=7{^*}{P;rqG;RoZrjm2x1aeVu|LKMW5hS7jBuhmZMi(y@Yu#3%KCS<2kl^j>pAJG}?(8q!>8u<~=)vi)?j6jixH=m@c?&-oUH7G@x>v!!U`OTRo?}afwSj$OV&EAo+s@PA%v2$G`oxK3koIY&JVt5jpEvMB8lnAf(x^zq$z@kD$jd4tgw>RYy6Pd2Q5WzO=0a?ndzO;BvqI<Hvt}{U`M{d3ZD>>z<nYBbxr6jSV1di8^@{ji-S>YBMCM!KtaG&{?s(PU1MmB#wt^zZM0SUnePwOq|MV%^A1V2tSk3Zd=-NDPZwjJOQR)p~yoSnt9D3w-6j~J83#ve~PKWPQK0jcPlLj5pgIv7|YX*3Bj(dv5>=VSV#qmFpNg(;hW|K96t#CG#~EUz{x|RT>e?37M=NoLc-;Y-#@6<^UktpUc8gFRh*(SX4|Bk5wpeAmJD`dV{0zCJc1b$1(uYPvrC-kgS1f<8^_ca1aQqRbZdPQ?SO@#brGaZHSjZ9JVEKA`~F-}xVuhRJUa4A;=J%ID^t5s|Cs|wz;RtC{1_Qsgqkq@>u3frWkyb6rc`-TLV&%R4NJ2f96y$!11U6CNBxM@`u$8yXQi2}SPE>^HYZ_Lw9c)OH7~zhSQ6E(*Y(!m9qj8p{-~+-XEGMAU5a*mBt!(ovu9+J4chZuZhC?|lH{G%)b5&Cq|y8;G&7q{#c}4lE`XfgcH9_Zdm=zb`G_Vunw!$j{r!E#7hnIcmFVXEc$bbFjg#U>|Ayrk90ZI+yT3XD!8e;0vBe1}btx<;uGVP1LbVWG?COS-!rDqm=P;7hRdx|XZ^LTZ`4yhsr^n!Pz~<Qi>(!v&>Q|Wp=&!OsPhMglk>C1#d;TJy5BGaem}F=ig`_shfVLFK5}-U4^Zq<!bOo);aRFxNk%KoLI3r1^m34AE*04&Q+i6#s=l$pR?SSuvG%5CbWe>nkN`y%CgfWzTx(6HZ_K5isaqj%|kMauqjJJnqj(LjXi@Q$zsBn+8an6}OkhsNk{8(AeKv6PT7~gcl1QHW9$%0V@uRfd=9y6U_Mj!+YY?8p@3g?&NolQYH9J43Hf=FqitzJc38FIpDP!6#dx=Ma3^vEZm&Jx+Ed9~|l9_g_3d5%;@$l~E~vt4-LkR8<>H0u(CiWw4=SCSh0_H&e)u&S4<ZtBVgXoFBRD$d}z1Q{juM}!xhWM|eGAuFKGzxz&Rg@ZKkjj1_!1y0$rWK|oQUfcT|Z8%4_RP;)jB6TRpIJ~v@-Z;ZV(8n$n5wi{fDg6A&|N1)q_}kZ?e)#rPqYQV0H|hGP-&5)BZ@v>g*FU@#M=9Ph=jcJ()2>Wb_2RC-NamUVHH!zGZ7Tbn!8O_~{{8nvvAza$Z1((NKOz+<v9KGGY-S#^bW-23)<JTw&odr&h8ez%wxPz}GG5~`$b6#C0j)0$vZ(^Q;j~Ss*%DRl^5hg73drOeMKfCa>uBF0rk<~7u@0~W<;3v{BZ_!<LIbB2CE1{7bjOX=Shs3Lb^4zAJ|Ey@s$f1Lol_<7tc-70zWqHx?+shd!`EI(z#L1O6w;&=(T=()3x6<2;c`~Vl&YAsR#FH_5DlUTvghj3i4q$ZNSDkgu={&A0zA7}M>0K1Q-TqtbRHZ^C)pvKDM%H^)Zv@iuIzoAFd8{?|K!hS=;#nEv|&J2sfHJ~!mCqNZC(b9Hd)<no*;FtUc9G#Fq0``hb0AYYN8hC$nw#%$M~)QdN$?Iz_uPUM2b&%H^lhOvA3bG?K7fr)LSXC@7dmY2Lt=z@;|w$kfk2{4hKc@u&4hYke@+V$c29xtH;#i5fV$zBvl;(;OCZxY^qcQWqBA|W*8BZqVV&r-eZiYlIJl5&P+qh(b6K)bzmdml_jIjXsfbc(Eq`_FHC8RPSZ{>u$o81`W3o)vnk~g>D!35_J&YlF5*HeKfK8!Y+WyOU%Pq?fOh1|L}Vm|J}m;f<S>*$uH)BK@o7@^Rl#&z0+tl-DK}yrh#jZYw$2oULvm(q$)El7JSZU{V#eW%K&0?31|-O?uZ2sx_abHCS>^pej0W8Fs;?V#q&URbx$!Gp)8xFVMv_UTS9B1oB@HpTq6}h5<FgLRc%|^$-)~|g%xjr(A1bOu@$*x1_Ap0lQxM5x*>@X>2WE?<zvQScCW~E*8<ByIQ`^MRH=SXI{LkhwJ`QWhYynSr$ec|3mQsRa^nLRlf=;Uqo90eD=L!F+BmBIlobv~T>E`&$2nh?(<5L2_)Ss|J>(o91(5!j83a6+Eb7sdZAAC{^ZVa(>4~iqw(;Z^1@>1x)*&=Gyr4W?|Ymgy;EC?S%Fvy7|Qi&H9o%>_0gc~{lIv0F=j(F^AOQQ-TT$2$i8(Jncl4R3PmWo*g2rCa5qavf+2+HY?CHqc)n<;i@F8|Y8OTSHJ{JbNQ`UUa#5`m=T1R4W%xB(<9$(AZM;HB{h6=LpVbzb$h*(g;d%eq6Iximv`NI0T{fLs@nk*Q9|3Ti~Ome;cBLbs<T=6IX#i|$dR#edbwRYS8)C3@yzd{)9~=Z1x4j;T8mZft@S`3Ypy^7a9R_S&k8)*N7WPl?TNOoN&K)!k9x=U+_9DOmYtHKSNtmZ=-?`%3Sy@%2%=)ei5v0U~s^^7)nCU7)~Go2HvC^TjPS5<HsHkEnwQZInlKwMCt~7O{oha~_5@!aiy^%m2@iA>$wRg;!ZUJWsQ9R*gj?Gv#nA)Cgd+h8t8UXMJ0gD2QXN4xkwJF}g2mx?|N?K=iO94dxjZFKJm9y)7*{-Bvyxi7-rgsFc4oE1A<3jNo;fn(rRrXgotTDd?2t-PeX7+lm=qNueJVx0hlpY$ZII!K1w^ll@jD2xWVc&#=eY;IYphHtlM;0dyxJWEGTJ2Wo)(Sn9E>Kr;{uwmf90lI@IC^Tb`l`gN=|UDR^%b$-z)m4}e;zH)fW3>}r@7<!c;J|MR2&e^oC3kLuR6T{=n3KZ)1k@v<411SLHER+cv>bO~n8)Rgaz`A&Pa@o&2T~+wqxE4#Sqv^VVU#E>UX+tDTuut-CVv-8<>AydhzFl4U9$pq@9DPx81H1V0N@lgQ#*M<szGNt}(tMWPkT<P#jwgT&iO6}+t6n-CB+Q$#fe`(I0&6U@u#UTC47!Z4*{|Fo#X$$NC8`arj6G+RtHh`{#@k`h^#Wu>=o6I$pj??bkcO6?>$swFKBK%GOJYQvEi@&HP~Qn-B-6VN{g1a)R|lk5LdnHsGIWgQ0&<7)%%sH@f<8spKdRpo?h5PG%VqI`@R%tTI}P~ia^0?yi47>$rp<Tbr<>(2L}#07;><2y68w5V((+7r$wFFBh}&jFiAMUlw9lgJPx{ds>YxUc(PHmOTRMl|k2M|At|xB0&G#BrKO!)=;n;D=);5r=SZ0+N{o+^paDKab5l;z8wJZ}WvaOGWOyiH(;JDG;tg@f+25t-08^=0$376y;tOrR#)Py;8wjA}EM=Bt7*6V5-k=~)eYm|8NfmLoxnSqV5r3vj0M4XBI30J*ifTP^1QUm2>$VZRBMn|9U5V|`?dM_N8*UT95ln4Dxv1-i(fyW>C!{H`S%qkCj`fWssnSS{>LD9c+R-WA<PqjEP*(`x1Meb2gx(EVga<qvC=y9%R-?rzDhiY`K>UwpZ`7mNh*-6^0Rg-!NClB~|`TnwRg;AhOUL?$MoUhiEmi4N*+a*IX6&;mm<M2K~gb~(Xyt;M6u9l%nR>xMN>*#eV4h15iED{@+8Onio(_+6!E-$x{;^s-Np*>ectc6V#<&9dWJWKiy19ERE{>u^&a7pprh>oIxM9e)rKvjRm?ZC-2^NP9SZf6kcb+c=TjAb^kT9s%ac{~4ow0z^cL*`jay$s_!V><{gf^T)Rh&p-2BFeg3I%;}l(Iab24ajD&6Di<owI~Os_P8`JUnh^x&i1aifWlGKwIV#k2p&hViRLlp>>B(;0=r{@LCKKbW#@>tE8;oB#OJ8a{U>8hfJR@ko}-pRu&9WcJ#XwDdBMFwa;-%M=CKa4IdMuLC)QA-vS7F7^HiER5M-rzilt?IC_Ai-4^wE>X&Rea7TpUC9>WbBopB|o<Eht<hZiN{jM|-*d<;(>UEt{@DbCA)g(-L5q$#U-?K_%qav2zc5r&=4JW7CMS-37jFELpLp!pnl&Ef2_%)q9PTaX4^D6RHnCK3*KHz-!^Jp^4hwC5&zDV4-Wr*pfhmM+px-<)aff&LQIz&~Ds+i+7XurYCC_Ya|&Xsp$#Ak!6O11sbhnrOPrOql&nt+Cxo7L3iKv%f6J`^~G~2qh}vf$|Bi{<_hrGn5uSKBm~j)oK~@LKg#GhNsTc5U~z<M|pNpM74Y|IZly{$2QF-^RtbpG6k;g8B<<{I(=X0gAXJkdu`u!yRwA!+4V<5Zy0#@XNNMR36tqlVF{P200tu-^e~>Z-R6$VV;|DZYS%;L4mV{?-Ok;im|ODeVlob6ew_`|%t(*IuzEb=MxGoQVvHe=S0uP?ezW!Afj(6Alar;Vv{}!3{XE=?j<kp}5O~A9o;YIUxnB*oy3sS%7||gTMxz=#mZqU#b?xbNMU`+yUO0oW`kW=l=&lo&5Op-|D_k_c_0)aPZQu(n`Z_MP%u*h$4>vSCTJ8LrH&>MWzoyI|(*_B>gG5=`=~JSfDI(cq-Y&j*kjZIaoUzM7IXF*OOAIXnKIwSmw8SG4!R0&hMNi)p)ualXWLSm^^V<A5B!PyjNY&19FkY|hS@LlM9l!C5^BvQ2l1r?g9!k`}h~NT=9kz>rA}iP7k)FZ5H%74|+xQy<ROMpidS%vZ*DIffNMO!=`^5RH<MLG_j?robnd*(d<lFZyfTqtVo{cZ|0451>mMHxjlcO;>UOCSV!f^UXEA($$gE)I#_h(1zOo~1t7V8&vS&kc{Me6nWUAt^DdWj%8JYIG!70h=IQ6d>pyaO1_*l*8X-Ih<qR_PiL)@3hwMsOUGxl}uM(4e}Ws{sX6XrWUCkS<{a;e|anZK6BvOm-qw8=ms}R_#f5-DwYW%9Nq;belljMg3*CfsP5~?fyLHSA&mfngDI%+5MgX$Uw5|yvvB8+Rs~DB=0aJ&E%pG$5a#OP)%Q^L%W%r7jn>ss3{n2FD4Kun%YVLyh^T&Zh@by=ghlKE@`QKU1BWqsSb%gF^v@%><`9gKrFk6sxd_>Lw4QgVu~~|sLQ(UC%i?3pdtCHa0Q%v{K`*v1%1h*X)bv9&fZq*%Pi>AWk?$dO-&+fWI~fBFZeOxH4|yS)aUQICoBDKMxR!V+BMlIF)wFAN>MkaO{{}?x8D<3AOE&GbWP6E?Tk+LEl#bNUhvSN7r6Kmq#>>WtcOE&N>GkZ{G2cNce-#r6K}WF9_c!vs`F82U-<x@6ED7LZ8>)ix!$;<;_q3u@qFLIqG9v(-`^sZSGaYX25bm_9;D)^h@hk9$w<dpQQrfwK6e*lZ?QknYw_5Cxk`|0-(Ei7K5Q7Dh1e87GFVH8;!ha`aD_8GgVxu(HGKBVcf9{+0%TWn^1Cj!@u^j5H#-v27yo@(pxp!WU~t$ta^ABRG~9uR+^8-9>dQcwMxBrA7(Q;kaB18lMMoepB!%6>0p#pn;G7Q9glm8{mGKyYK-biHSlD`ek3bg(JGC$(D|pa%5T+!q@Ci*XoxTYo$RHHxtbPL4HzuUXjIAc*BE6ynQ#5vjmnEqo*n>zwy>{!xO|fPMcuUrW!jA)aBKKOW7(BzqyL>mdqEZ6uV|!oc60-z)DJ>FusMN~AZ6bl!j^~O)i+}a5G`LtL*OeB&I2D^_s1g|gxjRSCS;x~h)S($;A{JrMSYe!3!itd{6QI`csM5W(I^IxM%k9L)lOa|qk%E`F$M?u2;-q{HEm!&NOb^c#W2=<E-hcCv@#n;{el2Bp8E<nuJg*Z%V=W8+UTL7b0Fuwka%!%J@jXCVZFwrnYu3x5#!(E@qx<{uJ*|Jpo^hM+o)T}f<IPbMRB?aJjml1e*StR6j}=%kqJ0PS9svGvn45}Aq%^cBpI^I9RpS)qrzK~06BGs{=|q{BF=hg44CgXjhxA|n`P<)r{GY#k{kW#aF+*h{#TEeFvh_Uq7C5hYWM&fwDwViH(g|Fan5;}dRZsgOB%F6vx@m~|v|OKX$8eugv%4k;rwEzr(gvMW^VP<(B;jR~hr4P&sm*B~F3=<p{{r@cNqH%F{_oTO+*%!!W4tVde*dNw1AN4Lx{~QS6f&|7ug5PMV&I?77>QtET4dE#gmyQAU5-?>;2^0kgQTC^=1;;W@d8uNhyp)>RNdz!9CH5U&%wxwaN#3L2IG_g`?l=?w9}*THOIKaEJtR!FkwLF!v_Jh!PPSqpU33Yx=ZsXm{FI!F01voy3aAeE8S^*Q7PBU)1lNDT!EC+<JQ9u#Yx>>jcA<}*z@;?{a$gud?naW!l`C%bKPxaUlOi7q@cZj=i}zZ5;f`79~N^E@4q#C^t^q}mzPu5Pwf-g9GEfVKd!$FKg!;O1S-Oh|GB0*szw*ZsMF1XA=Yc;SlRas*sf9WaXV$t^KSQJCVg~SF|=P+P+ni1{H4yl9CfSU-LWXbjW)peJMyW#X5^?cTj4^A1}I?p95WtD!HPb7BKVhLKu)!;Ys<`O-w>goDy*{AI;kL8ZD1m#DSxTI(Da+NmQyX|T$?yltP~Jl*uf%?v%sHTFJn28UXDT2b8hO)5T_jwk9`0dZj-jTOCPf|z_lOpZ+hP~>0zuUJ_r5m4C`i_=DPf@|F9;wk|+gMLW6Q+p;r1a0H42xGY=-x11Si^-1&W^Pn4ohg(=0<T$brmwoJKC#aKQ7C;E7_>vOWm*w%^6x353_@a^mH%gdGi^1M=gef|5_e~?r`)Ss^m{VLDO^J7}MMEwSAez)1?d`fK0@OI+<08`Am%l>zMO{EwRRlr=IV#C{MA@~8Aa--_-N1JjG`fp|e<DB^fZxE(G-Au1blJ9@)xxg(Y7lw~0fojKAPMg6w^Zy&1IlVWKSnqxAf^~UmJL&76&dqtW>KEVq=XuVbKkni1^GC7A9XZ;c@Zsevj^JyLBii`+zf>eZuju-dpIRdCKm6lwKmG81BEOy&elOP_|NFmRU;pVffn8Z^zkF0t9R(b>@4wCX7nfgrA4&le((ihwjs5&9-~OYhU}fLx@G0^EFV~rPKCFQG`KO}HEZJ=g@ns*po%ga|;p3<smdJL#_y{ii;`dK0ezJKxYDf>IX6Lw+z_(FhK<%Me3nPpj=GI!Z9+9vt$y^UXSofumtIe9&@t1@^6?wy}4>ISUlLmS&K&X&PI+tGeGVozqmsY#qIL*gkn%VmX43zb6?`z&@&AaFrtG<|!hIgEJgU?ImTW_?C6;0fM2BhL96G~oa*GjOSP|zWx-|TJ^%DPc@@d20hlvxdrpob#zejaa_K&2zPu}eRnsLNrLKhPiI%2X75Q9t1Il_vnrEAcgYC=-{XM)wg`Umc)h%2h>yM7@tZsbBax1ljbMT$Jai@qqRBQ0J`9$J}O^wLVX8yl186IyKsD6LD{hv>9XP5l{6jm$(1qr|dHpNuT*s4kf+qe<|4pE{Z#;axpwbud(s!Wr?<-2OG;rvG0?Yz9mIR<7|I|%OYZPdc8jX?re5gHy})$8?CimNjg6{o3kM!9c+iz$9hNlx?N<J0dvbwzO3n%CRN4**zbW!GU&|+yy51SH|pYew1TNfk?#=~9$d5SO^v}+?ev!kJ%cT!h~NVO3a*9L*0lk1oH7t0+v8V4B!bZ7xPzQ%ix%GtONbE!<=#8~asm3EeplBmWb%7x?@~k~4g6(ZrK>}xYhfu1^+A92F1SupDQC!y=({~;zVNew)-uPcj!I**fG7L~b>v$gw`QmH?cx&jY}S$qLPowo^(E+iHbf0ufzZ+aDlYQ}BBEmz5zPmdb*pXm{30F)E&YVC6G}{1OzbFvU{ToT=a&2x`T6#{0e!PYk!$kW2T_~xMV&CN;;O`9-P2T9*Rz<LjqSpC>&9VLE4o7Brbcg0bwe|Ao_%l<rUX0<lhiS54|HPk@g2;`>sQ=8I)I%)mZinc0qq!xaCx<Et13}}=#*ke@=>d9?r}^2Fo3KQ@E~{lt{*BJB9~In302CkaplkM8!mfrJe<cVzOv7A2cDzw!BY^Ja{Rc7*(cvq^`L|)z*8U2;y~zJoxJ<?51GcuWZ(r}4>ZUj_2kcQR5H2;%)TkbLZk48s4l}t;(~6osNq!g4){Xs2M1Q9r>2-ZSKyxw`bPcGV6aSfz{-phH5922h_?UY{$6%WIl2yk9%1Lfgi4m4d`1-;5zocbd*S>z;_GcvW5)T}>s41b9h25OPQn!TiQKQUO0Gh2zm2ohMBU{g=tV9J-EM-G)e7~`xKSRWQ{aa9WP@f`JkK15uT|G>$2B|1<uk89FlW$1Z~bct6U*s{2c=ayMxf(g4^XfF@xC3uQvOb=tu#g?<ClVX!~fRt=rFJCyT(-?X;@zxU^BWiWBLGmfri!B0fZ#+YiH`u2g{HDr*2cFDt|^^0#wGve~kVrjz_b2P&!c71UrrfJjCc}xWkaQ@5UwXfacn9e8VGa?}hT^g^0LtS+{iGxc0aOw$WhS>aHET3dWy|4^i^bqO*pr)UiwY^Cg2eYkWWvYqLGOQO1aQ@Gjp(Ipc<`p5Std!e^$@Dt{^%p5Ivv3s7%S{v{iGmQ@qWs}$ffHpU_7dOaJmbUXE(5kCo)bP7U_TTdAbp;{foV}w<9BPk1XBOV9FUL#7P1s6k!S+^*lG8mnxDb%6!ZrvL;w8#_Mt21d9m!4%2rGIr}!%;-uab61}V0B)l(+~*W7e*PFV?+0qx&6HxgQ>fT4xk1PH!(^}>9a3}F3v}0VH~4g8#2WNvR|K}yn@!|+SF~5umQedw5l8n1_AHFE<b;Mi!hT^9oAF&zv|12a4|ES->-{#Hm6o;8_V=4nbD8-_vrwqLe<6JObq*2A4YdR49_@8<LEzMfy!AtdH618W6Th%%|d;q>1B{*N)HC$TcU+xoII+`qG=>5LN*u->;rqeP+knmexhg3$z`2)=*=Iu`Lj)~-5m?!T0njtHY}wsZdc#*nxYkXnI+8<28rE#Ef%yHjbRQjzw<~Lw^c+R>tp1>LE=TAJwY7^bepnyfVuOo^H8gwOw!>k0jD}X<1$mbD?XKMlvWGHPMw!lS@H?hM<1uk8HdhbSqYQoQKV%$f;`r;&8I>Xin(Fq=wtn%{JPlcIv)s@uG4B)aF*$l5Y<xbfy4q6OKid|9)K7TR0q~$eqWki6jiUa2o?Y<hWQ<}2jWhfU4$5;AaC4p-;ZCI^E*t2eE;()xJ4@s+5NK0F-aq>l?>ZN%4|&7sP$HGBf(JCUw(GB`}*dunt_96Zn+ED7oZ_V-xKY(pPOHTL9KF-?XGM1YmowfkB>QCL?CXfa9LX3*=MEJt<K7;{cL!e?Lj%`?$K<ls%G0MNrAVAz8P#~#<mJlC2&|uYMFDeP!GpVsFimF*6j)wVzuM^Nz!pub7W-{xJJ?bNE>^OM$Y0n!K+#cB{2BS?1#5liAvV)Nv9m>M6}Z3qKRu>WrO|5`hPp>Cyg8Pq$owdj=?m~{W*oY=RH{$x2<#)!W!U)Vy#CcTh-<qogj&&fuN6T7~dH6+nnUb?1EAyMKVYW+PDtNolNL^!RxP%P}ZF*-P{$xpmiXyUa`5t`b7#Ck?s@|VgYyxi&W;j=-3PcG><_SU65Y1&?m)hc7rP&AvTrv!Rw;Suq><YlkL#&W^3#=@-H-*DBdmRhmo3QXXbK(C73f})3TLVHyZ|7DHTm2_!@>}$TDV!UQTmpitV=uxn#|QSCrsX74u=2_5W(xxI0<k9^@^?tQ*%g^B#BBwdHh94=RBy8qC%te>)288+lifZmjbyI$AZ4m}@|Cu+voroYI6TR7^a^02Gt~V|;q+H1K8#Zn9r@D^uTy#T@;EpYdQ3i5!&@IiGumP1f*x3A#^^1ZJoPUB{5p6OY4iJ$>0hjKCZf{};_h#&=-EEl-9LFTGn_tkwu(w>NAS|CL7XOp~Il4boD0<t3?Sm&L6r&fydjnlppBcgQI3UWF$$Ts|=Hdt*@-Og*NiT!-Y&IFs=KLt_D)%*e)x8(t89s$lHsyU<Y4zvwujbj0G(!P?(=vmdyZwG(Y%_81s8sQU5e1X<X4+VeLp9zJl?1|@1fX7HEj4_HHv2RAzJvcdSP!UymStZ537qgC_G77U1XA}h9$?r2%bs7i*x0i!qMY4RO<#77$7Ah_+7Ko2%m^5IaomngA=0+%0^Xoo$-F-ez3X~bTvVVgbS_;*1}HWE%{JO)&?SRca(U^sdafI%ZL8wvl9<EBXA7;O=v;&`plaYrs4L_J#skK<w<{}-ZrH9Qa5p2D&AsMDlg_2-LNn|5X-dtxy{J1fZl8^M^*wZ8tzY-a+e-Mw$4zkK~#5>TtVhW-DxFdGUlP=&Knz1TK@{XB*L`l>W`jyt11Wvu+<(iiqXucT^LDn{kEY&e8U%Gh^`FFlEz4nJb-^#Iu)(5s_jh)rt%!rnmQb$AG@oT6j6PPvOVutfdsL7;*nXO2wSYwPkHIu8&{q%go7Te4m8nTE>JakAS<sbP85@<8&Gk!@+k3v3YH4Zt6Ar@3t}|5sNPPaZ^GPk(?_Ce6XDJA^k1%$!E6z|1@Ah5Os9)9w<g5i`{+$_cS=BdaoeQ)Y;($ORH^UX?|w`c<<NtCb<jMd~sFz#=Um@4ztut7lx^)Mb;TIl=WjrTh;RLWi-G`u(aVX8G<`3nE<49zTOgW^|m5EonIH?xg*5WQSeHzMe_Sfz3@wHiEQK#=cxT%wHhjIHpqgs1&9aldOy_lHN;JotzURDggj2b;m>SDbcYWa1N!@HHd(K9u<0vcls^HQL4dZZ6TGV(Y~&WBdYTJ8!%@u0La)36OykRa{94CoxT{h8Y@=(X;}2gEQl$2!!x?Da$7yb$?)ZXavQ5m{TLMH>sl*Gp^tCfcF(asYjX(4WP9<n+c%iZG4t7ECIjPu7Avu1pJ_LL%Ilt$=Jql6r1XB8v){zgK3`yFzS?AlSqlh9aQLSkaW^dnuIevQ4J8>Y>nZ`!9)qJuhCj=s_t6@vc)f>P5^9BY>fECTmL=BLM!?KQ4J%t^9Ptlxl8!_JO66W1Z!;_Rv=){;z<>PPUxT`2Tg$Vv>Ok17hn4|4jiU^un-oN*^^snGCLhC?PCDr@3&t9qac~LN*<#Pe%U)HWBB!!1V(ik0TN?{4NISzTi3!YiR0cwkMmyI;o8t+W_FsNG)qy8b!8TO~RGEKMT5JrQF;$($lQI#_Ee_037ToM!^cFN1`n`PYM5EPPm3ejs$%~YeCGP}~WfE|-lFe&NHIpv1?IL7`>vv#by75vEm>774`&HYmn-t27mcy2dwxd!-(++)sz53Q+-I}sjsA46xvafkoa23b(fJyH+R40>VpKF|6iK?luZhvl)&baD)UZF9NH*gw-FR~;uGN;NAWkM{MCTYO+xxJmneTKOOF2^!Z_hFCm>-~Q5U>-dWae3oLWEE=>J_U=AR6K~%^c}J3>a9Gq87%CNQC8?w73J9GI)w5)WLtp%F~E75d4}1aDG#8|1v6+oJSL7Uu$%!j%!qbD(ndWxpYyGlRaQIhHg~2A(IpS8lnzxr_T@LI$HHV6wKF&p{s)~plqv_l<^mU^<`(F<h7z>9*l-Z2K!O|zMZsXx&l#KY@-84AzLsuSi>GmWx9OhoCC%_!6Ddsxs>_Np*H6~xejo$Fpq`Lcs_S=)y7W`AIGF^<xH2dpjYA=p|C2%~Ek0mD=#m5Az1Sw%wY@$i;Fm22N<-uoE>ya>g>53K)04=Pk4|R|vkTDj53@$H&%%?<zKS+d>8d1?>McM@0}X7or={R11TZc_YSbIq0I|jAi{ujIk(V8f0^-B{+te~m+R!`sctk|Dw4*4m9|lrPrjX9<Tg#fBEzNA#L>0)oI7OT;1hh(O^wZY!-Sx)!=M}_C>&kb=PuiRse*JlNeVcN5vkYw}>xohzWoj15x%4rX78VaT&&DBO@D!A+1#KFVcnuZ5gH-t5Fs$U0dfJ0<K8_+-Wm;k(<B%0ZsThd)lHgD$2gohDn1oHmO@0*TiMcieF)9fj{4#-zKJX%0PrxC4?893U_b!p~&soUy<*i3B`=9V5kmwjJ7Z8hZ6kBYHRz(jlsk-RIHU}E1)PLRunK|1Hdsr7@+of`$iPoV}Q<wTPJC9be#WGNHW17N75(tcD;@RKP;I@(RkKh(ryUetUD0SuxuwW@KCUUt()Or?rqPqUrtPX2=SUXoR?Ik7<X5?r|1*y1VuU~-=wB*0MO{Q!_wSgPM1*PVPe%3`<4jwW7oEs+^3t~R~g?n)M!_TgfL=V7%UObj7!}(=XrH^VbrRu;epx&xM&%aUG1IJA*0b61DR*k%9m9)F1eY!2Y7|_I{{b)!*)D{N}rBH1MZ3_g%7zY>gX%^wQefu{FA5*nh0d*A60h!k40e*X!dLT3cn>g`QZAxDCwv=#iMt;A9aXvoVsm?RkgaG>|`t?D*TgVoZavg-mMsbXmfR;CFz9(Y$3b$rdrPbKff}Xf#O@z=sd-6i#b`-a@)l;ze$1-d2>+Y3`eHo)G)f3h*<5ZwCW`4`^Fz988;VrmcmrAeCZ;=&Cg;*%IgTg+}o{k4~K%nmfnK=(i+KYL4EaEK6IwQEi`m>!mXV8TYfPsQr!GO-NEI&)4rhGHbpyVv}RyC)CkLXr)I#;l?34|BsacAQkWUJchM54>Nm;M#-kGph(wNY8nMD5&!Et`X@+ylvHXLP8l7AL?|50EH^(I>X@M?c6`ex|3(9B7PA3V9$u7@LoZ74k@ew3Q{K4G<h-0CoqsN;W)p#5+(a+fuwCJCai73Fr2s{{BeyPtuFpv>7!CAKOpMDdOB%;CI|b!I<A;U&W?rWLjvTti`t!2r~MJki63*<Q`OOcohdWmY^`GseE7FTGY<*Mi53RBvNv%UQKC-MqeG(hG`P$-KWYhEFWXx*m+PNGRU@HtT!_vXH{sw{I>}1Y3S0kui%ABriM%tgE>G>1>>xh8+TE)!xbkS<#-0Ps@&oN3rfg(4KyUcqav2c*gU=kY`jR=nyxG-i)<@9x-}|Basa35Zml*#J!LsJ_|%xRcu91)RMcAXDP^`82~jw^mBZ5Jas<ekAkF!OWO7=cYb>dv^Ne8A6hkKvl4P~uvtx!=3-$L+sLfVH+tpCl1mtEqB)+By`Zy_C0}J;>PniTZP6>;Tc9qfW8l1h3X@>(G-P@!Mx64VFDm7ko-zPqe%8H}tA`%<2>s(Tc&{9G)af>UJNj>dGP9mwJ&gk_2ZV-)5;|T)5O3cI75g6GUr=c(98Mj=SQ!<M4up4FYXJ3-z$y7{1A){^&FSnNsD+gEOoF!}&7kT(K^nAvlg)`n%axbtNTSGlBVK7uR!9P@E4B$&xRiZhacjXb%(d}P{tg2Vcl4EyNvtad*bhB|1X%M7N?=RbdnFlI(rd{or;xauuq^}AA6Kv8d)itc4^L`Y*_GwOQw<6G@c$<1<sTHn)$J%$1SMSV1<4$t+KGBI<m@vMAntctoQpMM(b%isyDh3?6rdSw|C?IlP3+0psD}Fc64X(vX#r44xaLhcgNtnI{m^lqK{^i(bM`+@l7x+bMUU}9xgyERig9z*R+va!@NN1-ENGPJ}T`of|v?b9%VMrej8i_6qkCJ+9NJM48G|W@S<Wi1L<d>{aXUgE#QLhrL6SCFv+|820c23MpEZ%{cgiHB{#bY*FAwDR>=qP5B3W1p4?LAUm5G#=9JuvJK1|5;HLJ`qhpIhS}@fY?>tbera+F^}z#FXhco7IXvr9w;T0f95St<by4$V_s@YXS$8{%WFGAeQ5K9E%Dp1+Y-055IGua!<AJC&j>I<V{xrVz&6gUSWy5y#TPA1WU{1;><f_oY06xs0zN~WHnMK_G^L#eQT9klZ1;YRZlUG4B-CgDmt<58q~-W@UL{Uma{!u{1Q-2zSaQUwgh9P$xZO(Ej$;4jFXC3SVkrau4QWj;+-aeO34KzUG^_VF`QCz5{gw(A5io))x7)gWHBWmcc*YQb+k?Is6J`8_msKTxI)z}Dl6m0j5!pOj~b7qIUXy*ES_=ZZS_u4ks>JrR8t^mYwl?8@tMwp=R1V#>>Y$U<TD-Kd<BuwfrLKp3IFQqvMXQ^gGY521M<H;6vBWSmC11&1i}QT9a?XWrD6-y0RA|`4^ylaW;aRY41|XiD86g!m8V9Q&mO>dVc^6s9-Hw;sNKrug}o$CaIQlgal`t3#M@WZrd|{iCqs8np~+LTH`2p9W%xc;J3K`;O@D{Dh^h6$vaVBF;Bb|ml|~#$p9vP&6GB<Qp*XVx*sQQ_PpW@%Q=BQki=qThqZQ>KZx5wul_9muxUm5BTIKVfjhq}iyg2T&eaihEosTYgrC8*S8-w5MAeS;Hh%(fSsWPXQn9gce2V4a)TB^4!iUBurwwgt=54-uOjvMI0cg#fsxm&B*u{xw}ZG}m3i27vEwzdWpsMG;#ikSM9hN@Ad6eMPR)h#Kl(fq+I8brb2)jaDMCdzvXv$w&cg${doTx($S>}5@Cnlp|aH$e%hv&i9!eN;C|F{oNT*rkKGE8RAwASjMHMjU+RE+)n>DA1;_peO&1DBKdvk?WpwI=C=LP4CzPw`sQrh21Ai4yue5dYrx#92d0DU`#GA51C%@W(r?NHSx|(Bv2v^g47Q-8MKI+I1J<T#njvquZa95*gRaAm(!<NAlU2ZVYOTCsvJ@8OJ$8c_ExfMs%YOcxG)#Rh;x7Z=)TW_H5CA8eg51sZ@kxwTT3HzEgx_wmNwCe$J4mpF^Ri^1Uc^^IyRji(wO#5yG5)WP*hy;qhFks#Gx~zV9aw^x(Pi0oXF(m`>Hy=1xXI==472;s9x^Sm<n<SXzmuRBBXgU=Wz7mxe;7+zS*%LIa9gz`DRl*xx8hHQyUk2tjn%T^t5RI9L#f1!QBEH?&+g`e*~S#p0e)IR1BJKw#zIB@yW1$`5Pr)YGaKZxuK-A=2tJhMo?aT=`qb^gBjwKD15`R=KX_r*l<rIv!$kuKwLxMyCG_8U=e78LCD3UL7(e5)o$mwFJU<R^Ov{aKp|~3W`7U{J?J){I8<mJ66w)32qL|*y+}xeXCn^*gNAI%{ts*%@NCk0L4wJoS2M_|(7)*NZfG{J5};rvO_~?)bR&b6X!Db}aET|t|DInwMg4ZOi_~i@G+bxd5(R6{4IgPt*J(}%tCSRf-L#@B%}aFFE1YGHz2(c=vXU!n*E9R>mu%JYe^jlqw4Xw3#aGAk)zj}~Z?EvMF-3Z?Q8<Q=7;9z>K013wU~>{jjMO#u&9csUjmIZ^a0l#;55kb82CX!jf)yR$sI#BwiMT2=q>qJ3T_iMI&wJg)=(d;FF2pkyg}LukYn5+ANps*BoU;(nIu<%IEuAP$-Jtz~CP9NqjerqIva`+4xET@S=|)71p1dnlsdf<TJ%}Mph-mEGf#S63?-P-pwLq<}qHfKk8%0=lm|;_mZ!~HZYM5eZCt0R}-sQsO6>dL%HtHK5w}$pn*j+nHowcqO%n2WQN_M`+=jAocsHyiXi3pt?9WP<`OGC4Sx`)!`+=30-wz))(5o*un&N04o^ppgt;y+QdgJ;PU*;7EWA>-=wo*QyFGYBx(kpuT&5wVM-*#Tfq`nF@(-*x+GIEcmbu;Sv7C<;f{_hIp!=#Gs??Ddhzr3hAE$5pVcRsa(q51L;<z7QNx7Uy5pfqlLQqs@q^(JPn6Q^|X;m!(S6)sd|Jzs%&FC22dn!x<+y2y<U)uS!N^W!gMK!pdL@-jA^8Nw-V*9T9HVyD8nlRz=;^v4>1)TbScQYSiXNzat5bjqU<;kD{rzr89acn>>sUb88v*4z1#|!igT0^pG+s4f1DaPZICN0LDNt1~U1@Kd{z=lVV50Gs~Yxz7F!{ratDec!h&nz~v#@`g`uT!VM<ZnW)%C4(94mBkC6T-IyR;rvWSirj;th9D-pL%fil;dG{x^dL>iKRzdX2Sx}!X?y8YLqdzr#1OTByIFSe!iM8j~OI&7@CkZLnLI*M#r8?EdsbwNhYc15osP|pz5n<iw+kub09<sDo$v)8V@bRsCyol~k4=>=9ZGA`bHBuwaU}sjV11uz0<F;rH0dl1_6N0rMGAtwWlmg;$i_n>GTNTyznrzQDw#QCYJ0-=Q4s^Adez2m&>ay<xhJiS9;8Oqi(LgO>yOx1$PEQP0e5eW{Fii3MVM_8ylaixWoG-EDf!cJjG<9Q;(u85q7B!q}8rcYzFt)^`a)&!>n-{JtpAT3;bAg=vJb-_F{q|Am0Y87Z742fNTM>9+n4c7giKmm;eiF*MXUd0!{t&S_G9Ac|S;?#eSjPx)GN8JJ=eT%9<&6AmnCJ#+3rX4@lN&a`VxkKJGyxN;Q>Ek9%a!qQASn1lC5SH5Cvll!x5=0>jXAIFmY9@>sG_?_rN;1>>EW;vb5q=Xgf_0Pzvnt|c`|NVaru&bW6{~>qAjm}?GQ{x1sl)v3b?3B4P-0^r&;b%6&8F$ypYir3#h=&dF4a_xV8bu*;H|MHXli>1=dDsNUROY+GLd&KAcs?hcvx`Mf>FJF?;#UF;{JIyQk=8l>(GL2zV~HSiP7gA@qre5e~yZ9aB0w#1-PR1&z;MLu%bNL1pUihSn#;UgV3qU94N1ao5BfNQ67;c0+X-pQX*&&OwhPq72C3@`ej;@4!~KD${-`ett6Ik-9t~cQE)xsSo4CR(-0Y(8hp26q?yPs%SVupBI4RrTF>r=E9%82!rWKYhndJX1NQJ_)UULe2W&Lnc;m4{PD-^ambik1{ky1Vq>)4(mOH)3mDYeu~V@WN)%R*$$}<EDLZJCAk>B?nnLqw+Bm|L?yw2zj0v#o^3BY3<O-G=q-7Q#t!ElL(HoiF|3(tOi`EWPJ7GmB`qZ5ohF)>pH+j4sNS3~X1c;A;_-UKqUF@hnNS7Bk=wNHXvvW;y1x6NC2?OnNa@Od$7I^N-=$3-jT_-n9`GBao$foCb8mqg=VzMOf>^8F1upaB80D{IN(PF5ry$ru}Osbz~*MS&$bAc`Jl81vCI@=P|A5Whs#ailF?A5Zqv`$yD?<S(+iQO88{5`;yvTrhEic|Zr$m0N<y*MD?HUFm~<eow~+9Scq8OmlLf}RO+Y_9?z*C<hqeH&YR1<hf6g<k*oYv4zy#7LW727Z@@dY*?9d5PP-{`If#-|_z6ckJh%|N8plfBy1K6DdxvKnu}H@H>CV>BxT{lv(%Bim8kCD--Busu|}--P!<uA<25fEkwOQYdV5zKy&KSa8zT-K;-EpD^i1ecng>S>Yn6P>Si(zbUlp65agO>Z}39y`+Lx}^hbh!s=0+j=dcjgcH7)(3hX34q;Hs&2`$}m(J&)qU5u>;?smA<DB8><6eG3BRSMDDgEYaU=PRS$!_qD!e(qGKR_J1&I^kYx6^mimcmq#Gf`^{lN#_!?T0bZ;3yQVZ4i~Ue?yLl_mBp2$bgXpuxeKI11x4*SO*2UZNgp0P{Y_u$ZKy*yw+~VKGzErfTW*PvMGSmEZ{Sg-dubUg*kLeN*Um{hapyhf5@+B&GK59SRnQtoK&*HM5W-!d$aO~qidP>x{N{rO;KqO(L{Gq@{4yal){6P8FE3xliFsL0&Gj(8zrTNL%cyYXk6aElL}Hj;+~1GyY5ha?jN5$oq{tu36>_{eYQpSi0!Nfn;Qg9)MV4(rpr`Qi9u7rUWq&Fzk<!r3cebR64A|)xDpq`2V$QJ9xC4^(0Zgck-m-c#>7s?P|9}1GZ-4*sfBy3IVlGW=Y#D<>_r)2F__nA=5SiHuAMcytpv?(b&!0y~sxkqk9NO=hbqFznB3}N#lqzVo$g5i@2&V|$r)VjoHD|T4#2N<60qLZ>tM-$JnC9UEO#<;Rs5kal6l;*|xwSedUvybZ{QgaAy5@lQbhT-9C}d<Exhj$7j0(ye^%0-~{uV=V6`_q4V-UBEk097CXpl{Rai3iWpTrAHJ;iSP1XA9Z^GV40mp=z%xWR>wSO|>0blunW0kqSj@HLmUX49(hxjt+rh7SU0gB50IiH^yub(iK(KmkJ00eoFn>u+_Rqagsd^ZKHef0w62sWG?$scpAg4?h$qb$c~(Hr)6szgOHZUkNr8cuIbgCy%o!{6D@WOlruwdjHPH!ZZf_WA%r{9K`!?4Ie#kpY!GA6c)&?L-|BD2hz*<kLxePkFqx*fr{|sf3B&HNXkWO{Pdfe>pGsfq3g^xc{pyT>=}Ti@M%n1%m?AoWW~^)McyCGNG9m;VX{;eDi*vu7Dc$x#<_Bs%ouFEX2f^}yb!QCpZh)c_T4WS58!5<l^iS7J!0L<y%_K=pB*9;XdCc?cDB%LofOonH(d7RFYP1lpfj#=Io0Z>QpDWRS+avg9%q3+y<Wz0BE1}grsv#Bk|9nzARhYwG;CnQUHX`%0j_0*f71tDy<;`;Ip{}bSU1}=*X4Kphc&_Lh=B@ueuVIMgKgrL=<_}RpTCAP59V_TDG0==@_nRFIQ*&}FPNIkGJVRHDXp#14uUZk_-t&{W)C=HTPHH#zW(&Xx39x5FIW1@^D_4Q>Gkhl|3Oj(QGdQj!Iybfo*&c7C2A#L^SjM9=Tl;1hPM;<2bf}JDgD3mJI=2lPLIdBymPnJnah9(en6(&s5<=7rW}O+o0-5kXFkEB(a@i3rq?CO_doV5kd}S=!$*`rb<av!JoxYB%;~*>#CPg*7p%)m+eu&lbZ*Y0RloS=KhJZ%{onrwGVv05"
_TAPES = {int(k): v for k, v in json.loads(zlib.decompress(base64.b85decode(_TAPES_B85)).decode("utf-8")).items()}
_SWITCH_STEP = 144
# yhay81 SHOP_PLANS (first-2-shops -> plan), except (YARN_STORE,
# FARMERS_MARKET) remapped 1 -> 9: plan 1's field diverges at step 70, so a
# step-144 switch onto it would desync positions; plan 9 is the same
# yarn-first 6C/11S sheep family with the shared opening.
_SHOP_PLANS = {
    ("BAKERY", "YARN_STORE"): 3,
    ("BRUNCH_SPOT", "YARN_STORE"): 4,
    ("FARMERS_MARKET", "YARN_STORE"): 5,
    ("ICE_CREAM_SHOP", "YARN_STORE"): 6,
    ("PET_CAFE", "YARN_STORE"): 5,
    ("PIZZA_SHOP", "YARN_STORE"): 7,
    ("SMOOTHIE_SHOP", "YARN_STORE"): 8,
    ("YARN_STORE", "BAKERY"): 9,
    ("YARN_STORE", "BRUNCH_SPOT"): 9,
    ("YARN_STORE", "FARMERS_MARKET"): 9,
    ("YARN_STORE", "ICE_CREAM_SHOP"): 9,
    ("YARN_STORE", "PET_CAFE"): 10,
    ("YARN_STORE", "PIZZA_SHOP"): 6,
    ("YARN_STORE", "SMOOTHIE_SHOP"): 11,
    ("YARN_STORE", "YARN_STORE"): 12,
}


def _selected_tape(st):
    return st.get("_tape") or _ACTIONS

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


def _trace_unit_action(step, actor_index, tape=None):
    """Scheduled op for a unit at `step`; actor_index -1 = farmer, >=0 = hand."""
    base = tape if isinstance(tape, list) else _ACTIONS
    idx = max(0, min(int(step), len(base) - 1))
    trace = base[idx] or {}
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
            try:
                _tape = (_SEATS.get(seat) or {}).get("_tape") or _ACTIONS
            except (AttributeError, TypeError):
                _tape = _ACTIONS
            acts[ai] = _trace_unit_action(base + age - 1, ai - 1, _tape)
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
        if "_tape" not in st:
            st["_tape"] = _ACTIONS
            st["_tape_idx"] = 0
        _AT = _selected_tape(st)

        # Schedule index of THIS emission. Calibrated on server replays: on the
        # Kaggle server, the response to the obs labelled turn t executes at
        # replay turn t+1 (turn 0 is a discarded warm-up call), so the schedule
        # must be advanced by one; the local library harness is 1:1.
        idx = min(step + 1, len(_AT) - 1) if server_mode \
            else min(step, len(_AT) - 1)
        st["exec_turn"] = step + 1 if server_mode else step
        if "tape_locked" not in st and int(st["exec_turn"]) >= _SWITCH_STEP:
            try:
                _shops = tuple(list((_get(obs, "town", {}) or {}).get("unlocked_shops", []) or [])[:2])
            except (AttributeError, TypeError):
                _shops = ()
            st["_tape_idx"] = int(_SHOP_PLANS.get(_shops, 0) or 0)
            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True
        _AT = _selected_tape(st)

        farm = _farm(obs, seat)
        n_hands = len(list(_get(farm, "hands", []) or []))

        action = _copy_action(_AT[idx])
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
        n_base_rows = len(_AT[min(idx, len(_AT) - 1)].get("hands") or []) \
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
        nxt = _AT[min(idx + 1, len(_AT) - 1)]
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


def kaggle_submission_agent(obs, configuration=None):
    return agent(obs)


def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs)

