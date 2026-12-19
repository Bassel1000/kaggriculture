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

_ROUTE_B85 = "c-rM%U2hyoa{MoP=EHJ^pMKLybGO22mjWeua9$9L1?~(3#`$6GH^cwk)N<I<(-|2NnbnjQ_LB%|*i&7VRh1bT8Ts>nzxvl-fBVPZe|z;$Kfn6$`s2q}4`;9b?brYK+kZa(;_=6S{QBF!|NXzd{QN&>?ni%q_5J6+{_^4e?(OF{pI)84+W)Y7{rK<s_F?gmpYHBI{g6N9<L>?Y<DcI=oIO4G<8Jr%`0MM%uYcUVzx(O&%Qjzr|HHfc-7EKpFAsVB)4LyEfBDikcl%dooAB$8KkRlNzWm4HP4>HwpXM*}I6?2;{N?k9!;`)|=kSr^ThD%V`e8N;=lYwE&z~OqH0;waKmPRn=XdYl{_?n@pFV$?3TG*oqxkUt^-rIs**_W1;_35YJw5GoFksA&4}Y`sCg;o@@c#9u-Th+4=3j#s42=BE>o{lqQH8~Pdi)uj#>Je^M*Q@{N`oS6do<v~+#MI~d4i+8zuXEQzv)k34ug{^iSxJWXm+o|0T7mFT1zr*i@$oY(dEl?GJ8*-T4@xA_eb^v2C<l}wTyXjZ=rRX?f1j~9k=^@>9U2AoBBBUU=O2(iOZlDcsdKf1H(^+o4z_@@zaaXyuj3jpGK$d@S*wo|2{3Pc{|R{^w@mbX1`J2I6hlX<Eg#W({JEpP5;-Ktkb_GGqTq6XOp$=xRW2)W0!tL;vq}7R$It!Y1q*z)%!F!^3YWRr@cOY4tLS)$<ytG&a<cgB+rYN5OJ}N&y8;0^0{~K-|yah`sGi%`%mxQzx$V^Zvy|H`X}fwO6S<KcaeSNWRD;3J}*~cx?*R4Ozznb+8rJ#F8k+C;js>k=K?sfaW0JIna+gcP>Da{4Q`{IlF25Ev4?!{@gh4O{{vUr+xxo@r)U1OJ4epW*;}u16t8@;#|`uc8r&ay>eh7){yz<_<3+6dwA1tF@rV_;T{sL~5bhM<yL^xy0dZpDVeJQ{p1-mTM#Jf@JOdE>RvaYYd(kKAh$v1li5#sl#z_w2DMoE-Qb9Dra46{~qkFS3Tw=3ev4)HmjZZ#L%_bYHe0kst&b+DUhy3vR{-4!|<AhEt1eVH29OBHPp-v-Q#a55saN-Xyf?d7K7|Pc(Ti`XHocquqrum2K2(O0=oPUYv-Dy&VkE65v;4noy%U^r+KnA^P1m+}5!N<u0JZbmDS1=6cMO}|=9}p?}8YRHQKffIp#<~}@^HFkd3OA7L)S#c1Up>BodVYy_ErX-8<MQxf&#x5Y>GqX^Mi0^&9he+nhw&J4?sInVro&~KhuW%xNg`8NT6W}r!kIG;X|d|S^I;xE%X4FHR`}Y{M*~!&=d^5-!zq3f^O~XWvNe4d2@pR+e#a%tO{ezy(%VF~9zBsHviAXY=;)rJFU2Io!ofKMyc_=u)Cx^cnov&*N^f{to#&b<v=fTU;*AO}*yWH5hCHv+Uq8;${T)gye0}uiC7hzv_p0wVuq{CLfPc?y;y-@6f4%>HcYps^@Lh58j~mbQz#1Mac%70b=H8m%TF_5t{5v@PL+~5AYaREBOe%0eYKV!89YqI(C*5k!1MoYScGDp?GK-(ABwU}v0Mqez35a4cu3VpEPDDXDV`2{8DMbS5)CXH<y^xQv%5CjEZ>^;odksJiAkQ0^fAU3>*Hi$0fGdC5hm|<?2wv_iy&AU<UlsAXTr=4gy|0Tt?nRwHy*Xo2aczeV(1pBrS^6nwzMo{DyMy2u;EUrcb?|$tE=l3h#RXf@??Y~7xRW|r7s(}Bi>QjxLx3b!5)0XM9f>^$UtqQa$gk-ea^jS;(^&LFfLrG%L662Oi-Mp+_SH-}fp^dsKX^89U_n09F&R*Tu`C_P4WpJrC6zJAf6k0?SAQe9n_FuhH!}lPm!z(4vOV|pEPi=jGZh>v^i4U>kUM7J9M}}xujqFc-uZ<H-b-^H$YMJF-6lcTMvq!X@&@Z3o!aoRqI2tx{dm|A=W{E@4=D2a;PtkQHEQuI<!8uO!gmHWXyHo{`Plwe+Z_TApV95Be`7c{`@6eGV><uN;mD&mPw5|GILAn08bFya&Q8L^|2^J#Z&e-h@yQgdVV-8ZrXuw_`%H&3PY0Uwf#O)eD@6Efg#o7||FotD;&96})^X5kYmj$nd$@62pok4jHH$x7NNHIa1I;p)&&1z={Bp*!D;+Gk@tv>}PBL$>oEui_<gAf3>vdv;KiOpBOUE6i>W%Ue_W7e%$v7*Yoz#5M>Q5UO-E<H&5CYV==<+*JtQ09UFlrJEqLHFrt6HD2CMz%s3h^Rhzz(&2Oqc0U*+uF?x~vJa=qDH}6{iYVW?Dy_0t=mRe_4NLk$21+{jg_mjUvW`T;xo9%4KRT6+9X@j?BsPIPltlxwIG2JFea0<`b`Zvt~HVkcCPr1o=5e-Lnez4KmqY1+&ReXuw|k_z1}v2({$J-0SCmrt^OKzv+iGDX>PO;rK21?4Le({6RVU>&4@9e-F8F*`MKG%edNvd&Wao6*%RQ7A0c(K6o+DlFS^Xog{xVFzjvnAY#@16Yo$&3OToU4dzLV%CfD%z=N?G29}Iw-^$&;nlFbW0MgCC^BrS6x&6+V=H$&glr=gR7JaXs#Pw+Ji|yjgl(7cvy(21Ca8x_BcBIJGH+*29EL!gw0{ap)Nevk#7G{Eghu~I?loq9M<P$40Y36m9PlZ8wTTSo+1VBfJX!=d+>%6EiRr~<}7XDXys;e#ahGxvwOV?eZoZ^KK=NI3D4w$9)Xoy3qrb|%%^Of=AyZ3*2b#{g04@x`3XYT1k`E4`V&eP`?61)ixZDh8VE~qQY%M?qP&jX+)0N!YX(13}zMv@%>?WY>KPcudHsWdgyh~$AKfv*@Jh&yd|3SjA4d7~cIKd}pgLKKb^brIgl=}30oqGyn>m?Vvq&Uo!`&k!2{11+X0#agSIDPK+o%bAhlx|LIq0J(Dtg*{OXcYX=_a}uE}ch;_wck{J69FZE}%4M*pE!x^Q$Gi|2--}GWr^o{rw&t<IL26E&2mW#bCy!+g8L&>{EUN@P%QJ%`(!-G9KA`rnwqDiFf|~e*4T~|Q3BHsJmnfRT4N;a{EeWeq4?!g#XmY=x{39i!Wa68I{hah&uKX(6#<A|7O>{w7dYmd;O>UkIvx{M6m*xgPZ6dSY3x@iosx3|#UWSh6!&xT6*p2^1+>BvyVZ$ei$<8>AV;mCuu{6r^Ko(M@IKhwvHPIFz=+0X=)!F{3j;317U7Bj=Nsmf3dc_h!*^m_z=cKG6?Ug`eGuEKUoZIRQ1HpGK4Nnsm;8zt!8_1n7VhoCJXh3+%+rMF)`Wp=}#v|XsoR9P2Stv_jIvDPW-$jpXOv-ANp7sMs#-+5AC8VMtrh;CA(~e{}sEv}*49pxyQzCU4FhUA`IyCoK$^ot2H!{C&h!}qwl8McL>K;>Rxq2kVmauO8p24*U29(7IzKxW{_+bkpI>b;<O&pz+&R8f1=n$*K@D1%uXKr$el|Xa&$U`v6N-+*WRBa;Rz%L&Pb>N+7c+GTn5+JV<1h3L&Nz3rc9GRdH&$EPikh^UWpKGtNZd|`jy}rvq61V$P4E8Hc28s@}`x7FEpm`rqMT5=*Pe!^Fy5s_w-|)*=wS+rlN-1c}*=L!;iqM_&6IMV1j)rQy61Oe2XN{1$(%@r^VC%>kGUr0bn{fGC0r4D~OJ9LG#zdIe=kd<E;D_>M#vVUD88YX<cr60?{14FYvO3^}KhClnhsSL${L>qu%V2P5Z}3+n7_EXGjaNM1RA6!hYVma>zC<iJp`t;)!CrQ#da}c}r6OwpaC42S(~0A6+iG42UJ|_r>nbS^o)m^RZf$R=7A3cD?t-*6-DyPK6%}5I5*$|N*jX&b?s8i0f|xiJmRM~?h;RXyCGnw}^mwotreDaN;5a^R>1oWM>YowpP(gxt373lMgtC#3o$DOTy0+&=g{fusHM5w#5|f-!i$s|(&}wF|<LQLdi1z^tioAPkdXou^DW=#WcnQO79~!;99WaAIAE5ZN-rlu?t>Dqrsy)X@48d(m1d_J6wBY=_A#ZlOGQz_>V+RUZLjx`sf@(4yc$z?wO{Jg+1%?oZFZzzdN=+3ODMvA;BL?J=?5U6$E|%jb>=ST+qr|l_9(NvDO$yHLbH27nsx1Ca@k-3*3=2=<%0L$VY-}=gQem5wz9s%wD>Z3#v;Y~ThWY2HWwVsn-fzn6D5--hdUU55L>tmnw9=K>2C1M=6S<ZW$&{=uwW#uX^p*HEApVdC6Kk>t^17|IUQ8sKcMt(1h{Qj)4rTROCPaM@e5mn~KOLNGa;6oc5mva(TMv$$G_1<qs$gKXDJHw7O-0dCutJ|OKk|`*mD(z?rkH7GO1u-R-H~Y3RWF}IxdED(5l<tR%u($0L`3=`6JjrWTfuykv-(sXFV$`rrorxuf^NBInP6<}worR=u?!`xJ=WckP9^}5%6G%E(xfPY@8CSe`jEm>mkBVp-+%yPi8ovpzyVT2;nr52U(_-rtOU`j?Pw(11@U*6Ce#~68mzui-tx9P;4BwaaK9+3%P;@frrGd{<OKn}BKgI{$!Q@*fu0XdIa<?lZ*3&89o9N_?s40;3e00d0VsD$P=-ZUN^y4lLP~_5#bbx&dW=kG{0*fExL8;mpTY0q(92klaogx@f1K9SxT=MYaIYFM<?IvYd7*33-YJlYchOoH2;&*s3k!-Kt;&19Ar(!M^-uzQoV40zDSQs=Lpu`imDwW*BA||EhZCOF0`$PtZDJmp<<Suu*ivM)%?RXiC@aLcaw3I5jG<uDd9Jyk%pOO|$|7QjsB`qIrQKI9cNpsodyO;bx8FDr9IO<mr_&oPDJ<S4i3jyzU^eUmS1#2bNy*mhHZ=vu5tVN-z5Zq*96{*Pfpcl7WA{p)MwE2E+{J5_yEB9zYq=3ru!;2h`a}dQ$22yxD!yAfh=ypx<VNqQZe-0&EyZ6{iT*kgq`2e;Fb7J))RiE$qU%AtaK@b}02Vrkbv5n0XjPRw<qYGJ&K-hE!A-#&d&Ai-DUPv3CoR5?_E(r1*&D>~*B%dTA0aEuT(mc?nAz)gzN;%15Gy0-GQ7o@#F#wih-p!^6Lx9E^xMnZ7!@)>G?<*AZB!4CfDJhp(kHMp)NCS$;!JvIvT!v1(3w9Wp3@6Ijo|k=(8>h<zJ2x)IJ^+cN-5iys_~y+PYr_bTOy0jG2s|YM}c-4Hc%e3sBoq})>*d~k05@7lPMb}sPz1OaNEUyhJ+V+v26t?C`BO5`HrP`Oa1+^qzsY$!-akMY(|)bRM#YPI!#TjKPD#R%~HKrNq`H;grU%8k>0&B(le~@)oegy^7pRMp#QIozKBi~Y<M@KD3=)m+WAy*9AWX`1*569lW;7M0W}#+bctAH0sk^_IV>_UYJUZDD~K?#7PmmzYDL3SjRL%?h*GyS+wz#)x}-+Htu>@t!h#$SuKDp~3YQI|ur&I?j1H5aT{N>6X3h3O4y&zVda2Bx(rZtn%qI1KDXfe3Z9Yua>u65ugsCZ7fUyR1yk_SyvZwX<Ia)T_UE7w1FIXfK&KzR<HfycTp%;$dH42AIz1+_8p56<=K|ArA%BnnlPTg`@V7_5~@p=BfW<<`4vcMY!@j8NALh&k+s+6!pDGC7K-0?^=7gES?jU_H2tjko7C?VJ+?=0+R>%tzj2-ipT!EueP<@A*|)fe3~!{7OP8?Qs#+=5pS#c})<2-O}j#-kI<V=b`_G^70Dp&F!=wgVa|aauZR@IGwdn>PSd-oE>@U=3HG5z^UX262_l+H&Q*GVQuFFJ%XiVAbp6hO@~|D$k9Ch%vK*Rnkp$<<RHU7?dT$YpYUP+)Ui!g)%T7uVA@ZKAV^UnFWVzU(*iE_9P2st{+-q7T9K9W~Nh0=0{hQYe2yX0%3PCH+rI!b*bQXoBtAY^cs`DplCGf=O`M-S@p;{41wK3k9K9<Uu5_A`6$LR1Y_mijOPYC<)p43x=eUKT_VyL{P5DnSca0J#ZC8%SJ>m~x7Ak%F>VU39}FW22cUp#B;WvC>A8O0%`kXD-WLrjeFGX@!1_|!8rW=r_g$&t78FeSz&eptU!K}k?lU7fr%LsC@n@b`slhBhvAM(IQn&}3R23zQ&IGiH11AYttqj_&2*7YGlK$+6c^u*w{bT)Z;&`k2G**G)RQ7hoU<&Y3A<<Tbs>l_6Q<a;*Fayn<E3{%y9m+PQK!cpvzj4`;7I;wxC0pK+7sVcb5o~BsUkD)AkoGLZK$L}00beaxHF2Eb48t%Cq!U%Il?+)nvFxPB*4{Y&m{nU9J=C0g!Civm*nM>w0U~R~SW?X<O_%BbC`En>j3I-2V|6wnDI-<$z)=aK!fJlTErj?f_06jnwF(wkK)M)SYkEzWfmCBv1YoG%qk)oE;3u0_St$~u5}UNjYG)9)xMuQ_D11n+U(nQh^=hVAGo^iqc4Im9cTRYA6kB%R7|^(FvhAZ~qUM%K*+-`qe-XiDojFF@ELzkMQRKmTIqwIsSe9Dj8;qha{@56=f<Y#N@=81-SCMb?Fi<e=IW+vT@!Wl**+2zj@sSgbeHZdO>_xI97gv;n>6Pqf;lA5_%XDcs0@Iil7Rx;`v9%V=<~JsfyByAUMP-cx08f`+Q6LkN`Io`}jJk1Z1`WlvQXVQ$KhC^9-;5`Rqf_6rGethS${H+ri;e|GNysEd*HDoWQX})Z!3T#j{EA}4rs|rqnj{_)mP8ty4ZAJS+)Q%>@R%UC`MF?nVDEFlC?nrQL}`dm)8MCbk_1td$SY5315~+XV6}06YeDXy3Ty};=jg$eA|f#V9Y^qd7oC22flCKYPFfa;>9U~Hpt+MEH1wUXQo(;>*(oOfgdw5t`jsG2-#^MzAQ>JzXSKHeJB21D_K|wq>4QXAKe+&Wy})lF)etpZP!?k+K?osZ4WU;Pric;;GvGo1G?<BTQR%qlo!!fKx#$B2CKgR2T6zzXq8G4Z(W91<1Ou!K!eyi$x#E!k1`LeyR=M7(=uuW!uDGT>g?X+O1sun212focE_#DwzA|Kl==v50Lo$UWTVijDV7V$BS`1N1r|g=a#T%~}=c+mLJUl`D#+B^g2{ocY;ZZs|r{5s-0}H&BN*NuWTn>yu840^=4W65|DUS|<B{e|mKT76~A#XkBQ6mmpAPcD(8=5h((~UW<BuDGpa$C1^pTJ-&G9YJ$?kORKAD52T!X%mpdkr%1fU#(OEE3*fwc+}jqO6sYNyF?M8T%crrA`=f=!CZP5jezf@WI0!7>^8#SQNeDB?RF0ToD@*%V-*4JCFSR1BW`1xL!CVJrEt~it@5>fQ10Srsn4Qp+`PbrF=CsrwesDMnsb|Ua7X=UJONUpa{%xdulgRrlHQDp2xR<WehnF7BAa{E)}9fiB)p79yr4^K4bx;$f*$wrgan3odw|KRG0*1)}(4=7cHU%s5CiQ%T#m*o|LJ!N{#8O@CJlVk%4f6nPi8Owd46rV$L*Xsw?%=ERT#fF;jwRzUgGKt7gjkBomgB&59^Ru$=~7DroBE_EW){0mqCP&I0d9TZ5+6XoIwVRlsJWzA@XK0h3O_U@w247&|g!l%NstoKMixm{75tADXAatdZj2&es`CWeVHao^K)$mJ_g)4_hlUu|!^IHad!v5tpWA5<X3WXsW6bhn-;oiwnq+RRo4vk^A+lfjt$Y5s4rKfn$ZOog=8Cb2+;1$q@&SlHj2RlEeb|IPw&xyQPv*K7!Rc@)|y(Ogno5q;hq-F{Vr+TcU$?C~DkFu1i4KM?}xV)<?}}#z#XU1t)deR((k*@=H2<;!Q)5phEYPKO~!m`MnvWBXJv!7HsOk&E~-_jVi!27L&+$1?KlV{iYzyRmv1n>a8i|NDgMdPDp|CSq3G#bE<QLI*%KJmxbuQ7<iK5#4)9fJ*_EpV^U3BsXWclDlz4*^j^(56K;Z#!BJJ&<m^Q@I^{sC7l40JL8zXUPEFn0EYB!*bs{xns9fURH40#{L|(I}a+>;O0Rm+qDF9>kJ!|CF<8`2N@bT($b%}jK4g%<tq9K)4XMoPG+@I0W5b2fTbk&A5uzU*$$L-{KX6A6O^T>_gCL>Ze3STaY7O;BjinKyBc-mQnmRI>*qEi{pw&6>b%g(7_(be$-4rOD?a?%SIZONPrsv6QSXK`p`dtEi1r`IazCbMX!#Klk%aLZ$4hb&9Uv}pr4M`zCP)tRF?VCD|9rWI1q+8N1~ZBTBocwi<TN_ykEg=nxE#BW~9HCny}WTQ1&E_BZo6MxA;4<{%+2={!~X4afn&PghANN^bP8~>i-N*5rCGkYx3Slb^SQP4KL*n(b2b>vRnSVhsLOqk(PZ23zxP#DX2v$7Mya!*x%S=2d(VwBCDIFG1rJds-|NKG2_pvpEVkUE{a*wXu3eOtIc5$|lTtE`#@{U88?-mDXx@@?OQfue~+hYvZEo__zBJak#p#K}Y!_$ZwS&lfqOx(_#6FB8B=UYUeGY39(&>8Kp5igT@*&#ECaRWB3wfnFi5U4d|QF5Bd`GHJVFjMwDFfDL7-l9xj|BqwokfjvxF(merGKFxkl5UMG};2mG0<-{$Ut4BVkmm`%0#oJdx6p7W2c&d?U4nYUn1}`FJc;kp^cPX|~;OZ?ga8y1Qbj4*f?4*xbSSp8bYfP=v7R_zz%SD(-`}(EX)fiBfhQt6#(U2XV^Zzp%G`Zr8%bH;rdR-{@<@IJ3mpj+h;hGaRZKe@^Q@RhylhWgv>BbgnCm5xNR7~2E7s|<}9`^ulooAC&Nh-Ay)x3BSs+NE;E+Eb#9qMS)#J|CMJgakNgor_>j+==e(GJ=ygsQ&i=D{Zzs1&A`xfETqe`nd$nX9hihup@BN>Tu>EMjh(^k=FXYG_k-=^SmYl^j-LQ#eUZTD57gv(6v<z>!ssAa{c)SYuZ|H~sl#TvTuBR_m(mV_u+Tjf$IaXx%;(IxRDymOTgdr%vWB5pHj_lTW(yn3`M6k!9hF94v^ahdB$RrxZU*c~7-L=1r1z$d!(9(IM%v?P*fE>>Dbb(x>6jrh*D#a?VuF%Aq<Alxo02=I1>NI1Ou2a=<_c=EJ~+_-7Ue<jGOHc_?slP-Ed7{Glbk@#FHa=o4_jT-yi`>Lcj>ZJU9^s=`R8W^WB(;Z%Wc<KsT39Fy~;HN(>yy#PkkYn<dN-*_~ea`&fpVH5znsYb1QFIM=TDdR{t)6jQvng!6Cy*J$AX;VtIdMqPDBE}iH*OjOvqfUoPlKJ%xQN+9xIH|+ekEJ)ng|CoUh*5(Dz-(ZAUWePCyZ26<l)c0F22cfr7LAp^@{p<zL(FNeyrmdNQ>Kn)m9-@(X%Wv{^mak)74|^G<V7e<`nuGsR~p?mR<L+Ja>hC0fb`;|TDN_SmtxSe%SKRGIe-Xc3<tu@m|lP;pGX=!N=K0?5llLT7+0jTq-B#@J>H|0IE!hApHd(13Wbt)B(HSObFl0}?FdU@Idvn`_IEJ4pyZJN;d#>;9-NYk2+MjfDj6do2*#OIU?o@5G46G04FUNt2H3QJp&V-O>S3sW*HPJMZqzSrZb;dbC@!`oSnZuSE;2;EsodABhv79wO0K`EV(^v5P&lw)>d8>uw_(twLad3_6SIw^M2YHnNY&wDFT;>TWV(8GE1AaN5~;VMOhj7c7GE^s5irs~K{8lKr<PEOLilK|hB1B;>++v~9cSfj+*K_xOL#lqTT`Hysm8?rOYn+QLD?IJ=hPt$C3+CR@Yp72638I-fsGCFAhxxHy3nyrAsAJxRCI(ie$#%l!-;}6n*oFHbW2!N0%feKVjnU%H<g<a_7WlivLjkNpnRQI*TyRx6<|1xi&-$y)<*SJEejQ8USle^CY8sFRHMFB+8n}QY~2-Ts>D8vmXdJLm?1pBgg5cMhStHf5%1PaFz^gpNph!U-^OuoHIMU2$~|%M5nT`31qlV_hJMx(Su63~FufBbry@kn8rrU4E~G65t6TRhqb1N}IcU0d8%qg9$RiLuolDR!=~82ikO!bj0iebp-?p@&2P>mY#Tp6bG^sJ$j2Ux<@t*VRZ%mERt*SS=CKweFj3GA$jbKk2{|cdGfYT=;!zsE`CqgJ-IG%#6Ar(8DO=0D#P5=?2i>IXDr--@!crR(&kf+{oiz@e>obpRnkLLOE%?VFbPwiTvu7$IPqh_T9ND+Hc%{IJ;K_+2gWOUJGzVZ30eEie<JF5l3xW&t|q)76JH#(<Tbz}l7#@v!Mp3O0NF>9N;=I!`K)ZX*blZxBT!b!^LRxG1PVMmj^t{uCDl&;i8Rt2<5UsFy<k>zxp{7@4qZaX2Qhip;kH-?i<Jt)zRjP|4=x@R-v^;J%$d~FvJcll+xA#hEZeSPokty8q%TcsV-RP{}x88?>}q=zd{7gWr)vAsYR3k2YzG2>}oYb%Re4<B1$(}5d>)0PO|sU>G;Z?8IGg>Hj<3f5_QvKkPwKGYF96uqP>jD$LUP2H{Lu8_pM5`%fEYM`XY2dAPyMfIEmCptj&s((DKF)m2}e9}Vw%n0PdeYk>B-SU8Mdp%%~EQOk3%t>3M-@m1fYWaeanPwGDkBC0rtlsHmWL`X7BTi4ClG%9%sqsSF@Io0tZM06(T`WZ)P-;aTvsE?5O0&C?;-IBec$-1IH?~~%Rul%U@auho8vJi+t@dVovdCNa{ir~IsYS~@QP$`EB?=&!nG}O;l}}$rjisQLRrY%7l<MyH(zO{Nb4CP$sYx}-`jqpFf=QyZSHgWgVH>6!MuEREWh%3*agT%6Tcb{-qsT>1o<f<4Y|m08c<}#vsiJm)LMo0S-OVk66VhnNrJb!0u^ed+ls1t?p$12*c>K~<qZEpD3Pl24QW|%?-bw?#g&0G<qNN=V(P7jjZ+5go+oO}K?fmk^^>%sFDAx7pDsx;GpS$+TIvf!x7~c#rO~4@qDKWBhGc;MJWzU+OkBIBxl*kr_HrDQ?!VL}N;k*)j^^Pvj-<^+vx$;f*Ohj0^NcEvRS!hnKjb`k#$S*Qqd~3va(X#2yD%+(ZW|V#Np8Bg7B~!N>yzsQ(v(>qc4`oGCeFHeB1}S$>v7=_e+hifjjaleb-1T+##z{Q93%T>{__OtPbY8cttc~Te!p@2%gP39L8*=T`(~0c|)|s+dRFA8%4pP93ZE6EL3OrI};n<A@J0fhX_M>i9>()hw7*EON0o24?<E9&GE=>uc4D+llJjzTUv#0$6M7Doy?LpB9E4j&Ts8nEeeC7lNI(h=nTZ@rBI#Pj3;|#zB1eu;~9q@-9n<wMj+FM*KVPR*{Aifudm9PU-qGYs3B^79Tc_`u88<?_@v=1NoA)|Xc<tVqqqztOV=?tG$Ym}Pq9CqOo0)e8c%da|io#(7>qB@I#-cN)QQ^curs8M|%9oE9b8kjDRe<><(f_qsNOSsbI6%2pn^XCicX+A=|gN!8aReSu3b`v$#Jvww?(9~qrM3d}G3V9kxQJ*cz{41LKY!x)0UTf!@0udRyOpIZl3N)@s`=?23l?s%7APWTx4k)NBz#N65B$%YD&1NmKfj!|IBP<mP)FKL()@E{}a&Np|1F9yMs^y-7R_B|7+A|SJWcoXshk~vsZZ}g&@b761{55A^jUPtOtdTJZt?KUqZ2s9co;~ktiO`U~w@R}>JO0-;e^V?8+`{XLNbHCDlDO&?(9iNhY&Q4-3yMQW2g!hDDr<YBOFi6)Z7Zl2-)xi=@k}Uqc_@Pbx=!9-q8+N3q`+VxLq%Q^;|OV?O21)Dteo}uVDzx9;{`h1NF<?zOqr_3Fy5q(0GN=7V(hktMiCQ})|FxPz)~wUnFYC5zX+QmE0xA_a82nO?~PF@q>Nv1&%VaFv0r({XkT7W_QBdBo6KmYiAx(%^_CXzIq0jyK1cU=9~AXbuCI;DiB+2hBVR>TKN*hiMWGX~sN!>wZ93volD|4CkAPJn9)PGOt|9DIgBBRQ2Db!LFYQ=Y>kq#W7kH%_CKtN0uMU#~@9b&fjz8p?u0$0l>*YfGT3@)RRdgn&p@KXxb0MS6vE4>T@1&4XBMl)gll*@iZ=qY=(;w5faV#E$ebcbK3>~nTdV9a~KC(>PnUHZ8wz#T198sS{U6h2mD4N~kgY--Z$7J4w^>K+F{ue@Vn~D"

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
