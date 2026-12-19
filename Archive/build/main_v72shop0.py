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

_ROUTE_B85 = "c-rk<O>Z1oa{Mnk_krvtDbhEN)H@@rW;oEtHr4}TFo4%EV5|>g-wgkEOJa9bS7l^GWL8nywfCeJ*{pisFEcVS@|XX9@vp!A{@1_!{^Fm0dGYi8`}Z#%H!uF}xBvK;|NQiWPapsK+wcGWm;d_o`Ii^pef;yUKfil;{qfa@7n>J{ANKd3{=M8iZhm?3e*gCE{AbzMAOB}_{?4Bs-hKEXf2sZC>(9UW;my1K3-`n4$K3z)=EwWbFL?EEc(K`rAHV-$zyJC3FJ`TN|L}3z>Q96B=G7lR{(OAY=La1}bL`^zr|GxP`#gKo@WrR5OkR2RIQFjZKE8ST`qxii`S9^`*PWL=4eI1&v!}=ozP*37H~JUmfA**NJ%|1K4_`jKx))tKe$ySb;lcB9k9*<$e*gN@?|<CCefSA1k@<M>7JTaSPalS-B|n+Xj%w27yh*2l1xpFM?bNix{fGU#`KK?#M27tjpIb6{!}!PJlTU+ftyQawPwQdw-eE@bu^zuO9ij51$JJ&HZ2Z#G_;qG@@*s2k$KS>MG<omo91i_HKH%(qry~*!{ONQ#Z$Vg4-h0D%$LWs4Jb%9$=3QZ!*?h<0o_%|baR>9v#{KEr<rmLQh36Ugt$r;TZ@tmjRTw)61{Pc(&p4oDLXQnluPqGd_-toD!IiXVK<BS2J(xUh_Mv49O$Rx%Ftwcnu0Jr1`i7Y|6#l4jV~@=`{?2$xynlzkJ^sph$iv&W`&S=+{los<hc|EE{PX;X8=eHeSTT5k9iKe&WEsqU4ENp9X*v7qr~RHeF5z<7-_K`wyh`VWs^g($R$w-|yr;>lL6@Dg=Cm85bCI5-MhElvgpur>E8}CHr<q{?E^6;^(mbuLm0LTW4olAJWZx}V=j2`Y`6_GNE{o=7<(n?f@IRVTzwI|y3XuwjyM&zNeM|8ay~g6z%N%WXab?D$x|iAe<fV^*Aoe`DF314S+|I?rix3joK6^Be20>{wftk3hwbpVa?)<{hTxv4X#>&nkxED0{^uQnP-~FkFXOK}IRzb)4vW9zT_5wH7o`*Ad$Z=++jl6Jq1EY6x2js?7KHuP`xWa*l!8=eO!8FFekG94#p=U6_59P432LcrQxG0QyA_EZHDGd>_J-!kmQ7}z*Whg@0A}mN^eX2zQQfoxq$RQk9K>w@nDxPa=y$8WW@q)=d^ritE8I_wij(KeGI2MyjrgurIxd`65!lKb#H(hDF$I3j#KH__}jMm0$?>usayETu>npXh};EkWiQ1_18VBpV&6WkE%+9jxO){-fhjC_IWOVE2ZL=9Vp(9VAqJ2;?4w971_<%T8ln>zg$_V^r3f_Hj?8~7VzcwNJSU{=`p+?2l}pKs62X>dUxlDw^P?E|aLcu~iU%eX3Kv+jD4S?8=S7U5Y7a-w$7Gn-j0>uT7&7K$MuvN*<h@TO;7&BAEw!X&xP+5?@y^X524$p!%+NW-owUoOL#15<=sRVy2`(GtnRCLIF>UE?%j=7wU3^D)dQjj45y2>=F=RRTJ)S$F+RW)ekN=~8kI`M3v@6$1EK3xb&hxCAdUa2_Z4%AV&oypF;bdO={y__zh5Pu}zT-NVmS%LKRp*L^sP1EI^}<lWcHZDU(t&cng<%#6RSiYJe6d=z%%7PD_=jOk_s5S%Wj$H6WoXU|Hg;iBl>@W*k8mfNWr>B+j?$RHzlWU<jV97S;?S_ps5GuDjOvD17xCENe({(k@A-TmRa{kwO625TER2kL#xItBm=5rZpG#UkQ))_c#Kk1ZZ<lN>XypS@mmbu|6CjekDJ6*I-{k^3qu<O(K!6`Um}>Yguxp5?;O?IviMtx*4rJ1)$H0d9y-HfVN9f0l9hT5)ZWURO$(vy2}nB?egv?0Qe>%!w5<Z^Ah5FmfXK)3X*1*QCL`E^V>l!6{O-fwllT7iv54d}pNg(56XQk9#v(2%zincdDPG`TFqi>7N_J4nG0X$3MUgI7^Sh2Ep9FCymM-pCSA7)8X-2WvGsSUGzN0p-;M^OrGHZN#vkIh3|S#C)6Fpe1PFV_#kXb91{lEj*-$1S{dDRkY)?q@$I@7*9a0Ms8r5<G82z3-RlA-BuzprIfL)~M{yhrY0#k!;COO~9xM+!O$XWdE=z1ExE<#7e8W(Q*{AZwVB^t9h0HkBi88S9bO)-#56$W9yfdAFjm76+J|VXuZE}mh>f<?^X62+-HELZW4FEXCbk_@7dooKqmvt%DSu#_MkwdoPnJrm!*=Q~>bvb<^&m17Ud-UfLoDhgX(%ElYcP7(pS2=ey^7ysp4sW{LMJ&({wk!LHy;xP|lx<!n@+s$rnm7dp06nK*Pb~HAV+WHCwrO;ynC+y)|NhN|qK;(TN{DpCjL%MxJ-=mbe@=sU*jyd+gM$U4{(?Dh)NYM4C1LBX2NsRX+#zOuR(qGaO@W?{6@TK05(^Owi!0tc`E3)&Ot2Bzn2Zsznd35gSt->HHOHDGaDRwh2=<1N!Rh1Qz$F&k)Kfe1agwGay+_eYsTh>H#H;qdGe&erJ)PGm6D&;_FF@VflDZ5x&FAOs%y}<nKrr_LwP@UeemwB9Z9}3Kq&b_)`|fQvq8_8;fS~!y0>A~=HRotou%*Hj!QO(OS?oRytfTlP8}CJ03JebeKjJrW!7&DEft~{uZk}9x#hik&BW10Of@!>Jd~KmO1r9{2ML8iO(Gb{T&dJ1oWtSKD<*-L`RJO^P;OOpoo56s_5i7M~uzJv|$B^UkKK=2{+dm!yR+^-e)7YOLbGc1}Qa8w99#m0lft(lzj3GXN9tQ=~)Y%yS7|ADEF%n9qQ<k)Xmt(|i?9zO%b^vj7702zv8RHC#lcCU>nZRO-U^mPNK$SS&uAd?k{Ye&CoGYwy9DE6x2n46WP(`m>yS}B6RGkX%Q|e+bz%e0&QfXTWtc6c~Pdd22fz6x@X~<L3&|=hWY!V<;sZpB4gq>lEyWu>5opT-W7<rsp69x41tH8{pIROZ~T5HM2j08NZnEyBY`e_DMqX7Ur-Xt|{sPu5QF0|c9`HO778NXaClmv3ph<cPxvE4p4`JgyBmfnf1O@0fct~4~#3h%bqrRWplUM$WMf9}v-kLL-ZGn%%U=8dq~3VJwG@@L|$RB2~%;~8z)GT!PuO6jS5E;VWGR25)8Mo&8)E1D}L6cu1{t#Y-L1aQlpY6C66PuiQVU_}0k_L<Wf;BR8HcCe#n8}NC3tVDB##uI&>s)+?u4glbtPMO44T(vS;mJ|BHt-+RHLQ5{HRb6f@_zEcUBHr#vPASI}p7l)z3c<<Mrp`lRYZP{%<iu27!3(HJpT7{n^lZRN9~Li1bz77LnHC^&)J#Nb2+_8eS1uS8eBQG=ze3inuM&?PDUXjhI66thcS~#aRw!##qOJwPEX-$eW8*|bP&0M&fS(!FWM~mhp79yf${!sT&v1(~TS(dsUY1c74CU+As`=7PKIV>V1={##>4&ScPRR$hf%t7NDi41D@bG>wgK4`$FN)f&)S<m@$j3u@KTxpo>+}emJwE8icy(?A2o{wRxSqy+f#MQQd1d(r{Qi(BkR*e&pNgvD3)y$^fev&jRQpK&WD*706SC>tf;0Ttjs^rJyqd`u41jZ_3W}}5sVEW15XG5}W#euTF&*<C&i(*ztSf#lUuV^o#wRDqU7^8rfY2Y%hXB=ZljeS^y?4cH?SjMp`q3}$dfsTTMS0J?bDleUtnZiG3bg_`wW!sU^vv?!=i}2`%GcH%;gPYPj277`n}Z(tO{d<-zD}4-PDEYDAd++MDIN0F!(0MK+VGLebR0k9X1_Lp7_M<KYdT-2IZ+vK@T7;!s}?7VSLDsISrrtHJXH@N5pjX)#P{aLBiYIao$2SyM0&6o!JCmN2+s2H034b;TX3|r6+lo_519M$)YQ8+oj*?Xsh{Ji$3o9AM-!yU(c+a)Bew$c9rzkCn3v?0MzPs|yJcg<iz#eYD~UVH^l+y}WhTx(tS}EwSzW5%6@CX|q4#BB3#$gN^P!f^D1oDJ!V7aP!G3l%1gVgUgb+LyW#|K6To&jEA4zsYMOB27ph1)-{Dg_BSH-+KoK$HR#u)VZ!3Qp0tr51%Qz>LRR8ANvF~ewz5n%<4_nJH*XG%b83)<LHrJ1Oc6PyJ*mP_yU$(5sCW;|!3M(nv4#8(V&?_}-Ykjm4WMZ{6TZo+*)@^y^LZYvb|i;R`R@&QlE*O4*h8Y`)vCII|2<gr7c1oO};1zeZq4glO-QQ>J>X(8t#1#`QXlVL&nmFamNYjpJyb_0e(k_?y=&MSn)lTQ-4=Vx}G!m_Q(J7G~bzByQ8n>yv?e(H;haoUx?XGkEcpVh$#_BcLZks8bcU|o#>v7{na-9E=yUBldwH#5GMuPKr*Yh`2CWb$=rGOtv(QBol~bE%&$e~?9m@Nu11cI=eA?9mdfVvzE;`5ctw=gb7U=tfZK<-8BZxx7p@fvpExXQ6T$=t4FNWEG4}x%4FXTVNTztUFBCiuj?KIp~WtQ?L{@VoKmt5w}vy3vAhFA7VlWRkf%LLu4x`#xRI7`QKzWNfLh<(h4g6fR~d%rHYsYC{9zLiT)s)J}kEQE1#eW*E4W8Xxdifz8u!6cVRCoX}pq>;LS}h7ZW=Sa7hr?!Y2C8Q>_zvM$tf*5%ld`i`Lm?T!5xu)-8Tb3Q9?(61U(aKTp;(H&ugy!_AE3RF$gacmQHwJVZdtS{16npxBEpqd*oju~uJiAmHgqfhqm*HQH|1&s2^k&3RcZPYfjC8Hw^#a-yXI2(I1uj@ZV$etT_C*h`LugG_&<A&V~4J^US!2jv^m`yj?7YpAn!uf|5`FctbfBXaR>R`VgX#z%}d=lcRfLohxqh0$Z^uvz}b%Ai33h^+lr<p8-#lcO>XbOsE6xMnp{La<0V$l}ONyOkv=Af}!;W+f+yr~(2WCKwA_b<ZvzmXJokj?xFZFT+j2XSTeSOHCtNIr@78nIW#YMir=JkZHy=;ZCra1C8L9q|ad44fP&7CdEWc^p#PkJ2FY$x-N;e3{{Aq?*bYx$Z9T^+vo+hsj{=Z2D{tYlbSY1&LtK!RRTF#ou*9snS`LgHwpLH!He1PvXbJlUzaKSOplrpcEMs!sM0_SN@I#1O}AW3;l4Q28th}VF_!hogA;sYgj>lLef<*vsPw3mmc5f+Ps2OD5WH6dU||q*Nx`k%SBh84RSb^ZG>ddA!XohdFkcutmM>F>bELszg8SCWv4V?{^`GjM5P^`B|4btqJ9%F!75W3?M8$w{#n~Ymy9ab3MUaRAHk!7)tCTp&jaINkgAXD70BN)`rbv{V0T3HW;Za4c%{oh?vY(Zvd5jjvDJ<mqkY4QCdKD~v1Yj5to7WJHD|#J+JE-VhOnz*pm9hKY;Rh9{>az~5yE_zj-rG>CIHb(5WYID%Q9>Q=S{MaQjx<L|<Qt%v4IqS8i#QbH+McSMQF4*rp~Gl-d%-MdxnyV9HIz+vrb`fz#u5`B1CSxZ_2ptKiUp?g%hn$HYRU7WFr`TSamhb^$%e(n#yNJx7GH&C$Ie;>j|^)|>q8mG**N=I>BaQa#DzY61VrAa>vL`Ee?(2UP2#%=hxbYaTle38f3!QlF;SNg05b|<V%J-GfZVga3Ne$rP^!A84w$RYO>>!po}U+^w1i)%#-S@v#Oa(&Y1m2PR#lTaC8P|hDGis)R*-^G(Kn8=7ZjHZXW;@9$SzJC)h<+tCMtXF%hky<wWfT*BlqxfV}{9Cx=)yR4EHNYC$bdBOfO~~a}*Iba#^aWfmf+4QLrOe&39zQ#aH-@@4ah2#HBnP3s6CFSq_8m0j~v>nniW<H30k*fe(2WHd(YJ<qQ=7i<88Vp0l1-#@P2yfsaR%Z+HZ{!zLw2n>?Xy@0!UgVpLk-mVTL<Lk=l+vQOf1@9U$ye)B!pKbE*p!!DtlnK}MaNv)SmXiLychsUiZE{+~iBy{!g__Py%`^V;@OJ3o;sxt5ZttY|PZh`Ie;8pQ`8Gs=W8#e{d6$)-mbI?Ef-A`u406TyWPSzYX*sh5hz_>XVMO#22_N%WWhg_sJN}v0VO3s<3@+h~IU2)9og+nm<8V(9jx*x3^Vh=wNiC_&b8<$PxgaJDYSZH8@^aFwd;F>9v%pppB)novspuj|cL9>IuQdP_sr4al~V7qjpVwc#J9Z`ZVt|q)Ei3BAWg{71?Tx6<*buh6Jn9-}|kUAUf8f+{82gY7d8U!Sv13#dJD&8Y<UE<DV>ud!J^&s=xu}x|PogJlvrp?M@k$COeM-5nJ#D#u}Ra{=RE7Xdkgo4&Fi)BzRKQo`NL>DOKkf@00%-<}h;e7S5znN-%+>|I}py3rr#U;f!RNyk^7TaDF$6^Xg^a)lEfQxn>&^z|(rj$_0{CTvfZ?yA<(!SiIa|3&M^XLWL^9GZOrlQ6}UT;@WPv?y=FJP90&l8#`e(l?KT_6U<3eZ{W@-a@xAv>H&Ip$M%+ZRkD2P`NaRpD!-=-z$-k7G4{#%f6n1-6bVw(+d+i>ao@0EL*;5NH-Up&=pBe*vMgboraW*SNCjD%X{p!I6#IN&|^TaXKU~rmYxvsga<6o%rCL#<6GyJmc8+(z?Vesd2FcQ%7&S=giHmm6s*_4_tAbD6=0x>p?-$vvkrhv+#*7Ke|Q&KlFWB@}+g5=U7-xL9vl*5RV0jsTjbZA2GSSz*gR_R$-0RgPHqg8^Fn^s;o&HrYY8hX%YqLdB>@+mJ~i1*>OkFZ>G`43OIKcx)KA+cq(S1i%1=I#*!9*bt4WXdEaDL_Vf-|QF)40(Pcu8(lr{LS_t^2%)F2oiLf-j+chSbGfs14W7MHS%M>vYuFy?W%S*wAiVz;bqf)4Yiqc05Srt(B@4g!o;2=0btiP0k!d&(@#o>$q)cih&2!WyLhe0M5$|a%=lSXa(^<Cl!$KqF{1e;WNRZ4jP$1u4b@t2YWbNZ7Jr4P-U=Zh4G8s8Mch?@v_>C*s1Rt((CTJTHMnIVrSTX`v6#HtO?!j)OLOx8ayQAF5$QTu`rH!+Y9K6P8gWN4`3FG<nXO%il{$bIy+r@*+1e1+!<L{opplyq}w6`ZQV!-XjjRTPpUDY3;EDAnBZogEhY<aS-Lgc+xO6egV3%2=%DC{wmsaV+7|LGB7sLTgf#X;7RYR0WIvP!>#+XeZ-ZQ(zsy4f06ie5@vyg>FeXq)D1R1MnMimSP`r8F(LR#_4$L$~@qfvDMGQSc7GpUhS=7fyVAMQfCCL>!xfpH3ZllAu0#~HTZ}$6g|<K1Z{IsQ=MW8z|b=DZIh5xDuNd}4Fa=(z?p&cofu-|$qe5l-Q0%ItWhmkRI-DloGec@5{P4L0wwE6#Ni^cjJ6dyshS*V&a;6v9&Fg;BFs-YiSgWj;4v3=;`!Ng@kr@at#V;1gKM`)#!^xmo_5#;AUO!%;G3c`vgU%plz<omk24UzYLGvfLn~nXue1aRPgsg(n<4jM={rFo!IozplYIg@#?%0j5+9l{NA<LnNfgJ{PV=X=jhBdFD?8YX`!TO(an=w^ffn}?^rLLq|D`bymKrV9G15LY#WNUBMEZ8%8monRn@V|L6X}-~EM<ZigTyT-U5n-DWhO_<dLk)qo=T$Fbr}!AswFJ<pqs;-k#5RmOT4mwxQRp&*hE?&#a*V|v-7S}J(3s~iF^gs1l$`{f5^saDg_q+Wr95vNYfdzK7~=7B8-#mvllWELdQFuh8p+ad=m%va$A#0VI`s%ZFH(nPzxS;r8~g2h0w7@1Be+yNM2g5LJ5QQc~Wdc1Nl3nFeFR%TcqZY14uwRoBP1AGL?%k+!m5eBtI+CF(4y9h`t-Vb*2f*N+g<^9c?%^IAD%<fBEd*JuR^Z-N_rC8N#Y5QYp=?`$LsjvOqSJC!^e^$bpnVO0~o{YP=JlGj+kQn))V&GAd*U8%f(#?S}?`8&#SVn;6DyC3_UGGxt*76xz6nDwYVpaK<Qe-+3ZomR1Xn(M&=*mrUHH)?3HDZhHBw200&JQB5?7ldWRQ3-*oFBBO-$!!ll#6(z5_^UytJ(f<<QAgIv9M>}wt5}T>i#ujWC)X#yIerK=91dV%^BA{d;z?kSd<xN;>IwS7WONPk*7c%T`E4i)N0wQ|szMGY8RfCRTrT%9W7Ae(WB=z}MH&0-*=!8mvMb@gf9Y%J+6*NH4VP0JbCqZXSU(zu*KoKyHOe07KRJu45A?ckTQ0%Ur2Aj(75Pi39R#TpTsLnUC1HI8VL?L(>$cSh${5Y3%B@TM3BD(PoazDAH&dI=cWgJ6`9@q5`%ygFm3cVHr^I05$V=$B4j96V{`}Oi)c-;;z|6tG+S|T1V7u8aY=M}wW=t<f0W1^cNQoC~<4Z&S5wMvx%A!)JVd^EL@Y5+_{l%tt3?>VkC`dgRf=q9DZ0cQma7Ae%bZ=*g6GO+q_6|${R^f54iT6Nsr(%18qaJ`ZUI5+#P8=VE=tw6r!h&r5s4$i>Y1x$UQQ%hbOe*gwcjvjKD9@bj^b)E&S2~yz}tysf>?Oluk2eEy0hYvb<>g4ei{I|u*BN)f!XFf0rNMP7Gkfv;df($dGKk|h{e7Me~Bq`N-1-HsMe<;=-GInTO<UNsJhMW*dS0X^Wevt}4HH=pmNrfy|Rjv_9A2+)8Z_bqEz5miLeWkj(AZ{TSQqxH6sxywqaY~ko@>Gi}kf!+Ar<OX;DtiLnxGFZnG>{L>Ul6HT6JQ}0h<yS~kgiB(0|~xWav)@CB_$Ess;tP&MtyF^OSJ}zMX=aO_P<HVh*@}m3FH%6jx~Qux(RlTTQ?^}q@NVf26{zM^Nes|$rJ379=k%DQgI|RyTlZqLBFV7OFfb`!y!tU!o*Mm<kfPFpN{K-yF}WH9rac`gosOAqz%Jio62xr<<|&d%ytsgvt$Dp&}L#CdCZV=)$>D<CRnMJp5t&v*|CD-6&E>E@ML;<tDzsIo#9K{@DR6YGL|!dxXaK(D;50UFrJvy1BvSkf*U05X0hl3=(?>?^q5*k+87kY&KLvIB)xvDP|Q6w8%s;QV+}zBL*6d3fR$ELm&3U0^C$$jV{eq(?Szjlt!rwLQo6Go>yz`GoiPiOA);vv0-WUZVDjlrmt9JAp<LU%=Ac)NMX)<?NeZstKvH9D0dtR~xiKTc?0DAwq3cK!dTScO9YKzgRj2)@>#tsuMG20&I-OUEv&~og7nI<Z_e^09+9cT<1xzT%!YW~rsDKoxZ(L%D+%^*^jr?gNJEx?W&MR~%8^Dl5T!{}tB0|7a0)$XXtZ8ah9NclT1@UB2WRjmVT>}f^olH3ckGCK}9ct<uj;yy$?l(qU^tWB>i<iVfCR<$Pr*9QFP^+_*_wO48;?!LD{;{?Asm$J?UJ8oNj#(LD)r51a0H+##n(sfilWX4OI1-VkK>&3jYhuN~cCH*Jl9x!ABabIvB`zalw43qDxp>Q_?+=kMYxLyIvYGa(-d0LZmP5VeG@8skt@*?`^S@pmf~Na;lqQHlMV(G*$?!|4LiD40<fI}((o}X58cty$FE>9M=N_<m+)y2K8h~WX0jCn3)W#Gk8K*Pi^e^6G=A6?rZeT72V8JlIox!m&6q0jElcd?%{aJ9cgpVlFMNKtUEaVRKahjXwCSDL0i;x`ICGghBS4r3jth%cadh1gzoI2$^sRw9rh9U7)Shj$ti@#zQGhsQ%nLx-PCkY5q*))BbEa|IC+BBXGsk;QMF#~LAr9U#2_^hG6yhg1&47W_rpm;p{f_$xOdgisRo~Hhy?JlaoJ&oy*Y6+|Qi-7+!9qRf2=An`J!If7DV(Fexox*D}Nlj#klMgj8hdD1SJL=%3`1GS7CZOr~!?hP@IubzI(l0bExj>YZnb%paof`1~ZJoo6&L%Ky?%)=@a9y&%m5bCGEq0|u>LI6n`t;Oy59k0q?at#DBqe~CPgBblddqr7($))iY)Y}ab>%7qfmJ(+PHib#5@xzKl3WA4z$_}0Nv>H2&e6hz##}Fe?@;tAarIb!C0GxY#adFWxV$K!ewe2<-N+pk{n<ut7%IEs7Nyq?k1F6R!pteU2w>kGC85wbv9sZoC4j(_5{LyB!2Cx9Kg`(d+ZAXkD}2%uN=v}xKUpRqn<5#{Nn_dOKAk850}&iv{ROWHuY(-U*%pZ50ze@5cV2B}+u^tv^|&B+fzkgsfSPr^wk2pEKz$ZcMzJ6em6aY|BF%!2(OH4+noKSLnq(Z+u}%v`Q2|J+f$SBW-QMjcbdgVeDX(?q62xRZSZc07L(3qVjgkEcSUMGr%+s>j)&kO!shVt%qXAWbSOr*>F8dg7YPLB9vCm8!pLG6wTbXd=6hr!;Wk@^+1D^Ypcq-WetoDlQG;k>()Rn|C6EhHD%BX(=E>&@d)fWmK>mo=PT<r7p&&B_MFF?@zqc?X^OJNp>yeg6gunQS+xJ{S5c^5dzhs>kGWmn?&;*vvsD{bnHR9K^FGSty#J00|{(W{CVsaZ4B$7H{Z?OlxM%Dg_7IcpL#UxxE>=dO4U;6=4GtH)2IFWMHwM(JJDQ6wn2k)#pC{wXtC_Gt%{Ol{QYtRb$DbU5ifL`Zzy^%=JI`TMtn9-X`hL7*|xURGxCq!5%6OtVB(t{9bvT)?FCj}7>2@{|h)r(n#IgM+jj_D+F!IAS(FWJ1Q2B{MD64P%=E*Gl8DUINV09{3SKK(e4!%4~TSL(+jUd`glEpq=w8r`}*7a!K8=JVs7jyyaTSD2+J)KnYjL<CZM(+s%3@9d(ROe7@k_1Ny<GbDbiD%~;Gh5sgr-+Pc-KJ|Mw&fN4i6T^o5JcS|V{Om(-F4sh_WhHVH?zAUW=Rydc1k?msbK5$i#R)MP8;w~|@l3T<isX4SSXOb~bCWr_$K`0MGWiryjV=C2-1@3GGN27)MGO?}Pg=IY}?aGs&g)}`BW}tFFnW0sZTq8o-bjS)?Y7~zFkg>bSm0`ktB`(pwXVU*pP6#XAe6WrWB7L0T6v#+&2a_kZ`7XNpJ+1ol<UyLeFO=&+&NwIgi~T(~XgbMatHK&Z#g<J{l2&uLTvp7wnN5D38{ou4CsO+Q9!QX?tumRelf@QfV-t7#cDfrhq%u^Q-E{rSG)?GQ^Jn^09UklF#FcU#AI9+ImEM*K=o(%ZtH?S=?^E7_;?*`KLLy`kf08(w!MR^mwLUtCwg670ehi~itRuZvstbw?m@|4fs|#JxU4D9`FQo65K0qR<CFVNgM2q6yPU%Fqc#Jju+hP#Q)7E3k&smy*i2853dl1lv;*pE>v0^o7uHC;1->#I67&lmHfAVW>Ed3`oUQiv8HN3nEK%GmBXo;{bbY@O_BzNj*tw1lJS%>vcy(^7#YYHI;F5*XuEtN8u80*I!sd&I?i6UoeDd&zCLIP=b1b~xT3j&S;G#m5M(okh=%)p6Ws6yk+bAweJ=aI3HWC<3U&ga)VyS$}|L79%w(>JehMG=Ric`y?Ff%OD3ghKGxq4enNmb=J7y1P3cn&B|MxVTu5Fzw}oX$_Zp#Q1Z&!~9Ku$oe?<cW){sdA><S9uhK6z4)6#QDk<yKfxi}3rcJwvCtGZxm-3Ba|Nf^RhR+IIDT;m>!&3yub7ixn21FH6Fg#Khn~P~|L;D&dHed;R}aT)%B$`yB^KjFNXE$v%^Em?tCc`ZofzNUYIP@iVFRNr^8^%myXGliYbKvgOgaE$r`hlNL|&c<O>d!sIfV$YT(-}QdzOl5l3Wuovi7PSsjgK&T%bubjgvB!4KsNHlHIme2eLV%cX@i#gb~aoi)2u)k{x(3ybf?*)Wm&QoKx2PU8n#>7v;=w8^Eq;xAD*?CH%|M*HXO4R>+1u@eET|-J6y?Gq7i+%$A>j^?oq2f>B}Za+^7`Bu#+JmbAOV*Bm2t(o7xV3zI~Xdh>w+&Bm1%{D$6qS_yrn9@G`5qN?@mt!_UG*}~7Xz5p^XK@`694!OqQ3Z&J~7jBw<S^%$H7pL+|DE{<Lu%SRNmH1#Lq_N6wOXF?l3-c<|ag84)f0&FxdH+q}quV+2;qLCHD(7`-%7|=+Wc~PI_%eLd!c9m3q;XBP^n#C6oSSC{h7MM`<Gx@+I-)9rRlK8^DJz=P$uwG8>X<@4RLjYdzn&pkg_&YDgKJwHvIKw{$Bjpb7>huVj;E(_)%TZl#WKGE+@rE-0xZE+_<?vMHZw!VvuK3h6n<2ZXdb?<Ei@XKf)m9InDk5ig{EiLT233T8dNF+3ycZdG~`wl_|usxQ%#zd6>eAA_pnPTzO(|qu?`%=8WwKOtD4a-)*PucB*R2HsQMBlNzB3SU7>6o!@Aiv8Wtp|bH}JsK@O7Y<6Roc!N&&p{59-(ApADxT@D?m3+p;e&9%1CmW+i+K44=((}$xkFiTNwIHpra=EK8}_a7d@m(SP!-R;D}-M@YKiMR?P{(MBTgbz~kk7?u*NuaUuoqL<hJ%3|_=L7e5FvLvd{vYFeaZw~r$75aI!t?0NsX+ukAVY3M9sb^i95@3}WE0?=^#PtCO#kmjdK!{^`eT$Y&#p7@h!m)1K;ZNP<7GPI{|(NZ-VEeLv)Fks4KK|Hefra7W1g*g)L9bh{6E~!$NvS+SiK("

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


def kaggle_submission_agent(obs, configuration=None):
    return agent(obs)


def _kaggle_submission_entrypoint(obs, configuration=None):
    return agent(obs)

