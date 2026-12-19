"""v55 High-Precision Top-Meta Market Agent — 8C/4S core + impact slot ranking + clone front-run debt tracking + dynamic town-drain reservation + weed repair."""
import base64, copy, json, math, zlib

_SCHED_B85 = "c-qxnO>Z075&SPY&%ylAhjY`~Ojd~2GGsYKVi1c3k|02k95%TH`R~zM<d8F6U0vPp(b}ArE0Z(t`*l}WSAY4>#b1B=`5%Az`QkTUE<WCV`gE}yF8=n@KmYu%=RZ7u{Kro}|NSrje*XOB;=9j({PE-C!~4(go-T%q?f0A8=l?F&yWz{l_jiw*i{QgAKfnEO_rvY|^RM4MY@dH?{`~3t&F169us;05r_JX5^Phj%+&_G{7%pdj-Z$a$_?q2+he?0#-u?db$CKBMJ^OO8-F$lb+OF}#yW4$B$Df@x=VffBBl2l;e}8PpTioguZuQb_>|tal&HeE3`1JkP)*V0Xr_27-Y4GfY`;MzG`R?=G{rexE|M%(hVVt5j%zq;H=l=HH<~aTf>1Br>fw_MErw>o#j7(oT&iZeEnI7p)`){5urrW2@qxazBx{4mW|0W!!LmytIc=Fu&2(m$%?QrzmV`p0C-uC7AT(IRzGj2LFKA4P_KF_ubpB_H%M;Z)L%RJi^dhE*K`AyS&(q1z(ou_#`SjSiPo@QmVTBcbVEPc9d2gcumF`9KHw~P*rJ1$iBPq`64Ihtof-?DmgBhzd392&g2tuGqVayvv_t^zhP_2*6v8fZm%%d9Zy=l;n{Q(wJd-l52T@^F8@dH3|=Z#R!mclURH`Z~kb5J;JG;b?$G2AV-0aJZ6E4fU3G!{{WNeK-nxPSF0Dsf85(rZQIf?b_un-=<;b_z8D=_fFo)yq|iUa}U=z$k#jlWN*5dyZ+Ym_T6qSa_;PC<iy8?^|qk93m)V&^=g-JyM*H`I2cBoqJD%QFa6wE44bAj#6Q=oO&LcaJZKN*O>Gpw5aL0ov}5ktNINEM;E7XNXwz|ED`PWtI!gTk)8&kK*g)oR7tXg97qH2@!~JhLq0@$K%N;faDi^aqe|mbn-F~-ueEj1t*yih9P$^$!pkpcDX;BNMZfY0f>_fK;a;TZ;2(RsbH@4oA2iN;#jpl5F#jfNc4FCeJyp7+x<n{?$eLM^C5H<Th0G<e+3H&g6TQ^-)Q3nimoE;%Bc?d5CPG7_F06Qr5DrrmIkVDnrJFbV=Lb1lgc(Bfb2B`z$_>dWPR<uKB$YBj9>;>BCmpc!VN{$-Yf@)N@dSA6h&}t7X-(bYAo*P(cH&A*@#TSW=-^9qV@Ul4*Y7d+_mA@>w+s8l1@e|}R+ky5%KwVsM5G<=a9Xv)4BY}f%?vmyjxIZ2FF8OuLl<vKrwl^^r$Dd)Z)<)kq^{d6da~qxD@xDvVnru6RiOWwVan3pohv!PR#tVg~HMlF8*PO}jaL|J_p@ntebJbmixjnMXSStm89oY`CL+1N<v8~qbF8L-&KXle{#(EhYHRhT%I>M<U)U?tt+7+Y@W9-UFgr0Z+tqpLz^v2ud<wI?a&mY$Vx^O)IPI2_y_2Wj1PY1BjvIqz&M}7nEx_*Nd5CGOj`60xhI8KG!(PieUR;Q+eS&%?Pz9|f`%EJ(f=?z}<O)l^HOr4tCSr8@>ua|)ihVM2250=afar7zWesR4kUyX_TmZ3@sCPOsD*u|{Gb*+t3GAaP1UkE*jn3B7eX~0oN^?MmF3A@8S2G4N#p!bgtADsy%w$yR6JUra*(^J49J?5u8Upnv2v26QbK>_q?>((trw{Dr+y}B{Uy}I!^<BHLrOuU8TV+~9-yWM9Gsksv%{Uou@*yW~7d*awEglsF;$jj1yz9z&ZwN(Dv(!E`mMMUB2V^_er91=kiZ#$Y+t_e2t7L!3%dY4<mJT@d%W*{giN%GTK;S}`V$Y*P0PlyK6z$}8)=&W?JlpRUHDRBB?5BDUlWS5c6b|GUjU@8El5yC4vxtiuT1UgSNMu>9GGy4;a30*|Vd0~Me5X6#~M+?EzhLm{VGbEnq7r31XuuP481D9rTqX0?|Sd7+svj%M=Z^Q)(1>=L+`06qshBJ#;hKF%^tJouKX363ChoN=B4b;+QfZ;MoWTfKdPhX4TC;dj-ZUfMSagDsc`yFmdtF1#aqun7MT2hrNw?Na|ln*AKwLGn<*CrAf(qQX#z~f%k{F@wVn~IbkS#(gpVvY*r>~G(-5j+*@Be)*fvU(~}<Nx&B9Y;*SMwhz|NtBU8lJPv0q$2EXSR+PX373i4)*TAhrb(0ilE)^PgK>d$PN0Rh;`mnY)@TmS+q-aXo-{(?C&4@1>r6tHLe&HosOvp;B~LhZ)NJJ{>jxOvz-T<aZya^wWyZ^dq3_m?ficqDRm)xoO_%7PtRz0z?M!hCBiB>RZgZJ;9vW~Q2Dol86};1F<XegpYodYcV$U3e;7F4&zmKnW74Z}MDuAuD@F7@8%I>FLtIW%!sPQtGG|E19MtdTHZdr?b@uoHG&_YRNPER&Rk(>2PY$|Z8zM7gyZurQ0u0;??T%4N5B^z0eo}*XW8Sj~^3GVyQOjZwac5Ytp3N{{UV~MjNu_7QnUQ2-MpNDFPz}oCOw%@iY#swLzgHq0-pBkHi`r}uNh(0wL+W0)+CBP0F&`zi$*v#e!W*1mxErAPU;vwa;$c2lyI55W1^oDMuJ2**^5rDzlKgpTJ`@{5yyZhe@HVwK&5cdgsD@~q=wNg$W%^a3;vP>!`=eWG1v#f<!teA1SNv<RxM?0ynb|IPW4*g>kpqnYp?c9dB(owJLNaqA|_ZC+r8q-vu`nnUkzjT7`x*uSJjv!dTzSKnIp2-DiZwMMo$tq3BUI6GaMgWL`Zv|&a{91pw*-O$GIIDx><c(dimWjnis(z5|FAMgFU9S1g)Tad&y#>Qg#F(}DV8JZi3j^}lcKxH(!@W0Z;Ol<ey6nfH#U<DTP@$a2->bN8Sxg5guhjMkNWMayr4u(BiHbz*;9;j`S!<I+xi<-?aX!f~nn5(G(Wu%UjA$xwM4a@MO`M>xH$-0WQYUJELpY;OwGcsE$f}t~96Ud=HT#M4XBsvm!uByIO`$q4KRZVMhv4hfJ4O8!M3enx?G8;Ik7NPU@gK*v4;+2krTIF)@|W@@*#TEQ7c@h1atoT8kJ+IrEmwR5@ij<|8?Z-bCm=n>EYP5w&0rDQv&K?3VMhXhO7r=XI&JF8W7ms43Egv;+N6b$7rOAlx)~1v;Lb-)CYS)I*P+BK#{)%QaBQ?}yCD4O;}`6iO@e#gk>rC%;Zh<-G@E3<4A}g14~SnHLEP^kE8L`jPRc?n6b~6XeK-^GR#}(lK*RjxHUSQ^23A%GV4Yw=qDEISqDE{BHHD#Dtu3j+R-s|!Z(it<yE#HNnCcAi`fe}|LMXM+y`Lx4UGO=$gkb#Dc!v~xNsM7LcaD&;sLUu_1cg|(n{1a}mOM&pVZAE5AoS!3VoNnWa_s3O3xUIAM0k?JoG1#ljBOi+5!g*baqbM_Z5wi8%I{OGn9)kdH78ZGNDNZ!I;A!WI4etOmTWY&I|5?u72*WtY)j|^W2b7=s-#9Q!*@x@f|ZD@@Jlq6vFrzP#?+KmnX^pGs_@noq)Pg_7v0z~I=%NB3`Bvg(joWp|H!?h4NnQ+Va_#(a3Os=(YqYKc6zxl-G5o=?&pmz_yJY>0GFBqpp=x^QdvjN)bxm$#g;Vj!r7g2W{(+lS|)L-1do=iKs<X1hr=4S<B!B32VC(|DiD}r>K12gJy}Q*dpMB1NjO{yIyO-#wnGHy$y(AUjmY<4Mo>`%Ns)s~e&K|qIKW1QKf=MI8$PpV?fOHdD10v#q+d|hOVhf;djR+vFu)8q4RgL<$lO=W6|TTG5hfcAsF!@{SO|eqfpzXU3<XX<HXE5^kcS1~7GZ3k6FT|nC80ZXsAO7$u8=iT1g1w){t5B<8P|jzhq-hEyN-<R3qV2jM33=l)7h--0gIt&HE%3C#T6;nwRTM7GHp{xyi%kxo?okrn`%Xu91Bf`bbrvTf7Nd5d19a~iNT3@ClDmn;_x{=81>Wnqn@%rDb5?|9ac)EA*VRh0*R3Y$a7FRBeB*Zn=1Qk>r&4<SC=57J}j*-Rl0Q9ukb+ZuMx~x3~Fg(N&+@$%QkaRD>5=c?lFm;XApcbWtPTY+@Ms|8V3(d5GZqRwT~g3>B>8KVz4es6q&F9|EkVA(v$TWOtZiA910lu-grw<(yMMtn})b>Ru8%%f&0Ww@$;c<QcGVU?_4f&L{N@$g&HKF!sr?QOXo13^2&lV6XAtgN7DX<v0%Th)AjD$A-$F^D)jJj;i_dOZr3GA+K<~cRs8TD3ry7@`KwT!LOANYQjDBa^jei2Y$G+|UEmJ@_wH?bq3=jCUoRBS%)5HMFfq=M{MXb@IVG@xh~J=wtrPYy+X5_{M8kvqVq12p$BZ?S*IzN!B&gEE!Y7ct9iR+5IuT;f>bbLoJ(_@7Ft7RkQB2tOAwX>a)+&>@(CHQFnjN8_19eLZY<?z$5^gfcxjkL%4cA}VJHz_6jXYmc+=5A!p%O9X3~PEj3v{_kt_}0Eiv2EHgCSbjpoYqfyIC72g4l%sU>9X9Fe=A4SP@xDR3!<UU%jJ6#*GKu*n(VG53Q0{rD3v6$jH-E3r0*7!)_+c<tR*ryJ;=u0(X;DrI>OxDUoE5at1jyvxl-&!C$3OGsiz|6t~J(dsjK4RJT|vc7b)`*1NK-t0E`M<<TnEpLBng(!v@{9dZ3<3I#x`D46@omay}Q#jYr!ZnQ{xYz`t|Is|TQD%V8i#IeLdPxFanGv!207$-C$t`ag|2H#+US0u<q1Btod62l^qB8ytGMyMuNt^LlZrI9L4s<K<Kis?X!!PoQPbo?+r9huR_<^@pV7}-J~Lr`4hn7d64H|pHxvM4v<Y^VrOOPQUNT4PM;q}u*_6T6~`0>pSE8f)kj61u1Y;x{>@lEAABNy3{e?-4GF9wD$mm#?6&oJq!OkWntg!dpUyeUxONm$-8OC6s4|zq-Vmf2vS8NF}4BI^ceqqJC&8nmc{shC(=#F!TgJ`WxstGY>Eu-J~i<T-t@BGjjAZp{19pzT$+H*lnvhTg==#r49oqIW8q4N?#=We5uYVaD1Ra$g&|-dRR*~JS*O;Wn-ea7Iqax*SnR%9jd1?4R*F?nN(e=91a38P%KBs<-GmM0_L)xv{Zs-VTH#bC|@qh#PcJn6}N!+CO%fUA5H1Y!lIE1>yRuk5F>;bvUj}Wr5R_LGU=qIKs1lFZiHi1TP6U_#X|_L6+M1Uc{Cyk0UD$?yG(!BW(@+}xU3R9dlVfPDc6a~0R?+F5Gux-z^m@r04LkxEON4Il%-9T>6CEyISPK;{vxLU^UoO3upvK<qYH?ZV!q_H*i}Xj_w8bR8o~7n50`4xS|W5C5l9PDPkfq}%u!)=k=kN0Wg#mx)jeJI8}q=E1-K^Q4`vYbXNb3C&B|2qVrFA9;_o^OA))!YbcllN*}!4QaK4J(7D!Mfe6VdTCM>A|3sN5h_GY<k^K&=>jVjAcPx7TwB~6(+V2Ti!K}y5by~oz2#|s%zA2U<ISe|n!ASSF<QB1m&WvUz+A{8l)i`fV!XcFoqp2q}ly=|13DNQnPRdpA2e`qZWG<z5WiP@x+(8F4Az`!fRsRK6!?3ZdhD?=FU$?Zm<hOiM#KxD3J+>k*zgMmu$Kq5jH(>OZu=4uYHtV9XCEPdxq&nJPu9Nx_e_QuAm0Nw+ei}4GsdoUeWWxlLGb`mqSN=-5Z58@DAvd2Tto0kkcP=J6m>UvkH>O48UZeEjp-ic-K%4)!@ZnGf*R1|C>dA5aTwCzOamZW>+qqW?s4#GZQ=-5fhwJ7^Ew&tmTj>uZUA(-B!N{p7E7omhXvEEz&Ox4lGJaFdA@+zNa)YPV+YM8y-S4>N1_DB3}VAaOOfzPoS8Cc<)8(~bVB4@VVm6$H!hQo_Jj$;+%2NxLz8>c+eWQfL+E{qzzl_ZU~Ay=ELJ@wMr*fNGeO4c~T1*x!CB*ikuNMw`WAeA7cfKX9umFC2Qs8jHGUBf0qL;z!Df%!@5fK~<*!T^$Pq!-#Hj@HetR`S*X6@5|v^w1R`WGx!X)UxdXW{cY+f{cmBD>LBXx{Qz^Re++|2U5YLTKog5dfNiJ%__u`75w(~RmD=(mU`zMw8xcwO|Mc~0Xvv{GQN{5pht*%)wfj;j#TD)I@(<kh2Ez5l~Oai<^@DKzf8#|xJQ`GXfEMYijwOJR%ql8H72Pu&$EZ?{sl~J#JK=^Is-{JMn2zR0F?Pis+-Z|fvE1PHxOR;&ZUaRBk&|0Uo4SYOGph}r0MYKQA%G8D^N8FXMswHF@uiCGz)}pd`3AMy0fYpZ+EGxp|<IIr4lW-%B_vtNq8@+m8Rv*&@3d9AH*lc<UztD*2Xfg>^2V+K%`7EQfJ1?jk69&<q`yEF*&=mI(iu)YN191<^{qkOcd>OV!&F4MNDH>T*P=u=vE6&qzGs;H6tqs=M_0jz{d3kr*Oy9Ng#+Vyg~5p7K?Ou+z~1nR@&Sy!%@Y7>&u>@Vv!x_WF&xtx<V0(9J9hUWx9ZF5rTfg6OB0p7BzW+isEzeYF8<|HKB>TF+zS<X&?p=n*)%hRQI5onb4?VvA+8CsoQfv>9QzHQ43YedV+b%N?hKxxSfw`MnbVvesSe>)g>_?hX<zn)x@bI`CW3rkaxCb1Uct@BEu|<Vg{ZoyTT=LKs=Y5`-cypHtkm7eg%e6nl7W+D^0=`Bn#DUDkyPA_1wjnbZROjQ46W48q0omTqDQk?7_(@g3^fX(yI9a{&eKcnn43AfLKNQX<aN6wY)`<9j!VXi?z>=n1m=)0!9*UNbd%N6iHHv86U|kt-{-NT9pT@Xa~YpqRY+>7NG~WSUl@OKoVeldr`d7aqHVMNeD{VR62B=$8eo-7Os<I5U#d}ZLKXA$!4O$jM@A*uRrsaa5|L-rSiPMAjlX?Yn7IwNd1FfWA@FoY1pz#tvG>h0|Ye5We1rfHUtm|yl~$uBNfdAQDNj-6(DA}uVZQ3%%E*PiWgjpL|H_{f`LlOJfNfGNU{2=mXl>kMtc00Cx2!NalSpplJ*zo<u1`NuBKx9A0}o^rq<7`BMLC~6b6ba5I0&jgL8`;Fre#BJgHjgQN~xS18y-;FQ$IId)OYzmLP%i^VJersztV(*s5Zxz~*zPsTWbJ5BCO`?NNFQ|7OhGY8A4Gij+{{KGHlA$DJ!EcNV&U{eXujmte(T_{x#^c4bWj5zUx)FRR1DUCGUtL{1ccP_5F3l*bvocq7TRGH}0B?e4&@W<5KpTDB+gFeBV0_?&5L21Ou(xGlGFs{A)8nKQ`yCA3J(0mVxxI!~;D|J~=i`}aRS+b2(-A7kx5o~A=OfD+5)g9O;X&p&>*nOHC>nIG#CfR-Kxy_B=He*-#7$UO&xp#dIAMqObAg9-$>LUoJCDBu~L=wCU=(xs*^LAnE<H`3e|OZ7-#56N_fP+=5)0HDWVl}~LI!@17LXuh#dpP;@6r(Y-^r5@;Uk*j2l$9<`wbvfvaSJgO~Vwz+`PwFaB5XAJinyE}wiHSUMoOa9+v8}392udOyuqm&4S*o2@|3=TE;P4aSdXaG8OmA#}yL#P>&#c~jyHc;`<VBsMK+mdwW?c#kC{ma>oD$Q~edwi_<3nUfL^!3QHL>WxJ7Ps|A|_EnJ4L1u>9t68nOdK{AD&A$J3aG`hPgu@yiKuV2-ygBKXJpC>F7uxNNp=2K{*p)3+fY)6rk#cK_jFq4=cqg8bp5NEI2ReBT<ttS$?wwEM_Ylc;<SpAxaIipd3g=>yZ|=AbD6p14ucV+^|SXNzbxk^T^6une$D_Xj3JhSaKTy3K$Oa^$3bYpAuL!Ey|N@oJ2{%*A&r07M;Z0R$$iwzZZyGRVihZDpx8OAp@B(xgj&_jH#-S8ra0s3~f8IoJ6e^<d8B6naWC1bWmA43Z+l1*l=DTcKw>pYje4gN`jIj`P9p?y{tO6@M%|S3D%gseAY@P%#b2~(H!Nh))BIBf{G_zNSpGg`H=it3Z<xJ;3BSAQ*9MAX!<oqU2XI=6Ff{*)VbVM!sih2P)u9ZhGdM^gts^6sSXXHc<ilE@fqgqI{`s8bbaPzm?%XI$LEt$G<La)p=F7B*r$M|Q(G@`Ad*#FV;c;F&xwn@C7f1~KO`zMY&YEtP<qa=&bX$@B_iBaQFILhw(#U|5?Uw>!KH~r&6|wUf@Kqld=kcfXR2t)?JtBqodqVB4GnNBYDSR^nnWEkv}<$`<1I+Cs3Zc@V>CJ&COW7$6+#Eo{o@u2;zQWSk^`W8w50%KhTcmlKh#kvo(=wPq7dLo9-~v5HdsT!!c$VwjqYe|5<xDGfHVg67OkAHU9N7`sGPar?D~-$YA`E>Knj}8?2CDVc@@bg#tg_|m&rx8GvFWR-^u}>im0>2hd?uk#<FdyTJ$_F=yf&`V+BehC4Aembef7T`RLfHScHkDH7fZk#hObQ{)Z?A(}KoDScjr$6LqP3&Wu)RDWy%)A5_D3YZP)pu9&EgQ)JyU+a|hjWhGsAvt=w-US^5grJP62eR7d`v)bvTWUhbfo(HU%S+PjD&=Qn|m~+L5mKbrFTk)r8YXUoq31+~vS8;(@NbODRfO(oOv1FkP(lE_QF`M)<L(rmchKpW}Ds&=ip-*--hnk}4U8nN5d@MA~;ew{MPwG!@!j)3^B|=P&$rQX`8^_>$_12;S!d6J?Piq6wdR&vUV(n;QuQN*0o)T}3Du;ITT%}1-15MNmb~$Mo`A4Ei)mot~kn&|>dLcx~2xN8?t=NJcsKZVhC(V8kw6vuLzRd`OixL_n)DJj8Uh-{>S-t61ElO!HO~7Wh#4<<EsgPNwNM6UP&1aU=ZOkiKdr+>zwpm4ll_q2%Su|NB(@=V+-Z&|kA5dk)*10C^83-{f+XVJOwqBFPwibzW4n*To8UGZiV#Zf<LR5n1B9b5MHPEXvlFzdbIMQ1^zEX&|Tsms$9Xx1FmtKsJixQ_Yl70>PEk~cy`CS4Hi|~|aCGUjvTs9$v7FyYeQRWPb1{h9c1BDQW64j3lz>GA~Lc$$`0_lEnr2xx615Ja_-Q`+Vn)}OqpEeE#M{Psok`Fo)1DC}dR`Cf#VW=o6pQ#T~qGK_H&B>$Stjp%b={3Tx>imx_Meo3wSQ55P@6a%L0G>I4f)}IMlOvMrGUpal!%@SSE$m#UggBDb=v18>+zAs)KM~vj>=3=sDXSvJ6j&+V7>f#{d?-bhByTv1QzR%M*XkvuG%?apA_LCKf*&CsNb;f1mLb)S!*tX4ScOav%5>Cjr?+ujOeS?CYZS5PhV5SOI_rgK13hv-Hw96t^U8;aY*%(0>77~aUQcmEnkbSpRHT|{jCGoy9f?{tqEf`D;-TX(P)s4Hf(jgMm&Ga_S$f~OCVbQ^X+tdVdtPZ1FZo18tQaWu!dFtt(C8GKNaAEG%%Orq6`>}MVriNg0cKiiU|0i&m*1m@AKK0(FoVvEy_RO`K+y@~Er>>v5<R?g_Ye0tw+i<(K?maEjG!}IjMUgKtlm-u&W-BJI0C+@igAf^D3SMDOZuP=d_)kUg(WFcRtRkpP%}u0U>wS-l8Vy4aK?G&7L(4OCbiVssX?%QJP(XIDME_U7E0xhVX_F|M@fAVbYr-5OVX!fZcnByS+$jlu*{)a?cj$!UrQY|iJE}sUw6xvkpvF|#*6#Cl@F}w2_9;845`YNR7nYdkjaJ@q$fo#O(_sXGn^a9EvhC<K*tWGIO28!8%LGL=0+LI11hdbvF<Uh-CcxZTJZ~}E4kGx#whdAgW?`(u~0`t#D63mOOl7d`DZHYhq#!zpsZSin--S_yQO8-Ve=M;iDVeEievUzmsDCRlSva~$PoxB=ZEuDN17N%2?%P!n*w;ntE5rVpNe?qE~Txi!A_$CaMPy_02{{JD#E=00kBE#iXuwLI%hRW0%IcF$x(tVs6@&kbz4J}qR@8m1CXCZ=s}8tEeezpR<zAy-lkITf_dKCFjBF|B&CE|Yy?-a)!IcF93vJmJ#mFli){=^cCb<rWD*4BV}CT2)(})#YK_T3+BMJ|)>nNT`7Q#nZDfb4X+a~eK~Xc;LtnT*ZekM$J{q>V6(6pLjmEr{gcDA=mc{zzTS2QKtM55K@&qDV*y5=E8m>&s>>_Hw)yk=JN_!%EM`IthPB}|WMwY7okGY6qpb`-o%u>!zZfsJ;&(N+Yxq?(qL`-r-Au8#hD?luIppeM+De6E$JLb+}Gr<SBn)AGIoE5`Q?;LI-SI^wYr0>i|jczki@?_x03&5fZRNBi-T0UiW@C1A@c3Vu$_k-5n%o1IJILlqovmT91%Qd2>FA&O9q!tb-1cO!(%(@heT23RKu(m3x!_geGq@ZUYhT>PxN%>!m402b0C{KJ>=-%XmQayu&%=g>jDzUr@uNGSs+)=Cpm#fa<<<MKql~fLm24|=7HmL9?yM$~zT&<^^HOmoS(h#9EayB4HEk4x*Q`A&athGRcCZqVPTzwNUpQXEBia~!mP<-Zt>djLe`(~HPrEU`AQ_D<Nniw(65~Oq*O|5cT`3|6bOSY`*>=H#<Q4BRF8kNHf&@1!`tjNGlH7#a-#M>ag4vIh|%MocU0Gb>*CcGA>pT<Z_3Uz_YK0@`Pk)yw%KTa(;wBDHlKl_#rq5z11nhcamYy)qZNQz~dij7k>Z9_C_=49seZE1r+oR&z?fp5=$$FEHz1hZ7emo(()!<&BsESow1n8whSLh<YU%cyThLXAYi{v_TMI(Ms#cUP#!NNQ_VM31gB@_4)d?*0c(Djk>"
_SCHED = json.loads(zlib.decompress(base64.b85decode(_SCHED_B85)).decode())
HINGE_GAIN = 8.0
PREMIUM = ("MELON", "STRAWBERRY", "MILK", "WOOL")
DAY_CAP = {"MILK": 14, "STRAWBERRY": 20, "MELON": 12, "WOOL": 18, "FERTILIZER": 12}
FORCED_CAP = {"MILK": 4, "STRAWBERRY": 6, "MELON": 8, "WOOL": 10, "EGG": 16, "FERTILIZER": 20, "TOMATO": 10, "CARROT": 10}
PRESS = 92
FRONT_H = 1
BASE_P = {"MELON": 250, "STRAWBERRY": 120, "MILK": 160, "WOOL": 200, "WHEAT": 25, "CARROT": 35, "TOMATO": 60, "EGG": 50, "FERTILIZER": 100}
GLUT = {"MELON": 3.5, "STRAWBERRY": 2.0, "MILK": 2.0, "WOOL": 3.2, "FERTILIZER": 1.0, "EGG": 0.5, "TOMATO": 0.8, "CARROT": 0.8, "WHEAT": 0.2}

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

def osc(s, it):
    d = SUPPLY.get(it)
    if not d: return 1.0
    k, n = d
    mine = cnt(s["farm"], k, n); theirs = cnt(s["opp"], k, n)
    if mine <= 0: return 1.0 if theirs > 0 else 0.0
    return max(0.0, min(2.0, theirs / float(mine)))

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

def order_impact(o, inv, s=None):
    if not (isinstance(o, list) and len(o) >= 3 and o[0] == "SELL"): return -1.0
    it = o[1]; qty = int(o[2] or 0)
    if qty <= 0 or it not in SL.MP: return -1.0
    cur = int(inv.get(it, SL.I0) or SL.I0)
    p0 = SL.price(it, cur)
    p1 = SL.price(it, cur + qty)
    impact = float(qty) * max(1.0, float(p0 - p1))
    glut_w = GLUT.get(it, 1.0)
    return impact * glut_w + float(p0) * 0.1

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
                if p < 70 or held < 6: continue
                n = min(avail, 2)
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
            cands.append((order_impact(["SELL", it, n], inv, s), it, n))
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
    prom.sort(key=lambda o: -order_impact(o, inv, s))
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
        rows.append((order_impact(["SELL", it, held], inv, s), it, held))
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
