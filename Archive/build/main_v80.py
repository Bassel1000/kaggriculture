"""v80 herd adaptivity (shop-gated 12C cowsub + opp-conditional wool predation) on v79 stack"""
import base64
import copy
import json
import zlib

_ROUTE_B85 = "c-rk<U2j}ha{MoPo(FP<q{zI{(yT44Y#RF5!Nw2_1KA)zuz7Iu7UaK2(tO_A)m7DfF74f9pEM$e_nz<5U0q%M(|^DC*I$19>tB9-@lQX!`0?@m`xl>9FaGV9|M-{x{QQH@AOHHxumAp+|N8v-rx)LR{PWL0zI%H8@zsYHs~5ZPwvV6xz21CUCBNESefib<?c2ALpMCnD)#W>XczXBYyZoioKPPXy{qmdd-n`qsa6f!`%;OJlzJL7kf>%$w7pryn@%!(#+aJIDV%F;SPamhP{ycbZUj6aokB3KndC*}r&t1IyH2wBvpJ#76eR1EE$ty1&$KLhL$2V_Z|NQwYA3lERy7RLApiW*kdy4Gf+s9X1qkm!kXMc*{v)jJ^@b$y1N71FjH{DS?J$OFuaWA~zZeM@?{rB6qPd|VqG9NGAg3o>a;lt@^$xmjpqndO*Z_;sK!BPTmJ2q|i_+k5Q{^{#5kzxPCmzGT4aQ@@-laGUKtyQaw`}Ht+?`cN!u|9uiIzr`1kE_iZ*!ZRW_;qG@@*s2k&%cZNY4YCVIUM?Zc)-Q`jz=UI_~Yqv*@Cd3y!VFjj?*27dH#Mi%$ve6v-yt0J^S_&;|}JTjr;!F<rmLQh36UgwSFxbZ@tmjRTw)61{Pc(&p4oDLJtj4uPqGd`Pt5Zf-7lgK<BS2J(xUh_Mv49O$Rx%Ftwcnu0Jr1`i7Y|6#l4jW1pLK_?_{Tc>kXM_V6p`Ay04LZeM-)`48K7AKtuu^Uw1m?(`)1#frfT?D*uFN6TRLW4P}QPRqqtKkxU{O`5Ni?c;og&sXW(P<1@C%nHm#m-jSzHR!T))*N?ZbS~0!)aYRTo-mTVbLIS)=V>O`zeDXkoizKkwQy_Cr^Couo$R}Tbxz*(n6I+N?J_hs3*U5chX2u&`fb0uQHWGH+$H2B?^}we=rtCvUgl`Ciz_o0)xFH#Cog>j1hMDIbwLJr=5`JbFG5IU`|Qy?7zCx!1ZLt`Ypvx<-1))L95oqfV`b+N+zXm}eBgJF@BY-oGsq~PRzb)4vWENA>;X5{o`(x~$Z=++jXb!#fzdm;19D?3pKowe+~B~&$vaRW!8FFekG94#p=U6_59P432LcrQuqcdqA_EZHDGd>_J$@rZqF|bA%20%~MOcu;`c#Vqq}GVIkwZAJfc{tCRXo?0dJlq$;suj^=uHDSGAcK39P`-V^H@wSncgL-<|26K3X4W}-7IeXsWMNokNBP~qqXtcyNq1nZq1{z=2gG~c;`=KsC&n4Fz{!?32umG?Gn^CYsnN$M!rDxCFngHqJ}L)Xyd<%9URai+GG~dxM7L>rcVEbJw6AM;GLe}2L8r4y{=(FFe~i*+?2l}pKs62ad1H(lDw^P?E|aLcu~iU%eX3Kv+nkHK%7QxyQ01I%w|^0x;pJ%3&oHSSsdd$c+<14W?{5tVUpZt?SW3<d2<}2WP<<@q+wT;FPGDp15<=sRSO%m(GtnRCLIF>UE?%j=7wU3^KqI{8dK{Y695b#s|0jpwe0$t%p{7k(xv2>5OEJCD+KVf27;LcxCAdUa2_Z4%AV&oypF;bdO={y__%@5C+~Uv?&-&>WddA)+diDdfzYuydH3~l+l*OYdU|HY-&)0!&#(9-?8r4{-^>`(%?KbkU5<}~T}sZLg;2wx=-ug$;}DJ8sTt|Xy4}biBY0%k=sO)naU@y@f6X)2jMj6f`Ep9O|Hb|N{=>V+-8b8J@BR$dHgXQs`^Gv3016R<D^SHE;(5_~&zz4fKHVlcW?Vmez3A%M^yfDI<s4Vc6t_q2tE`YKnD|9-mYk@2xd?ie3q!Y?pk=l~{WI>cFb4zN5T9(&?2`VBarjzsZ7;oUO53a^(p6)N&{AO6drD_cteANd&hri<Cz3xsYvJjdG?>?=Ep~cviWIG&Er8C2+D^RO8L2(AYEstY-i#Ik=z9E}>gU;feR}%*&z)h19|7sZAK(UDq(@<cVD8_OM&*vrDf{&E;qh8!sGk3tUahgm=b=x!qD-FC1Cq!=hYDZpLkLxXm=7=<2p^=#*>`NmNNESHjBYwevjy(>dfAKX3=$-$RL*^J6Cl<u#R(-OO+qX=gYWW3aU2V2(4h_BcyfpyEDt(O2U+<pOKd2(9p?0W!%&IYr}D*M<IzZk%sADFGO+P<2dcvl&FSpCGo68z#phr?A-5rIa*My}<2jpV<)l_MYF#4@064~U*9%&EGD{oxND}KTnJLD|AzSgnmaMsKG#8k<oIa6f4iG+k^5+tq5Qst2*>6Lai#K;P^7vcL9o}@gi&&r^te2-BG+e{XDO<fv<WnwfXEV9ws~JA=a!m@7g-Hk7G`dsFcGBU0|K>tbM>1|DL^@)|7bnP;-?Fwpr@=dHuAcLQg9W1gf;n(Bxi!v|gsr<CSTruBLp<VtdF1e9V56sF#h>U<(-6UFam9Nlzir|rBaQ+#Cg+IQ%yBt;St-@d_DqfYL+nDZH;fEUAO8j}vEZg2+mVlxG$rXhie5^^pwuN^wf~(lqC0ATUZYH~G-12|b+1e6GTbzupSLsTy_f;P+zZsA^A_~uf!A#t615=B*;L+lZ?h5g7##-$%^wQ@7hKnzqwR~@l%@#w7W~X&_i11q#V^@-4{0edJPiDZ-^2yS7^nq$4pg{#a`6>&3d)X@wK58(@w53(LrHu978K4D4}lGHPA2{<yS%_JPkSUsWt*G{j_zKz84PF~u~I8eRu6jhIplb_PrrZj_K$~vl_sg=H1_>tuGeX#;|{sUCsov%BN5|(F~kSZ<Dh_=IveLdM)HYPjD(WulqId;<rpzLcWJ&?JAgR4isSa-jB$p=$xvv`OkgoZup4Fspe5pX8x8S9f09KO=L)MF2Ol95f#5V4s_1oV*S8dss#D>8N?q&)I3|QpDs3x)weYF$NeA~gu$hw~4S7l$8b;mDO#*}}HA-`suro|?H(Um=bFL#EBac&SqJVyW6_}YcCjfz0OD*}Bk$`6v^Z!o2-p{~dGyq`7o214Sl^)L4g|-_hf06As<CnuiNgyYUs7L7(+x4d=9~1}2(mRp0$!~$wm4-%I;oTOy6n#S6i{UKsq0rs>x!g|>ozb+-G;f5>R?x$ll0Oq~r5g5#8_#IVn(<cWQA$tcbJV1@Q&oWZ7(MNHtZ1%~P*i})waV2}62RP@8XHk!Hbx&sxq=b-E81sHYk<Fr&DxV4HQRvC>tiLFD>R<y^HfbNpmG2J?{vx}zTv8sd|B=vac{6Cn9!1oYE_pT3%&x1yok4Zl2hd+m)-%LF^!SZLWsUw*n$nS#zZ)<-SGJf5lqhptn^`cIjY;DEXXu~$Wb#9sUbw$US7FiRPcGv?)(Z_x4ud|cBDK$;^5dxBJeC3skcH|s}glB5N2UMlN%c+B7&N!n+N>Ns3t>;X!4BDpjQ6qY4MzHab^q2rQ>B8Wx-IsZmpUx&E#Y5xK^NzMbi(L3y(Hfr{n|MK>W5Bl?T6ldV0T=!L&`G7e(z>>d@Xc<l~{dA1K)P+w=&WJwE8icy(?A2o{wRxc1{dptyunURnMDzdvLOB*`G{r=qI(LiSyJpaWeB)jpCxnM6Uhglsyu;0%AZqX9t)uV(TE1K=E~f?}(1DoO-0L~*7=*|<AIOvn6(i$A~{>xQ4pw^?<i^OKY0uFzmQK<E$XLx5_yNpnBe-n+Rd-#e3na*uRU-1V~2V2kped*?iN_E_Jq*A;37a%xelDe0Nzz0b#|x0G+KJHjJl?Tr@MDVu{H`Ax^($i7aPOin~y#~_k(Z=VkN>S->4BW?IdWjc(XakJl=o+;P3m^GcR)10UbIC#>-<yDK5#Vhh=*{li*N1m#OkchZIdE)!P#v|FvJDut0%tU&y7{Qw}Q4pNv=L7K6<k^CwrL6#hqI$sGk9|`g+I0Rn)yICGPdyfThB=xbO^z0?+>hJ>%y-~x#9&^MR~p4;1MZfM5ih2&TC61QEYriC8kLzi`>?<~IAwLIepmP%h=o3ug)OWayv~POGNS~J!U-?THEgP0Z-$T}mWqTBJQii>R_Zy^udyu90X~xKhKi~PB|(EIP522DRj-P9%?-TO5-imigT6fYz{RUI!Zvv-g-nOa2_q$D7)>!Etbp^qCQrzj6426uHnvo0ChFt_XTgr;(z|_f<ykK?p0iOS_R<UDD~7jsvSaR+*)gV!A5Wf5<m(uf-Bu{_7a1#s<pZ9SuOnm11&;V?BuxPLX~<)TLJ8)frEj~%at8ozuBh;|thA7Gk%GCcIrEHPzcM|~V~wsp!fwEDNRk0_!g+<Tc=Aai_x#N6Q&`qjc_%FD#y1B`Y*VMa+)sURF;2Vk_Y4VS^|Lw{!5+s4EK-Ac04%E!AeL0bs@vxnt817$@@B^O_?ja5vQ{>BO(tK5Ci6;lD<u`8Gne}5@;g~n2p`vJWyem*%TfN5#iCOSMbPeq{G6FU7u^Udy`1;KIG4v%6WDs7brve8fi7e-Agf?(%F&ac!7_UJJJ5_E$Ab|+G&2W%k!A{(qDD*!oGRj0YI%Vz8|_0(=%A_=m0^f%1;rQ!Q6~SJ>?TR#FQ>GEia+4xBv7d$CIO1m6lkJ9$fggAE&j?UsKWIO+zpzx6}d0FW$Inni%J@=q$GHA)62!g4g*{g#I>-AzVlS;gq~3}&}9UDJJ+Ihb{Q9->6dkjUz37TQmMo(ILXhG<;+dhVBl~wBRN&2Dmfm2*cT5G(6UyAYA`7FqRS|dg-onxS#KcV=}Cbp{qZH*Zr9ILjwa1{Su9TsB;gr}@>Fu7r2+`9-T02!#=L%eZBN)sj)j9vf21LcF4H~y9gzp+8`AqA#w2T~vvx1WM(8jVmh~C$p37AP8Xqy<obL+^4Z--d87@?LITfM=%b-C4h^+lL<p8-#lcO>XbOsE6xMnp{La<0V$l}ONyOkv=Af}!;W+f+yr~(2WCKwA_b<fTWO}NBhN9hCIm*J-1Gh1HcQq#y*j{e?>%n(;xfw(i0P)@iLEapHX_$BExSaw6b$Bs!c(Gq=S)ai~)lDDo)Vok3K@$+3k;{{pG<#HRnz&2HOw%1^HJ9|>o=E%9kf~HC!C#%zxNk5Yi6!<3L9y@q3J6;x2Jof7{WuNI$Q^GD-%n4N*XhCUA(WB{>iz(a|XIg`Oj5fxyK6!A0kBo3D*`lw10sxgBmC~|z((7q>#}|V4Y5)udF-Hn+ZBpO!S;LZX6@z0p%_3ckun7D<%om1E=1byya)SHX%CUlrk@cVIl@NiDqc2S(8XI|EDi!)2<3z=PamCpo8oN7mAw`gg0XB}mP$+ki8?9i81|LHD0n%t?Opz!z10Xh%!lQ~>n{}4X%6?Xw<{?@fr?8OcLwd1k>s7Gy5rAPpY+ge&uIP0P?x3Q3G5N8XR>tmohaXg+s?R#K?Cwz9d2d54;*c`Kl10n7L<x1cYhe^LIno><k#B%vHh>UXEn-)UYkR74M#)8fhn_~u+Y4qv%aNU7*HAXynJz&<8cR%k3_ykq*O!Z}C>EH`FI#))t0m8i!jvNQ$0h&xB^!o|jdSdXExroPj-9m%9yzTotq)}!XXn|^N-w6TCNA{pBOvlVU7l-O|08O;trFi&IJ`G1*t-4p+k@Ttyo_C+twL@zu9L&EWTQ+)9N#nv9DBbvEiJuVeQuh|9Q6FW7^NlrLNyLufg(=lWJ<$M61S?F)F~llP)%vLT(*J~jEcT-l)a$1TsR8{Odz{Baa6ldC7P)0wJ%pE&(xao1&`dr%Z(W(*KR=_hWizy6IqI5rWdn}If{rIxh&Pxz^hc2DA*CK<~y?D;wyZ{_trHZ;!>WD1*jl7mc!tCz)L};W>MXI4FLZ{;6t8;O%^RlIYR}&;v_Mo=c1>TG4}ma;N#Kc8y<n~ut^EhCQoSFyJqr=7?l>drC+9ImqUu3?2~xh`}!!a-+T-9k0tKYuuJG>W{$s9QtKrX+7dL=;c=^pi=#&r30*uqKJ5hH{;|2}l2<sdsti0p>q+pnTVOjqcvXB~24D!p#!bOXg@Sw29Q2QV_mf#Mzz*PplQl;T*3X{K%SF)!D8zpCb>xtXv_|Q3KQz#W8n={Pam?$5LvZ#r92B5*KUz7&9)2Pc!5UmPE}O~;19lj&(7*!e2LuJcHB%^=LzMce$pB12fr$WvW(R+zs+ccIA^4fVcIiaLF0m^+q6A%BO?XQZ2}&>uODS)-$W#eyXJR8TqgT!0^HAnl01k}3pfm_bLI-|83st;F<hsP2%huTf7V1vsw_}^s3OYMV2Thxm$0G6CwT~LG%!muUk8fPxv@6t#qlALiF^lD-UVdRd-xNxo8a1*>gpj3NWN~WtH&d;TyAp*AG`s?-xTF||3S7qAV%v-2SWIDwKEdh%aM3O!oQGcBl@cnMKaUpmop#<(+85!Yho@UdDh#^k4JH*$MU98N-majY&KogM71Gm`qxiLN+jW5$6e~byt;@$aB8Tj7CgqrqA#q<YjU2F`cvOY2k)nIs0UpO<{EWqt7z%71#bWqdP*Y=oLQHCyQYfs1hJ-}_6@<!C=kEf?gO=9n*CcRc<JQtZqEVa<$%|<##$9S8=-(zjc&BkJngP!^_Pw+&@j_}`EWy;#8}B)Db8F>g3I79ETqnxx2he&@Q1mRFG|Vh~qRWpik-!gqUzU7nUFbO$R#Q-H<Ql|d0b(i!Fz822uCK6_x2aWFWA$L>zS#<JGO8+T(uQe@HDQ`WL3-YCDy$`i4@P#}QS_T>w6Oxt-G#2iz%rhSndl-?hn=yc1z_EXLrLB@*_A!L16EX?VpVjRkfU^oMyD16z9};=Bt{}Ejqi4i3FeH`9N8FksL(P+OoS_R)70`(u%RM^NARc=>Y$?Z(Lz=Ql>NKU#cl{r5bH0cpfH#HO>sCQ05!kQAwpni`eBfXg>p@h?0Vg=?-EBi7QZ4T*rdX%Qpy83hROAazmz1H<DZ;S`p~?2zDR+n@w-A8aT5VAeHviMih-M13x0_@Gvu+il}G6!R&96|uFS$^vi^CABEsg2+82bliGhUhsoN?hLqipRNs6{^lA!BD?xU|g1;$n6D?C>qn))-Qq?<#l;8YbJE=+-_qL36xi7m!JspgjN?6BA;x9f@}%sB0%FyXXT#;~5FOxb3|v4l$pxhq5otw~X)L2-sq6)gH)Sujnaos4Tufpq{k$RmyOv6@^Kx+Ue1CTaEzz;DP|ihams;C-kWr{gUv^MG5%RzC}4oh;+@YHt+_G<K(vIwN3RH)W%#A;9hkQ9%f(!AGQ_=!xDXXq$_g>J(D|hHi_V>CF<lygCg6vw*;vf%KgiVnpQ2r$vD0G1z|Mtf*uMNjX`bY9tWH*aS+}k@I>LSw`!MoK#JYH0RmC8V@#XauuenoWywPKk%3fJMsMNxp<`Xs#du$mBF<elChMOhW*C70wf3F8~m<ljI6m}FeM<yz~c<WucGoNH&7>p)nwoaOVMmI<UTBYCnzM?^2}qhPe8|*8X!{QLlfqxo|ZC+;@H}0{<OC7h#0oAgUz@f^J<2(hFA);xR;<GWy}7L#z0tVv{c7P`_vTAU_24&+ktDW7V2#(<$+D4UskY`31SQqx14k>mZO)M94+gKq_}x1iDK7fJOrzju-t=g4s%AjDVHtr%KqUd5=Gz<in~m^XXjm|dL%I}68Q?M3Ai<?{*aB;R0=Kt$^?5Tkft+aeF~#EMHnaBXDehPgpPMQ4K?n;<t7g9<+>)5!b(Ij+UQiDpcXvxN_T*33!!5}1Be+yNM2g5LJ5QQc~Wdc1Nl3nFeFR%8&Y$~0VE)u&3)ilnaV{N?hDB#lAjgn7?6=4MBfeGI@1JYB@#`|jy4<{95BbbzkYV_o|f2y?&KZM3}Mw2sg&m0{ox{sCHG5+hhm)(ldge~%|y2Z_?)Q=e$&)9+2}wAWC$Bc+f?m`27en>niQKD#%v{f6tFY5Qr;BWxQQy32)}T~D0AO=B4L(R3y#rDLOPdB+@#i9$GvWP`K$&xA74>TG>MZfV#^EmjnpEeg!SDRugZ#&SKWE&9<%6w32+cpXyT*oxJ-%7RBB@jHVo?LKuf=~S7d_5JxdW#vJhZQbeZxdEH#}G_vs}=<o^p9_V<<C)@%V0J$B#C%C@RON3c@=GYX58YA}-e{HvQMuvv6MrNAO<)!PmuyWk2MpqDVOE`*byGqw_jUL2qZm`A1&qys8lJV5(E<bNb~S5JdY<#&j_TQ{pI&p%Y>8`**0=o_LCJPc$+v>1MzOS%#V{XSvQxay*Qa!Z|)f$z#Vh88`p>mQiuE(H{NDFo(=I0DCDCb=0mfylA`?ebrE-3~7QV9*s>A|5Y?YN^KairzBxr0n@I(M=Gk-MNm2;4YV1rOJSiv{-RIn%YP;0Hz|!(af0l99J6st;=$BlhWaUvjPS~3ia;WsE>jStbSaDY%3If3=E)F9e20%^?W7VE+hiZ&3@}fXF+%?kgqwS4ric)GjMhRQy=KmlGnx`fWeZZha9H6rIvr4XF+R%RJcV8)^K2Z7h}M|97cEeNe54zJid*+E><4FI4(c)fl)vL!_I*;Wg8S^m>K<%FC^l_buJ}Ism?37RnGZcvG$O$L*pXviTpC;gh;v)0ovt@RQRc3yt+s#WVxtvjY#^q)3twdrY!IM*M8|M^{$;8BP7z}ttocZ1;^tsC8MG|)#3`IDSq~;rOva+o`5&5ij6Q0<Q?-DDydnqK<pkcLAoND4J7zh$$^lmm6SwitFj_98}+#vFVz|>7Qtd8+5aXbBPQovFoDuSK1JRN*G;f%+`2g-BK@R*Hqa}AnrDOyOP*kt^w<>Il!_yn*(Ij<4EjawTI!Lk84gj(6eflmAg`8V{B&Fg?h<J)cGO$(5F##dkv0s6Z7RcglV2l*G22N{&yo#bK%0qm<S|3eRnHGanqZ|?dXB>xWycDRS6t*w!ISCbErx!Sc7`u)!$aJr$ym++;x0oEtyJ)X!+2s+4<xQH2yT$Ho5i9FpzFFq(PL^EX=6|nJ7Ww;ll1meg<|fh*;rcY9cu_881i<J1+281x*Wz$pGP6M9b2Q^ZYO+fX<bu`l+vB$SRb9|?2H*qhKQyy2yl|qgUP2iU3Mweg>r54nuA_77L(l(>rtG4Qb>)l1<XB`=E{r+TgP+SAG(e-p|_?X+!5p`S#{cfy8X>-vM9k(SEutPaklwt{|YGF^PUwUhMiFWfL(r^`r#nxw0VsB#wC`>Z8L$=$e%W{b4rToyh4Yv0Sr0Bh4>&OA_Pn&KnSJ8nx<C8&K)OP5Kk6GCiywjH82qGWXc(MyafqrS5x0`WW8;2zcJ#XzwKIIyd(}X+2SfceyhNNTAZ!Cecvb$r{==<kFCW&?U?RC$DpQ}8arE@V=%#lF+<eo(|rHAom}%K&m$3e8U#=mvL;pxY~#vtB6*2)Ir4b&P2w^#M!OlWoQt=t`u-3Jvqn$OESqVs>UE{$WI5DZPNT`()0$75Gym)5A!xdfM`?l>)G9;>r6t2Jp$gHD>XDO*2uV}fNoY8Qg}mJSY@AE~n#T>*L8k#o#vE`e(MfGgk&<ydBaZ*#EoRO+J>$;IrD-{H04#t^2V-z-429%e(j;kic0W|{5k<PFsm6+h+<`vM)APK<3&LU%k|Uc0-a7MD5_STs?rMbIRzO{(iH88z2~X+)TAX1>d=-{8;OXM8*u_j(4ss?Cvdc*VLR2<QU#3uIp~-kQr0x>1#tg8fmHx<7;<JYO@*1`BFx)b|fa3A&3-YzD>6zEM+E4ve+g((Fdm7Ur)e;u<7XkleI@I(3%|j#c1Cc~LwD5k!Yf*SjCaH-Gaq^)C<}l}lWk>DY6rX++!~`@Qf4KJIOh*DpTl$5jB^QX2GV?miwNoP=psjP5(b)us%^h4z_;tMu3QSR>M08cT!qh`fSMuklzI#IF$Z>Zbz91<9ynLEkw$NMFxJcT1;f_rycK5Dag&?qMC()@bMN7g=*G7_SfESoWWirV%W8fSuOlZvYz(t6nSBa~~@+-l57^vi4?HRc^F;8o{kvl5-vyHq2yehURy>@t10bdbjPSI5W`yMC{g~o}U4X-Q#1fG;YEU*CPKO*>H#%5nHKvP-Zlb%po0w({-n1F0RGJXph%R2YzL<ty(;MA+XxSA{+y;&EC;Q~M)_jg`xW!>SptTj^{au*o=j{~S#*K1pX_5svqA!QT`0#RA%;Sp&Te2mTtbk}5Z0njAlsE&17D2fU|S`B0`;OzEpH=&Ds>`QsAE0-Wm)|-}^E6~s~h-PJEe*%_HMI-aLY}U1av}CF#8{}X>6(Cl@IZBs(j5jsg9D>*vrj1WJf4;3uIC6?1z0)!z-udn{p2kzj4q&xcdQQVFw#gQlfe2GZ{S$DhiaV^nQ0Q0}LBil-U#@>H{s(*kg61Dwx2swTvq0okku-o^$cRHm-LUThC;5<hRJiO){9asgq;FYIPD*P1eQx5rY^Q_X@m@87yF#5Bs`X2M8QVLI=*ql4mN{z@Ghc>tbK|af58y?$G^@u?q%X<}U=QxnuA@j$awAD2i2YM$HtEwk>C?tXjV>DE3Q32P-a~}M*Il1sZJ)n?JLu8Tix31FBkg5j22Tn>DZw;LMCFE2dB`P2OaEN=kfI_$#F!;J2Wi=DodWN0#B6-Xgp4UmW?HHn#x@16mBwSe1ennt_z^)svY=JUY<U(#(t$C2N|Fkoo%1WF-e4edN!_qKMowJ3ajj&O#vA~kgsbFnOGf;5vtCL^9itPU_c9mK$e|OAK?s|%m~kQ+p<1<dt5JPGg6{y+j#RofM)zTq0>M;wTj>B&q4MP->wy){WnpBySi4dr$gO)KtpZiG#a&`*CAWx4Qgdiq&Lm@=%shpn3j}x&DwB~G9#gG$Z181EI2tX~mx*oVE-dSr60UG|Wi&k$W}tFFnW0sZTq8o-bjS)?Y7~zFkg>bSm0`ktB`(pwWzzpnP6#XAyt9rEB7L0T6v#+&2a_kZ`7XNpJ+1n)_Xtg15z6%-XPlG$#r_@~G@WFzMPZGi&=RaiyF$FKE-Pl)%qG9i4RGS26DfUt4<ty{R+&uKg(VjhW|2F1AE$<)FLgA9)DYn%jv#-gPu1ZT0`Ee(jt^t_@=9-G0=kCR#VWF%qxUIqLGfyv5+M;Xh(Adj&EVWGs#+f%L|Xu-Qa^^#DVC95E7b)>2FwLLoYjS{=q~Rc=?m$*r4Nt@YKghdIMJfGw^KUNEgoY{|GF5&^0f7s@^hAEPy(9@dl1lv;*pE>v0^o7uHC-~->#I67&lmHe_DA)LH0Ckyr4QFYj}ATfI62L(Gp=>=)#=#Nbc0rT7X_avkvQ@dRH3f))YbxT*QwQTPkHRG1iYeQt^P(5=G9`QqCPOgap#=2mmLw76cpxXg21hrJ>5$m=h;@P=&^s=LV}d&Ld+X$r3Cyov)C!bx#w6G997)H*aV~ktxl~*NThb4k~jKg2xV}M`yP@L=Mu!!{yMN4&$q<tAT`RFCR>6xYQ%YU)mk!Z~8;l$GN|IS1HN!yHw;MA>-7Gzbh0)W~cie4q0DOV%r%}U%?D*G>g|`Loruyid}^n(2V03hp>KH;_`|)`GtvC1TeuPCU)ov-1h(G<D0jye}46JxTd`7&QfAAUW8<vywI$H6S!Ilia0pk9$MXrUf95B%RB)^-mZBH*qX_w6O#@A*=hE>K9QFvLepEQU`|N_>|HbNSt_DQa!tU<+N(Atwn{%-ph+~1lQNYJGkF4%-M3Z;vN@x7d3@7(n51Np49Zoq19yhk0q%>MxDShS%9_7}3Q%-W&J4E`*cI(I9{Qw&e_8rkiuc$G*{~;`Valp|(~@Tf_N<iIq~2AbAB?PER9L%SXU;516X3EX?XK`O$4H$tQ-}D%B+;bad|*JcapeWSp*NpaLSLu{b;YTuYCU_a+mBs2uVm@<1(1OWqVTnM$TbF6Agz8rxM@uJ0<ao+<+?bPUqkW7cY+NCda1+*Ga-#dc3T>6yIhzznT~7xF!{q|49fd&3Lo9inGX*ScU3vBV^hw^W=PhLA5LF}j~d*B1VB2ksg_>wfsJ$b?7+~@N_X5AY)D5`<zy9abQR`%mUR?+S>V8wOC3|lhiW-l^4BvYt1wf{W^iqbU6ue)<GAq%5n~Yu((&{(uKNCxu2|+bfO}LnO@JlX3f~cL#AasbcovQDo5GJO63xTcwS`6lQ*fe~0h4~IztHr|TFYt0Rf9@pV1Y4Vn}*z~0)IMFWvWTjvcl~u`yO^F#g`VqH<p28Si{22c~dj`#hN3PhGdvX2UTP2FqW>^6w1aiteb74(}Dzb?qn9$&D<`zF|whveRybq&tJoy2f}Z2-sP#|bYb0wskzlQ+Q?Xl<O4PqG<`Vw0<#p=hGRN)WIjB7|M=l4eED+iKip3&-0j<^ABd|U;?D;pOZXrq|CmNDkpvnW-?_Ir?)e)dJRi8fgCS-r_x~8*tE(b$Iv(rt7M@3EjtwIC0U2^5>hSkA<iHt-BAWo`tPk)EVfueJ($kRS{*O_<JiE@oBT}H60fEyGjF;(*|L<_-^kyJ0n#In8X?STq=+mE$jd`}}QD;f0^Z#%^Km9MMkG&l"

_ACTIONS = json.loads(zlib.decompress(base64.b85decode(_ROUTE_B85)).decode("utf-8"))


_TAPES_B85 = "c-ri}U2kMpmL>LI>X{E>1Q|*CElY|~2_uPulyYF)NE90I7zT{-L)&iy|97X7jEH;hUVE*z_c@VS)heKYVpGhBbI&~=`(u6l&%f;c^1uAs|NP7U@$difKmPlFeERV(zr6qLx4(S6`^*3N@BjDz{{MXX#it+t$G`u_|MlPh-%mgP+h6|r`+xiUFTcKg_xraW{&M%1)8CHoKmG6h{^MQppZ4GU@t=M>{`lkScOU=1yXANO{POFEzvW-L{^#V|9{>0+fBWIr<6qn#{`i>pKmYL4`#-+m+n3W{?snnVzy0la{N<1Tuo?AlFTbxx{b}-k`1Zg4{>$4({qaF>vw3~Q<xlIsUOw~Yn=XI&I+WE{E<TQZ*I$4C;m7a({^?IX{Qk$IJ74xXsjDyBe2RR)AK!m_G@dWK|II(e-*Y<t_Tlpn-@X@*^!AtTtX)2MJMVEX{B}Hk_vyd?bo}w<XRt)J^TkK->6w52aQU?4H=DPkhIGFj(s^RRQUc$09@^>shvTo?pFU3$nfCwk$4FM+aQ(;EPd-n!wN|Z1d|eN#@4dXye6Fv5v!0>yOOLC~n%MY9uk+V=!>bQ6=l}ZO;(l6v@A(`K&;9lRi|;!hkznG_r^|8#VL^G{8|FK{?l{fc?^n~jFHAFg-*LJ(e?4Q~!Fy)&{`%MDFW!a<x0(2z{#r8MdZV$cFg_rdSa5;da6-uoeH(!K+QNihKiip5a3u{*==Q5hA51=O^Fu2ZT2FEoVd^*sTz}v->KkS|Q249HjeQ-~+kZ1YCEmZ6fBW{IoDX^V@yFx0AO8Mdj=z5R;m05Tx9t&k`6T#<m4Fw-@yTbNBZJMa;l6uIS{8r$X}_mw(srdB-*4aW^(x&4s!oQMMS<Du@+VEc8a%Rd)|_`^OfJ%M)Of)Bd%{fi&Xw!O+-8_y{|=4!a?-r6t;wUko(>~tb+YdU);amE_xUPo+%7}!X7WuJ-|)YNQorr*9#lmt9PYB@B=1{VPtj{EUcD^QW*1i$EUJ5%eV@GaQ6Y$Zo?I7Xf;VaB@bsbzi5#Cjn{NR@X*NNaI5t{qxsr5#a5hInMmkve@TlAihI{_NzrFwUf9=&X$Shx0K_~gLru#DNfi%{B4~z1Ulg!E(d2o4ypm%i#<iS+_zQIlLfEy2&>_8O>);$J(v^ACqJ%d60P);lRKu`sLTNK87A`=kDDFYF*J-$#yq7a(w%cTezi?Ak%^;4}AkVYfoMh@-3LiNA;UBz>4*7u+?QM_QXA9}9=92u3HH_mw+@O3U$mrU=HRPQ2W=c*Qs?z&Ci`eWri#b?C#Y`Iz+uf1jG3P0AiD{Ec_tbup^iA;6xxD5gRW;($QF*hzj&t@%|LdeJ$sJ;Zf&xTdQRv@(Zzlt3kFe2J#5z%;HiSnk-^NV<VTTFs?dQvy=H^$}b8W9AG!mgj2;#cJ7+wbN)xu6kAzO8ZXgQ(5;qD~l>VO7du-Q!oNIE}`3#dzz+VOA@;y6j%7iXls6agOumO)t9Iw9)34N%EMrS9AiOx2<E8Vh~USX~b3K%jGiXAQa(I)#QLSMj~0;q!XZ^Yn*n>+*S-pJ}z&R_SCw^1SkfORRSL5ZtnV7y-Cz%rAx^PA>tlPRtUgn4Ky=J;Szk2QRi`*uk7>Of!C|>g{L58%J^{uvroR~yI)^^sYWIs1$gY2vv?tNtWVzkdbw@JA~5}WHo@Oc^^>n(@lnK)JB+^BAf}rgKybR8KMp=pa`sHB8V+^uF8?@A(RiGifu5|}jZ88sj|>NWm!l}oM61GI%ZxRm_4?3!IVIbFaex2z;n(-4zaD@6^}m6&jgkZPePa&>3KXITSAdGeis$0#y>LE`_;Q=%HRJl(>vdPJp+ArDm+!a|rnpb!ewEd71uuR|oh1kAE*C*Ba$(i&X3;WRq5c{7wlD`9+^{~`fY~L_Glt=7^|d{E-5R!8CDK)Ui!f4P*Lw<QPNJCY5U%eXc1|RIdNabyHEAHPOIz&n!D*%F4#ooLT&V5D<<3asp}QtzJ?_mIA%I7Z|4lvTHGF+}`Sd>rBMv_oq~HDl9>9Vgg#&_ZeoqFKCq5VU>8HcvJH=4F{%d-*#wWf`eex(O<hgu6(mCir;fv1@S{0z@0|Ezv2PtCqo!Bu#+QBGenht2TARXV$y|}JLf}|>yW1n0C#Lk5{Awtrs#gZfVmcNSgSfD|NF@WRA0eUbVbV>)g^HY{MP;fhJ;rT|O64|Hni^0aDoeIe~)kGOMc)A1C;fLPo=DahLfjbM&!E!<#L)zdLf7QoxHf80cQ8gM}g9ZQ+W4h}FtUY;4d-q5Z>nwRw43R^&;v$x;rEHW7OjAxD$g?dFK7aJzB{(4vf~2$GhAtQH-O<kDmwI=2)8#2*0e-NX4?k$6hFMZ}_b!o7S;o#Lx#e>hzRGe<2$EHk4zX!Wr&#Qy+yDN}g}RPp-bxkeSTkOnAV+@7+WDL=-r;cd$`1|^i24^SfurQs_@-ppx|@N;;8G^UBl(vH4o@aFW;#~?iB2_b5nL8mym#{3CSEe)C}4AP?TBp>mur@lLhbC#)VM#yE(CkSU~u~NZ;%oTZ0dO&`8>%`lHQ}}OQ{%?y2PvTzcWX4N4=ichzXVw#tWtHT}fSrhvwV!c9Xmp84xVJKqI<tLBAh(-;N>C2vW|b%D#J>ji|@yJ|GzWSOd6_y5<;dU(}}bir~|N-&yEBU06r`OE%v_S_-Tl27bkF;zD8!)B?Q(D%?D|_=@=o%88V<G76#b&2pz95+5iFie!qnz=km=tNfK+Uf@4o_DEipZDJ;Pb$2;tFrjhAN~5?$J?N{iEyuU}^rs(w{I72fD-BY~VeGFTbH7VF9S4*iUsO?RiA3xJ#ugu_9tQ=~G}*ZRV<eww^++g~PDRqHyc|1b*GJm!)lNYiUBz+xaKt#P#mQD^ElglNMX(z-0H7ItyuB{*#C(!<7PktkybeABCIZcAFjX<@)~Ro)B~^#Q`;fZ$6yTT;LaB7Dq^yNceNQ^Lzky9oh79B>XlS_Vb{!G`RH<3omI*u46nDe2ft_O=@f>-WTC)o1^Q*v{NjU+icr|OuM@9mEs~G=x`OmL!U>Xbn#PKGm@s3IlXX`@8jTFDg_M7n^hlP>=Cyl5_X^QRcV-pXGn`7yn$j0Q4K<Y}vAg%D-7P=Jugs>OGEb*b%-R@TDC+N;-*k;NbVQ(ww;jF=*Nw!jLd&G@rjAh4gtJ^N6r}8-((%MuN5I)9CJ02?<D<l*ZAh}khT1o<#r&D7yO2WpNqo`CcR{o0dnKK%YZ{o1_5=U(|;B9lPM017q6MdYjSqrEf03bVEBZ(ilY9(KmuOIPbpe2~ll3UfPE;rVE1rT}BZ}%jp%1bW213GgWJEesdeb?B6O|!0v@WOT@=Pz_Hy%@0a48zM&-4<m*rh$qa4HJ<XLX7R@l?!GCpZDy}uYh&ytHeV`%HtzWj!hDQXUT})3Pr8Ts%rr-3;9fLZ=8q-YNT%7@H4xbtXf3LGd_Y^<)fFybGgM?EF_nX$1=*Ap?uw1o-a-EF;848rH!fd!+Gt|2I`djz%~%S?S=E;_b)HM9c43ZUwDe5b}LP29~<)VP~Hz1Hh!5W0%wn3^kcX>cL1aol>)e4=Y2qN2~%Df|A5~gk^)H>q<t!?>Mvw}iw|_5OQFU`_>)N&<Ve7#+X&9cXFD1Y6!2=2FIWN2kt!&T3R6*HAw!rmz1hYc5HKC%9~S=rZ>$G?E<a}OO4m<L$X#K;bb`=7pdSKM!%dj`*?aF{Vc)xvf^v^^V(z*eG}xm2$-Q%)CwuJK?{^hw1xjkss43`~@!q%d(_6}q)*a!2v0j4~`A{|nJ>r|rPa~gog=BI%>beJ!oO`cy$Zub^5;!u3k5Hz!`7>_zM>8|!8W)?P^L3g7l>r7%X1Lt7I9a@cH_P6tfN<ngJyeN^3zQSz2R0sIE1xve&v_H+!D2LTu0TO>mR}FR%aAt<j#^uR3W|CHmVUer^|=k_kFWatoYzy2wVokI6VT+SdFAWOO+dbbTq8E~5?*N(n+<ihY>v2@!re4W+zr#ieKm@ixcOnidvI)ZseV`ZZ=e_YzAS8EdGI<v)X0poa1>5>5w77-^?pB8DPmM4RKa6ihOSf36@HCnf!@kT65UWy6`>$#(4`5#VWR3)F|TcacQ*s28hg;ogAZK1S|e<qQz;}JDhG^|kYSW!L{I_Odrh8@8zrFGf;P5PX(sCAG-tt%<<h%-aOG7mGoG_iBX*eu@fE|zyV@~_IXlLb@#Ey#M81we*=>a)e~~dOEWhAM@j9}nT)>FmjnD)@o`y1ZD3o9xTKcw|#vK54a|MN`w$eh*MGEG&-kBHt`p)#6#~M?8RJ#GwAwdQ#3Fi)B@#K?0?(Lb~hp_Cb@=jRPjc*P{Y*VMa+)sURF%G-(_Y7%d^;sPZV2}F)7O25I0Oo20h$R(k)$MbP`5NYlyvg_;UsHrHYq7CwGWohSnLE|pDX9?6T<X*1PtsHfAJ?g~W5@Dx6#rzQ=+r_Husb0?XA<aQ8bPI(^Jg&5<uTO+wjQX@Lgh5jMm7Vo3dW`!Jqa2pqjz5cW&|-F4EUjuIp_~5Q?S%EVoKmt5x3&y1-5LA4>6#Fs#;X0A)*x&Vi<Ip{J&&3Nz#A0&<ZN~fX7LoQbkMx6w?$a(I2qs!(xm7$p@&y^$gMtO52Lqm(v`-3wu$?;FVZ{H#fapOzbegmLP6~P4u1DS|{|3qKz)2>D##$t+UIx0L{FtYko}(rKD1cYdFczlX>B$8Zbz>S&*EnQk4=90PKs02pCz*p&Cqzz34IsWPyowll2A~o}Lt#(jT8OcH2KwC7P7;GL0t&NO%TOo=Q%%Q~<%X8^0rtG52q;?FoCyv38J|k2GY_CEdf{5qVR-A-xZJOwvQ0je8mzp@USIn=>A6l_~;_kJxX{_XREu!TxkfUm$ZFWv~dwmqG1@Y_t#McDN$NQBeju-$wRZixDaOR}c)cu5mL;Wt0Sj%M*vHL?96jK!Cagb75=j6?yGoyXe!}*Vv|&Wwx5eb)-=s9Fw^VQXwv|iKDV$5UhPboADG5T0#H;ke%HVs|%9o>!1#0WOBQ8%@ON;tM)zL1hf~B`6-vj=rygWYO}p4yZgqIkv3<}1r0P6067qy(jk48ATaMHtsJ{Cu{m!hsTup8OWDu#s43MYSU(B52(-#%Os%7ta*J1ZEWT-7$YYQ&#^~gY2R<_*Wn_!K{u3xZQ63y-Q<e6C!=<Oa9AEX_6Z{|SSdO@B?JJ4q^UZscak+!@Ii-^BL~jKCJtPhP8%M40EaDVgbnJPk2nkXBIQJoFn_@37N+m6SVnC<Z1upI1TsZdxZ=!;OrwQLLm{{cDDp+$Nosem<3|ATcBZ|m?!WkjvD64AIJ?W~~XOS=8dcZLWE3kLSQ|#L+6pR!CY89~Ju1hhllyz*`AS=B{X>5|k*iG-CehL8e%>&Kd9SRZeZKx@!C<`fB4~z?s&{VtD96>Kf#vP=e4XTy$0Q7`70Vu&l5nEbuhLIw_L@%@D?FG}Oa%5-N&d6pW({209Xo*RRfm$J}-^;~TlmJZMFI#))Pm4}-CS279@c6b1!-nC!M#Pqy@D>n>Dm!acVdS#5wCa;_oL%33W~i8+n%KV6uYJhHHXlJ-|3`&{^+6@9$M3&?3nx+g@afB;Y6)5|!}}%SI?)|I$G3L{%|f2rKD6ZTa>2MY{WwVQd5uO(tA##=t0}}0m`ohl;aw}EqmJv7fexiTZ#fF$@e~u^s8m6#YvG_9h;M8^;V4j{T$QL&wXZNI56qfa1#iE@n~Pnb_pS#HtI`$J4jC&klX#gEYa;YTt|YaN-YRAgg&=|1w4<OceuWRxKDx0%T*~XY0H%*)v;#lAwWXo<9oyUdm4jSE)Ox)5nXFMl3PToM@tv@$&EiQ(d35*C@2P`?jq+o7Be?_kBxN&sBHO8Qj{*XAv}v1)*F%F35>InqvE;iSz6blolG|y79dz@uq+M#8_2_-JD9n0#Tz_wI)Ck+o=}qnRLjZgpdly~E2}eVf%Lp(y5(w&6p`0GHsw*#>C!{>aBfX_&z>^v6`6s>mld0ivciF+onwJK4H*aEdnX&<xukVMB@@+vh^t%76vcszeb+Nus!-%q5kL9^=R<7BFllPadOpEC2RZIk1s{u;m+NK-;V0ZNj11x}bK#d>VJOy7HBBxi4-I&Y)Q|bl74k=4j)?WA(_;g*{-%z1NZ2LvTqQ#cKM}q$^6;2rMyO9)AxvG;{4T10$^$s0D$~qXH_0z!I3xt9wLTC&m7@=z42#QMFxon+H2wG2)gpR{htB35!5j4YC-fYBc*FI{%GSf++YZ@yK4qB9s+>?u-_#%FOD7cUsw$-G)$CwgXlbQXSwfx4Rg#Q8quar<+M2iF1Ef?A1*o%5qO!SC;g7pL-M_cwW-=6AFVm-2i9xdvF&fXANi@?akr&|Xo?3m{RCMKi8b|JUG6}ZvuAO?&YJ()LJu=XRlZY2iw0?=9Of+^0WLv}dV*>gn0j2y7Q&#3~oNXvW20T9MCaK$vLL4o0;{4f3y1kPCbAW{t0-~x+Y@aTAS-mR-shfrjpZdZMq07uDfCj%tfwK3HDa!D+!@MEy(ACru`GdR}HfM*>0yVNRpl0X*Yg*p=8z0_?Rt-LE$`@j{~=_30bv|iyS=8+D2GV7mcN6;ArcbMri&ZKpr=asLTs9}RB5RU~|K{3jJe#_+k8yw~BYo=$+qGg+#-2u!+RrpNCFirg=jEg9!!8=KXwWRRD$c{T&>t?cP%u~6$(3L({223$oDuVIr%q8_?b^8k?#oc6A_GAi}&pWM5(Pcu8(iwwJBLsX?W?4w=J6N*YZQBQyj8led>@ieem!bp0MYAaZywqB#Xw#8;R9fnwI`J_=R-VTG-RIVBNSz>BBBdo@uEd+x;f!|E_CALd0z+mG7nxY&)-00U@A{T2afYKG6>&wAqN_^04%9JBut)rl5(RVqC)X-{7~Yl@Qb1~a)e=VBL?BCFHyAR1Zj+VZyT+L<kNa54c$xthu?*Z<yE1E+Nt5yhX6C-~Vrd{kAfCA55Pm9MM3gZC!cJDj1<9KplECdll%%gM1?E){7jD&`riqU!+2)`vID&=u71N4UQ7Ebbt)Svre)_|@p*+$n`iybdN8!y<LyKWuM#;ct4pt(`gV+@!Y1Tw7(>6J)SruaZ(|qMKUV&h?RPv<a=&L4jg>FDOfeA;R74VrPO;S^)ieyKftoL*^QUcyw)doB=w)$CP>k=!ccesINK`koR`_I_N2F*s4gk8QzbLX<#L>K~rnq;g}6tmbvQmJz*u9|)d3aQ6pR{PM0BkB?tiUA=iG3|BAYE$$06y|ael#}sLBV0K4CJ<Yv$+4<wgXZWNyQZI2L++H&ojO97(LQgbu*1k_#l<=j$(gg0(v~PgKN+C9nW~c8xc#fvPNZppfop*IKko{VxFtxEaMh0Ub(+~6aDGt?vJCMJOG*i9_O;UENW=*N1{2;xqIc+pIf|hrmQS2pn{-djfkzalRg7wO=~xaj%;;f^WpUrYtfwHhKi08eOlGN7kv>yX%7URfWF`h~r&?pSDM|-6k^ZtmY)Y!RfK=sBsThAQizHf65uu-Xf`nq%WvBtmj92bKmvWpzWXjeco^Ku=A`#ym0i;WoJUj0y_KPIANc4-TAm7n2(jgnGDau<Y_L6MB0CCRB+iRt7$Hj29eU3uaL1<>Duc3w%SZ?Bw4DM<oCd_q-fjrl80<{i~=Z^udEmXN0nm~-_K}ybY70SX>AJxP*G!UaRoD~@nZ%BM0FWCT<YM#hO_b0b-@Km6NNHkRhPeA;9&{rQcuxB2Fro=|O02&f7C%eDDd3H}->tH&0;5-gyM@WS&ckVAqQQ(l20OnvPa=eRFEJ|g&@6>!JIcJ)JKQy5gd)-=qcwU20O~rX=W46%{RM=nGPnB3tfTcW2u~8V~CL&g%;lc5pEPdy+zl;P6j?ql5ITtY8r_oy{y>4dt%*30|uQ2FLI#W|(c>#fu(qR-{ei{QeSv~D)IuFxh)~hcS90YKg<Y*@@A!5UY+O-9{4C*tMW!~BIbD*8ZQqPer1lWa~<0Qg}<P2s{FBzh}U*N+(RhX#R0wNmeewvkSRRaKE5%n{8i4;~aD0u$W&FN+qrcddmNV9i4VPqFvL9%mM=GC4vNp;57t<Z}D_-%Rc6#)^T%EALc3k20iLUeV~YATjPwAZ>Eq#RkG&Ns3Hz1cS;9C#bZ=xDL}ajw8h67;7<V%ZS`^{FUzs0F?&;~ZMhwQhc3l2Zy*=vft*KcozNug?32fScKUIkpOS(coeY23(;kxsga~JPkRM#uJR*JM`@AWi~N!5Y+5k2SZ?wOQTXY9fZ~@PE6m+zEF~>h-x$$?_MfP`@wZtjV`GiPB?QM7?PNGzl~-sDCFvQTFACS{m6g`YT2i|2GiS>@Hk1un<oO+9naeGR%>5_K^+u9r}Dt@224GmW8tpDK~NY=jvjKDo@On74|ze^9WAKQL<a^RNPr8(Ay!7$`9;!B9YTHpUWEnYA}>GwL3}{E#?INah9VU7lNmOWFDsJZb?zq#n$FGEDo6gQ=o@5g*0|(*>b$J1LeyF7PtbC$b%9^3WET`Dr%KKUw#Gp_?&hFb{`8-pOW&ow7^`Q&LfnYN9$LUX-d@S5noiXNfeghbiCVHco1FaJr0@;aPE_NB$r+zm>QK?;c`KgC9bEulB}YOgG{St%h800J;pwg6FIBS?3vIENQ~(p7vGAOWupm^VdKYRkj|1=)u5n-+)4J3V!BSx*2+y;Y-YPVHBS>2E2~AH$KBiO%$>gS#!Zz0HD<&V{pO=`rBr>x|z@p<{nWxI-Ap^vY@+zJ}ge)$Ch~c!YB{U!MdxYR;+0}7o@0Flk5-`DZHu9DthqC8~A?07GrJon&nmJZn-b{CssoYJgd6f2qFF(Uu-KIK9nF+-6g<g$PRT>=R6BAh={e1y+gW%n)CtWRP07s5p1;WSlE7C!tE_a3~&{68g3IyHLrm>XKPYn|@Sj3R`jWnOq+URl`_kEm&z<wMJ_uNi<*;1~iF(-vX%eg*h)Y;iHNS27fFKBm?Q-z74H&v^o%ogI}=6->mw~9c26lgKF)VPPxyfb^h>_{%{E)CtSY5R8cGfDxPMs>XV;$A6A2-H=}d`R+TzHUDwH=aV3K&Xfm>jo!7s-InK9OU76eo<lzgS~M<BXX0hDre-MmJ~CXh&eaSP#3wOM>q-MK{`7i-T|mjij`>!Qk>j*vK8s1E3wCv-wh<}ERGcTrBh8x!%@_>k^08Wisx<HY;iXl6ko;FeEzEfe94FX-!&;tjyIcn7k-k<7P%g3C(Nb%iu8P$$_Zi64K>G<qTgQ4U=v;^C1NQ^O<U-ah$T$@l6RIqM7jid7x*E`=@=xv)@58qWZi^?G)H5qWx7<_t@d5T;j!GHE%RWq{IQm_=Ft6yl@BHCm~FZUZ;HQv)L{z0c`Cp>s`f2iqS-lU<aPxjZGJMY6F*xZmx_who*(PxJ4SDvSw)7f=l{i9%6!F6_6%qT#)I2M4MKpVjAeEXKZ61cEnz6oLrt1hEYePO;x!+?z3vAPK8)#uK^;N$rUV1Pj8W^79ueyBZlGiVa3Gv>1Eey;B>5sKJAjnMf5MCk91H|w4rj6+r@Wajq+nChaZUSxR8Q_4aU>9N8O4$oN0EuAX9M*$Flt6BJo;SJ!|}@&AZT;cGm=5oEvJ1H;w~^XAp|It^~`Snzim4r{?JTYd0E54>2n`r@<T0Ub?oIS|GN@~)|wOSgngU%r+$iC8%w6`0OTfpt7eHXq1edWsknAX#PhOs>@rZ9C^_?-wVznKdW~8n#WohC8E*OjpFZ{17j%xCcjwz5$euel5mRdvCcBmv?ryUW(+3h6*Ba>d<Vr{gSSZV4-h%y(ITLkCS+Adj1%MZ!g)=e{E@K5aYT;+B=7AC&>OLhYAfr5j1)|TB>I0BF6l0>+d%B}&zuD6>!YEPQhgznfF@Wy@kHNFM4?z3p&el|yI4XaXN=)D#Zhuvh4sU=yCj2x{D>d4rehDDQE>Dew-3cs^RGdzp%tzxzkX-@aEHZF%Bj%nWyAGOTr|ERCdCx#>yfT?RdeK&du(=DmMwxBxh<*q@uC8{`BIxAv=$0-LXssF875q0ZY&P0Po1HrPI}PK!&Vw$mULHvokWpE6BBK}bRa=s5Jiqo`t-UJ2lgYw=3o8o6L}@2sFXY&RX+A}0(k_ApAN4FZZF_SPe3ydgQZS)F7N>)xeL}MKnF&ZEV(w02ti(kb4REE23uoQ|O{ce53=5g#a%pqnx%dyXJ?>+T7Ap$R%AX5l<gdqT?>31z5|#iWMTo`U#f21yww=9K8_nhtG0Tl?4}!<Ah9BHtn)RiE#R-*(rT<aChIixDNl6Z4JWB}-^lFXBSFw5=L?oPOvvkXeqU)$m0`NF0BxMoEV**2Zmn`nRU;0=cr>3~@vUIVv)*)pLb8AoO9ekl$$2L{e6^_TrP>{UZqLi*IHH-&_2_Yv}A~O1JYRQ9v4Ngw&;B<7Xu;HA@%$*L7Sj`~_8^>w*oYLx;YzOq*1Gr0vX8?>69i2H*cT{D0s*pD?Ng6UPBTMgoR0UWeSS%pGND^tfOLQ~@I?dEVs_DQ1Pz}deqL|e~055&>123C8k=Tcr02_$=PkF>(cbe&swt&_rua8%I|JJ$Q2)ry=g9WPA3xLTwfda$gHZWylTTz}=Tsf9GJ1p4W!qvMeuvflgin=1FC>d*($~yD{&6I}naGyO#eG|rbLFKoKFUP_lPn!AMb7pdH=id}WhUu&pw5DhY0@O9#Rj(owo`Z1t@*|T)?~x+tgz##PncAZusoy}*@CZeUpgI{jJ;%haAm}|g^c?C9`}g21YVn_DmIuaEFI=?5Tt10!>;dv&==LkqW-s4Pl_Z%G(W=1mgo_T#y2LKZR%Jw$`}J-x3lqdNfxEmwa77=-!Fxgc5z59T3{c6<t_uDnzU7i@N_p)Vr@eB8T5Jj{#6m#)O_EWDjD4zFcT5Crd60@>25aHZp-q&m5m8jK0N*le+=_VY>qq(m;;!U7(tj-Bf*BN5_!~R!aSSdg;GR8}2Ha{MHUa!q2I4NYPYZhxKvv?Bi`9doAudxWpM=pWk-y>wEA3B<R}eb?VdDke25DO4`J8kvF`~x6w$LI*_JGM;(|5d0PI+JTpL$ms$9NPv23*UGSjzP99wxttW^@+GIH^N`S4&Y{-0lSspZtzcG)fR<C;%fdFRhMi!xdjUCgb6}XPxpG?~$Qwr11o0PZjWHPk^GKWmjJR@*(+4qr7%9Xw)Ej0<4bngwR;aVsk9t-}CdkI5E%5skt1+-+c4U06*1Z=4j;%%Tr{vLjM?dcu(tJvS-}pyN8Mq$yf0qA&uZPi$4^6VND4y^e*m0fn<l?!wzYC4^72Z6DK|@<e)NSTAafAX=(b!#}gDJ>7kg=g40=`10MVT_4gls{O<4HzPw#io}I1Kd;s=E`8;_YSffthQq!rmQCRaI3)W1`B|~Qd3OZQJ6mT>{0XP6%08mDo|5gPVxcpOk3l+jCN!vIy`<*4LK*DAKGi$Hf6vrv^a8XU796t)sHNxaok?g6pI#A3Rv&-{0U8hMZ#K=xtg;91gvJP-x)Z|rI^HMsS4hrtjMY##wF2$}GxAA@^g{e!gU#XR1E3v{S@d8t3XH0#bjM}r(y^`FQ!gDYLf?+Flzf)SAh`32bA=;0^*BpatQYH$?g^?Upd-x!LX7kEzjbS#Q+O|)6g1W#@)CJyrtNR?MGQVQ>`T~`KRYl?R)1lNDT!GZ%+3kn#l9Rf<8o6m#e3hR&?&q%r8wxz7(t7hB=WZ*;Pyr@Gb)f|XVDVyu+v<`Rv-pR}9F+Ipx_tDsea`3SLsdQLJd~&$KpyV$$MB=<O-M>b`0=l6s-@EUrt5LId12^ek@Sv*7}8PPxJ1SK?UX%HbmG~{F-O9H=PsaP$_}oy2t*ZmEE(cWRjlytSQOz#8>bBWUxTvoo)N<p2(a<`e4ar$5O=>oJb;^34o#F#a9n;O`H79y&>b$?^Ebu#RBxI$v}+5EwyNNZVj)fXNBxDS->kKq?zr|0mon7hg&i#NI1BvK%VjJl(#tVy7CC&RwBj_O;xVT{V_A})@6v}_8X(pjac_~0Bi&|=-NdJYsTQksvrThZe!vCHln1*{T25R~Exeky0r>beoOz)7ZH~LVJUGz`eWc-6c)Y^YoR?|QmW1}!D9tzK0#}s)LskT4Z0khk!^=<aKfHuLUas`#r)9AE)A7fbpGm49`p<8btUS-E=f|{jiDb9f{BE<&@s!w@;qAoz6HGDF8UNS(#`zV%>3FQmJ9pciIS+``56F}oU59_RDF>ndW+rf*vp&I_3e%r%rq?aW*MGc3-R2Xv6uk)_krt|1A#nWz!(}@2{}s-h-Wv$83a6g9X)kRjef`_9IWMjH#W(+Xp7Ybk?LU1Id)f%mzSacK->{G6!gD1S3}~+d0eVB{-&R*(`r~8X|NO&G??2Du%V{Ahclq^ie>)z3@rs@o(Apm#l{7~I#O?E6JG$GiLrJQH^t)bBW1s%y!|w_SMr5ZppCTXde4B~q!&KwzKNVf(hM^JH9S-=+w|P(L3U4QESR&i`;v+c2i(fx2`3(`fMnk&K?oF_iz_&5Xjx72B?I+N6j}bgstJWhDkR_Sx5QBAJdM?OECpP|(FvB8mc=bW%{M)*V1@{QlM^%<7_3zCgzGRv?+b>S@zA(+~edkiBZ+|_-{4Bob0m4}7aFSz&Cr-Qp=Oy#4H(Cu84JI}fuD{8Ik{7BdpsCe#I-!6dqu=bb31wuIkr<uC)RQGV3KWVEKb7K{ibzN4#_niQ5{--vgL%XrLkJl70k1DS0Z?8Q)7SevP142v+yceP(6T5nn_d2-1GX?^qsHVSJx7fP%)ckhWba(zCf?)2%;kA{<0S^@6GqE)r~FSTDmo60c!;u`-u{E1GG{CjJ@cm=O7*t?qhni;|DGhu#p)>?QDc^98(z9)^(gjz9TjW(c@6n#kcs(n0c?7ED)a7ac0e~EOdK1nwOk7hXvNta4H@ZRJE%TJ9qG$<ky%DAG<Nc3O*a5zl^?)<4@{9kZ^jrS4=!&+;&`xvsgfYy18zLnzOw5c13%gt%Y>f6mQY0D13?vB>#VJN1LinoAVRjs7ph1ULX-UjHPIF-z897d7YGWyHv*JO^}qUE#dB@e_i#^z3X0T!4Ti~8P1eE^7U~!MJL1%aw|U8**`}B=LPoh-O8~wtk;Y~Nk2?y~{gnz1u%>8hKQ2MfW-XaQ$jBF{z68C`hE>B>Ahh?timUvAh-jZhMB{;_C-q;gj)r&~F!~8#hl&=Fjj;h@mm&xjg+-I&0K1T%Z@(Krn@yTrgV#QY+KeyigmD>Gr5x5heuawDXlz%Ew{9F}wW2HLP@%PeOCBb3>Lg4Ec(_bLP4pT?C#D|XsX2Lc#p%%jBnGAN!3_i27>W2M6&0o`5rOEmVo36li*C+1CO|QOtP=1bcXQVdRSl6#$x?|unr`&~pEc0TB!x@xMMj;+X}+@0a|d3p!WW)`lquuK4a`3Io{WN0OaUJI<t$zZ9qW^Kzy7`@F=9tx`t?A69MVr-xao>Ga);43sa9wyydk2?@R5AW(N5KHsC#!xY&fUHsTt_0sU^<^_(y}jC?8rFEK?n@GUJLEij)UL+kbI?F9}nQtV2PLu=8L-Buh^|gNnt9=i=$Ta6XRsa+~Be<NDd_byqipN$VX~!W8$3+^@1)u0n9XU1!OGy30k-i(Fja#==|9R;Yi*MRkZygB#W-8!)@%dB!k&t-iLP*WFYV&Goa(H1X|rV6gTpX~Ap!^k(Fl>!0Fi$t?!-<$;`fj0K7k#IAvz5ph|II_^#4qYacwuEEr()bg5wdyo?5%5sBh+`f@*ne+=xfG#Z5Plw2Nim8f4`iulo>G;dgC&~xqoK|-Riq8;Q7NGY-5^fs|?SzUE!OjMAiK76k7G&SM=A983>Dy{kj%hLpMfVn=Xw@Rg5qQgA#fhQRP$$leL!*Ws^wdk~%_+;{&d)^RK*6DpJP$?uK~#5(#En#KTER&&eyOI#z-OWxP#tmTRc}r;GxWdfx>+vuNJzwJLs@+0Q#?&m4vwLf$xP?{#l)ppb0<IRE$v;5rC4Xln_~DIvO^b<V=Y1RjBS(#o|nD9P1SSZTrgcAI@@jMzQ~l?DqkIKGuB_7cgmI>?Uk!vw;ppt^Ln4YZ`#rG{7{I#ys5j~f1Jdz&1rj$zn@eiXW3jH{`45WEO(0)@dB{G?yu5R5lVgP5^r7KR(*LAjn^`<c{JTyr;<U!NTL)C01iLFdKBmMUdpFCQ}}J*9<$R3B%4SQe=F`|tPoG(yo)=C$x^l-Xdvzp0^Z#J?)>_E(FuSdnRxlS)?tCD?YM#R(7WUeZ=^Bzqht}NbcyE60#x;8u<OBHtD@$bp4S(buIozirS;mp@ba=L3Ewbn)3`vm;>Jv&H_lqh_eXbGNy&ovjb6vNnbr_!cz#yF5Vekoh6xgD-ll&)qn;;0^1{es+AB%jpp4}s1(<H6g>*+0nZ8bkF-sd^KMxve1MXy*+gNHo>PsSKM6~|p-44zK#oUMa$F{zAqpG~KvLgIzdUR&C)J%SPmp0rEvO-YJk(inYgZ?@Ron^;TShM?zQrRXFeVv$EEGoz7wF6@DgEn(&bJrk@(@o{wgLRdreHn<(YYEpd6_JibRap+-3I1rZ3uze4*h}MzY|Qn(l3S9+DI-_m;FjA)&4Q`13;?WT|1m0)eY16~3+C9xuLJg9_*#eNsN)EsRa!geB!K%8Ax`Ej*f=Hy<dub_7K5y?@Lg22DqF-c<NfMaWwJcOiYBS5YDg_W$+N@Di^<K&dZh|!rK!j9_+p<V<_DFf9gmf+U>Z1$YSZSYX$XFcss83%l?dr3wAL448p>uXG^G+x=oZN?BJZQD7UUf0DuHQo$(1l?LE&~rEp=kq2aWJc>GVv!UNB<T>;&N~t?yTQv!E3z`kWx&FQBEQe1AvnxYqAHS+0i@dy8?vmiu>Ho;78l&P=l4AmYhMuzVu&JB204SZu0iZWI37-T6i_AN*>}_ZxM?(QKg?ilIsiy!#XDoj#ER&+Sxmo&^{)I1AZk5_zsd^Z`?&cu?cmT`rD1MQ+p<3N1W!zFQGLKs(sdi9TzRw&du7t|RvM73?jo*a7JVi@NV@4fgc%KBg1ZM(^iaCCwJZ)}gS^P2S_9X6iddqLgwJsJA$K6i5PT^xE@T9#$I%V&g@nv&KqnWX*JVm82Ejrp|PE*(w8o7|x>`b&dWsu0Kd`ge!fqkum?nwT2teV)6qcUUFom2Q?Or#Qh*Z+Wm<a0qWT@v*r9UPXweZd^Hb*_Nfkv5Oo*33eEd~t`-isSwn*pie$h`c*1?cF^(H>gCP4E9Pqy16oE8fuMpUCM8VDVr<n7%)!M8fa{V?CezB%?FS(|p!W^U+$%qQjn>pZNHN}jIz5EAwV?FS5`7w1MzkG5+>I(y=6NLT&{Sa6Qw&>|+hs6i~=q6UZ%fW%I$e++V&v{nKp7DNHsi~tHEE+W>E-)s{c7A$G_OSzsldy7wjbYU4t`X*T-uScXYXdQ{<0FF843JynNhEnY(i0lnk{bytFP+8F^R)@uJ|VkBtS!OcVWO1V1uMAF?A<DiK+3;F+}pS)HOjuZ*$4yOgPq7Xksc=X#E?QY32mWh0}o1l>e<*My^i*|%>a&z0MMq0Z8C&p0c=;@n6&voAjydNeL@+ITEYRPluZ-&%D9{6cpPyh*4s&@Kla0f&3c_$&Rmmg^%g)?eJ?Z}nik8>4@GXO6hn06R<Ge(BB8V|mx`=A8j1}xNaH+8cc2+F>Sc;H_Np>fYF8-ir-X!3Fv=o}O<?C%V~XUaya)o0^JPHmJy}W5qJS_UbuQ4ULf!MJaP4&zaZtEzN!Am+na#iRF)h>qW)oc;##qFKrg1^^2LTLX4#2jDzy6BM=%JmH%kRx1kAl6UcClKo6qKULEyL>y6qainL@v<?wJsZjRyGl-zZbv+Afu1YXPX)FIP(?rH+4BCb-ye-cgVzLA2|lH<V9pKu9!8*WoN<@b|u$66gL<tjtvLM;cK;}LJr45F2i`-+@H_Jh79gtc3v?Mq+R;8c_7(x;!&;^n`bJE^gcoBaS+vLxIN-sTeTFTRpN3cO`>#)htN<IyS(e`y%%^nV5t*H+LQE@g3UT-r7$EETr<F)xpX@X3tV_>8;qFUO=?$fUe2&bHW(hLZk4Z|t@lyw#ajg^Rx&dF+<`IZ&f-@E3Ry}Lk0opk`a{Ys#Rad2F5<eP{a5s2W28g~4W*!Ob9#n(FCduq|8g5?8j2XNAp3`!yG;1UmOh8f);75R3Im_8SQx>@)>VM(IW8ye&j1MQbNou|MdfEg9f}QBcTtOp9R}FarI_;XE5*UMY-lITX!)j0htadkfWq;D5OenClAL8FK6{1QQ9nOtngKH+vWNjwiiD@&T(_?Usd_wI+NGKTRNH>9o(g|6S*x!%5GL9|FIAeKF?QP*RcWVF?f2$XlaeR^@W%lVz)2;#v&hZhJK`7t;IoCywwGKg;owVtHWcvHs0uqmX&9D}0IAv`7oAAQJq?C1nR5ctuY#%TyRV#O4(c`3K?HJ`F>C~NcHW(A$;@*JLogU-o(59R!Xe~ST+tb8c(?k=XKj=up*MPe^gS2Uf`~3bouH!0<h?QhCD||Uf98BtZAf@1VAG+1*Yq(2(9}GbQ4nw7$<c0NZLc!OW8>8KO+|0ZNa0m`tKgYLGHF4-PCcDfB~H)b9?s!iv&i4d3mCwuz@UeT`K<1hooeG3$n>ha=Zqzu>TN%Cv!ua)Pf-;uSW3x9$TL5DZE8(w24acp=FgmG0zRl^0<z+cPN3y*3$I&}tTZpFn)0cI)rhUg+pjyi>=7&}$JSGa6*~jwG!Pxl*v)=^3>sHe;ZfKr%u?(4L&pSMs66#jX(N$8=aQKq;}>kxg7k)~K*PkD^~!v5KByc#Gn?mxe!$%TkC}P(B7mhgBZa#Q9{p(KY?eDvwE)JmxB|PLk^SaBh92SQ`M`=JrSyvWaBi)G7PBr*4w{bv;3bp@Oy@lXfzv?YZGyZTFBew?2Jf)+5mBJ;Q%~vhXX(;3nX1KrK&}OKhsDFA|4znVk}ZXGEcaz-%e2NyK!<`yR%a!nCjHNEU$T6OW#&|WPVxY0DUjAE!O>JX(Da&YCDq_aDIhFZo30@iq*kbJnr#Yu_PS(7iQ(ut?0`ig<AolQpI{Tf{7{&16*E6ty{4I$@4?+nWYvl+6#rowmcxH5on(KJf;5IkN(R%QiTc0}+oTns$~vILSKc}#3?(ddx@s+hdWK%gsspTl&ph&|fJ9#VE5iB2ZRV2=P*Z<0WE*@LH%_UJer8Yo`2F{9c-1f5OAn%&0^Lk6Wlxg!T}g6)noH2Q4Is>e1Y@54KGuHOotP|FDq04EHx#uyR?D9Pf*Z&`YQV@~flSCeMqi~dE$?|TE(MbE(ZcMt*VHH%=lAkC3NZ<5v6SYPMW5hS$Kg9M@^qssc9-6}DBuJ$kLTFp922L|_yh5*5Cf-d-jf5ksI6|O*_34+!wt918#ua41D%2v!lXoQHQ>Q;iOYJBTTEUR$?vV=)N($*`{DciY;_j0Np`X#a>iIh+idwDgzVQ}-2{)PWYtvlSS+iKs4%nq@JwSJ+z#B0;N!vNe)-|MUtfNq7AvnpvU;lTADj3in*N@Q4IoskJ9!k1rz1G68<OP3siCFNS+TrN;uzNyPLMKRix!rTgAhd~PUTT^;<k$A=Z>#1@iciAM_LG2JS9({oI8OipDXeN$sxB89B`R59Z5fh)L<vyX8yaK7E}>&AUU{}r-=!LU7OcJcGGGhSy6=5XrxrW>2|>D2OA>`8T5VAE}Yy~l*z9>YQfAW5E3qk{Q5y4WA=1XO3gdjTg53VL$(dd88LTG?bcuu8(VY9<q^!7sNjq_IJ+PUXrzs**%(t_5WqEA=+^oq+5roJ>m*1UBJeX<JgL%^?)#2UI^|37=*Vx0^TxC6OihFSGvBNN#&w<W<I3nF)P(6@M>BvaGja$sh02=}0_@dnP@3)F_#q7)NTV@3>SLwW=QA;#m1eSHDX;;ma>*H~n0HCky!>)uSCmt)^R2-d?CY)nprQ3AG8T_6MHwFzAcDf#GqA~~+VhlddQy2L$vf?--8E~G2KiNJW;P9z%bD-G0dn{_abt+>sobiF_95-zeDiuM!t`hLpH}Lc-`IC)+-MvWAN?Gb-@6lKB+CA>B&WXAw1_QEic;ssg2HM=D;BDSNTAzaYEl@jgfNGZtgdo}AbJ}XX=i*&v|)!0kHP1Fjk5s`um!%=7nuTRuCl0}JeTc4zV`d}{6(%0_m7}3$*OU*B(+fnw533n1<FG*?@uAodr1EBvBlw{l}Cu`p<V=(u-D1$7-5wf$WvBXUMnmO4#6eE?VZSI5&gZ}C=nvj6NXUs;T~+j+au;(33KPCe-u~XXS}_NX3SF@%iMM1M}>Q6n$ko1K;RbB@ndZ{ql!|Kh4D=%%tB&CO)^1L!K)9)e*2nEFar<*0-FS|xWf6VcxO|P4#(^jU_nV~qOD#<Tp8+s(?UDMUg#?M$*M;_0Cg0|Ms2NmrMp(j<F*Xlg15*0qlPvDUrcsXchHO_2o*DAQC>-E%;j^Wny`w?m6N*qruVc6MWf<cIj&L}CH+TKFFHtOR*aBUq0PVh4sE5WD9*x4(N5bkMO7P`UfcT|Z8%4_RB)wCkvbG)IOffE@q-BZ*sUUB)*(s?pFa85m-y=sFF(Ei@M0C(Hr}M`-+oS|w}1Hx_+0<;(le#?jxk3MN>95WS=EcX{2`fZQm9!x=qRb|AFN!Xt?1uMBD`6j7j$g&{B9nQ3ba_*4M{dL4_P{?Z|rrD-0OPALuQ!a+h`kV%$D(r#~|~GIu&4j)gYTHup2hpbeb(u)h<p>p`n0GzR@(Jy}yq39YX5)dKT*dTR=`6uP~yBhbOe)w4x*%^o&m2SdDe7R#b=g)c5%SCsS7D6Vf?Z0?*p`wu7X<C+NLl%X#?PE0to7B~1!pQVM8C-IRqt*n~E?tc+0=b4DeFB?+QIR4UnXb?J%{8y85I$SAP;dp80+yBQ;y9;H=)Q5n*?D@dtwq##usQ-^QOc4hW$!eHdg{gXeRp`$};p$!AFOf@{Y6^>3<wRssZ*kpFQd4klrdhty8U?x+>4oh0V$$?sck>yv<9?EwG(6dR02DWv~5NUnFyCLE?m%R;rZJ$_;quxp-`=0Hcw=-%#T>htSDrBh#zm|ha^00^h43(dNbaBf+4Ao=m@d$~fl*1n?O5peDtzSm+*Z>~J5z3{Fm=uMdZ}lD{R+T)DA#i3IVvd#;k?sQ<39oD!bw-=D{R;dK=6zvGTXaY}g@NTb8pc=X=FO&*OG)2G(Apb9g>?}Z()r;ek0NzF(S7aeF#y<+FB4G%DfD3x*d>Qm8RR-XRu!KHRbN$^j!VFj<~_wmtOK$AklNOX7U7VbSzGdFo}LE<B$SYG_#zM~d<y{yvg=FZlJ32dvhb+#enE@|-1Lgq4Hzj7Fm`PGs;+5b-V~8!Q0WyN#A->ynq1Nbv83@CgR;C*`0ekL*a-4kX570BDv|vDP&s>;qqQlB<e}`lMB;#KvGkW5)y2wU*WyNGpmA!Ob@UB0%#i=tJjUB$4UsM233oLo)4rvYz!-hryt@L^YJ;Y^6VG|Tf9eQ7&y;h1gD~B^{t`>VLiG4hDZu2PFo8NXM*y0Ux3h4HnlRVwnB{{HYQe=2OLI^hk)G}lbCs7w2hJ8z%PxgddoV9D6iOBZk0B7`#1bj3ASTTH*el_N4gk&tAD>q|=GxMz1_{?>#L9-2NsR>Aw3DS|RzZc82aKgAqudC}>5nD*4!_M5yEB*n;bTj`O=bL?5lQ`m_<Jc8Ny!Nm19i9oBr3_4DmKbX@dy=S?y)<sxNUZoDwAcM&}UA~5FHSXU=Wb&LLxHN37M4|5v=8yk}fnowPKF9VPABQA}#)_POiK(+f<@w9>ymnoOWthSk`Omj)WVVAO(H`8MVB9K%+gk>Y_ad$nHsNGrXq3%>QzB6!`r+6LJbxzS+%4)|O@J2K>INcUXLV)NZwdyKWQ_I$Qa4q<0r+aO9@xrptVCOBw#ZeK}{eQ6ALQR$}g2z!rATc{Qw9_EE!G{&!XxGJdcxyv*w1X&9xmA{Iqt%I;QGBT$<)+@Okb*0-$^72;Tn0aPyg80?E2?wAn^h#q!HgLwqSODOAt+tQNLZRO)75r!cTmGrMhC3Cuh5xj4c<K0VjG@hZF5Oj+2?rTGkZN-eQq|lFw+fy+Xwh|sE$uAPqHU|5^2|`Lw@)7np8{GHN!=_y=H-PRWgsg*->p+EaA4@%^3N!<uV9P^>D%p-mH4of1jIU#@>7<v7uk*7`sXT;y_m$npnxUg|97C@X#0SKd-8q}qec?iZgo)wtWd$1bbL72o!ay1Tbri|~3^i_6;s#l=N?<IWo?Q0Rq^k<Q8`olqF`6zL_&98&NePiK!9K{liAgHZr~mw1`gV2Ydw5%vVf01I4ea9cD;d?!iW`N4eaTQ{r}-q=kT>mg#uGq>MC82ZT`!#u668%vAVhzliZzy5SjSznTy%+LvoFk$;zb9O64frP#FFF!t7OocYVaHuT`!7^sQN@D0Vq~xtVly!&v{&tIiFEnjwLZ7&K8;ym8!l2#z>}j9r_O+tGYTMy%I_;CX%6JG*<w3D9=pVY$4UB()Ew}_XNAbxO#P2yh3=)l!_e!zPenut7KpUinVFu-T3KdxeL+RrkXgTi<bnyULk3DCOp?dT2F}EMnnlB{aD&(!Sx6IXbp8xN1>#H-jlX;4!$32I#gLt+;*GqHL89@%HW1$$F8=vfn>!ptHjkWex--=+trJBtbkP0Hn9TR`n8bZ`Xe?tZjhT*_7iX5wotustb><uPL9EPkRU`2m{VuVUaxti0+MIFuBH*;4i&sci8miu<+hX=*ce-w(DXvYiO8RD)jL*jlv`D5pgf0sbPsHF^a&43cl(mw3$M#-WDI%AoqndWYRv$E#~(OQ3Yt-hS>=I`Uq_Uf>6f1>RrJr8l_z(|Llh?_n<XkqCHJUD-2{QcIod=6aGdkmx9z#hLp4~dx?i1VJ`7lrGD(}gYSJ&^-~qp0K411NF$#3Siv&52^VPi5vR)N;Q!*q|(NT#uhW7~~jAH-A>svSMYFSmuVr*4(9X+OEXb=fyk+N}_p&WQOEcT1!^6EBH+&sxOwCAdbxv;5%yix0vCkg*yh1^?;|FQ%GTvD7H(NQ#z6?3m1pt`@}cHm%|amC!Y+gS<qve|WsjAb^kTUF6Q@^=2~X!*u>hs?8<d>NMSjO`$}2)@N;5q<IuMO0(Abky|HrbmsKS^%3tCQ<>b)q)(D+T*Ty`CIb%<Rp*z7EpB*b*%^wF;b87YZLx4=Ik2$M51=b0)rGGJ!R(z+7<DfVd8UC=l+UV6EEgnjdRpe2o@bNlk>*zk!Q>ek_DNPfq7X6*_=2fkW<!Bqq1PP#`9#FIIze{>nWC&@h)Xp86T#qRfh@qo@>)R(cm%Mz|k3(7Ii%J+IV<TAWqco%;aNu^5_<xo-56H8L%+r&YO_3lGi@bgp<p_kQ!l;>CB@92$qHGqUa?i+W<751FyL_yDT%X;p0|G11^*nJ(-Dw1KbUYReKLX*A3;|lwL|E@zG&!H`UTb+Uc7!tv%463qA0+m*5g^k_8qMH+KIJn2D~nIvr%Xg6zTyIfe#Emo*b+pQ#n;R<dDi9-aMVLEdk@>y4^JX?Y-hf{VXy>C_3Wg}0AMHgUFEVqWOhfS2K^^E5=PL*7xIT@+C*UrdhEWaF_-lVpCfE2>O^t9!<zm!VGI7y94<L}ah+yDlqBSf5>f6}VyG-JcxDkOoXvp9)L3WDPJF@t}wCr0q6$Ts`(7Y*xD;B6qkcW9l+@Lo+wU*OkFI4Ec33OfyS*6o%E~-X!wK$`C^gdAK5hZS%?2yL<Xj*>4WcgKyWfUO)G@f+H=W3{<>fUQfJY<hfr3Tiwz#<~5>SNf?c4>{yzH0@XFs>53}hL|iy4Vf8Ufj?rBwE+Oh@+E+LszxC98&~4xgE&4hxxy({MS`RlgJX-Dinv*M1{9jY%k7<Jxy@Nzs+2JWs&lHhtGH(~(Jjlc}FwEF_q3oQe%O!>u0iSd{awzc#L~#C&`l6?AifU37oMc#r3-j9gb4UOUSCPt{<6yj=*|XHg4RrkC7uR=8%So<c{d8~i&ucG>!(`Ad0*b6$hevt__ud$-9ofd;AfQSYBiAdlW;<W`G(-Y(?%OAhUmfSKigk<@6=aATf6lkZmc5}J1oi+132~Gt{Wm5?BRF0;&ke$G`bewl-?j&F@>usLN9#<AJ|YzBJ9SycjnM-2`uMIXn~Yu}NDhy;T~h_~$stNfMilP=R%Yzevsbs}W8t>k8_%D&z2q6e>yXT)+PQ;*>Uv!br~ri)Iz^z;C5#}NVb4qw-C;7=iF9pv%I{mXSJ-ujR6}Nd)ymUt0&y4hm*ECFW+^XJ?i^+tRsT2|cudm-XdBPYdjcQ>$*%J*B8F-|Z|fp;h9M!7i$)w%O`t<HeVKM`GC6PLpbe2jFxp;BAW$^5l|b>Ta%FTI{A4}XyzAtWmfF{8jYU4yuA)y&V+B_B2jeqJEK@|)m?D)SyY6E#MVeUX%ew9-oFYQ1A@x<^3OM=oD?i;8@FfqXxxnE&dt0q9v!PFyAte%;nnc*hgeFa1@MD(O%u4&YKY!OfS?PB(__QKw=U}6Xc{vkODzPzbU>(f6eNJG0{M+i#IXFwx8J+A~oLXgg!F>l_;MSKQ3~^n+y5D7|1jYE2pYz$5hHXYU?6itO8C@q-b-u*xOJAwy#EWlQTh5)ATyNY_@%Jp-c)sspLfAb1_MwFG8r`~WTfZn3M@0l3HBSaQt~K?&0@ihRA@mme2YM~;8)dGv$TgSC=i7&c@mUp{<W~l2X_x#{1_4~v8J+<3^=@50+acfayrTB{f0ddUQTp-8js*0@|6Vp|XVg4cIV_HxbJhxkI}ni@-30)B34m$Dd|b!yW%7j!<Bkv=QHdcb><kBxlY4=4I7qWx1GK4(#}ELzrq08{*5h*ox;WUWg%Mf7LEk}`lDNVrG`)0q6GV_fD9~Aa0>&E?(qzU~6LOJWQ-UcPJHpEn)KJ)iNI*Sz>&2v4GXuOO>O$3z3-UznwU!}x!p1v)H@Biv0_&09*SW+jfnExWgdQrna&Q|+;L-71acJ>V?@EJ<RbpLf<BLPFX@)8*BOrI@)pN#p+J-tbW2}fpSTI%?=cQ%Ek{uI(*6^s(y|g;sP#4SXii;<!SXF@(yu}^gBa?`e@-?(w<<pt&pJ<IOQ~rAW%Lj&^6U+LT%I-4UW;{GE6GCGxtNy*xKzRlrpXcS&Tn^)JK&91|r=qxKy&Up7ieY;6%{TEqt$)d$ahvZRD&A)Mn^#Rx$NgA0DmxUs=Jn~m&ng<R2)IM<0TfAgV^eXClmbQhbnH4+#VM?xmK@nlsxTl)C(6VOF;jrXa4f@RNPqqPhabQD`?oJ|*Hj!cR3=hr0l=2c=gGIgIo2aH8#s`u#O*3f;IzeLWdf>u+7}_=xU<wvL-eQR`h+`%`;?mOnnE~5z+7h<bfufGHkKs`FG(Kms!d_cG7lHkBoO}s^nwX_NpSwJ)Bn_39Ta1{Y=wUQrt37pf^SzcU57$O*5PsdN<%F8r!zz%SeO=AbrqrA#bQ^C+u|b#43c6QRQTLBeiA;37npiR6!;0G>OKeIkn^wp91N@o7e0byFiaV+Z`&R~lOBbyIffl(IWo(I2?Dx4d=NkzSUp4WIVP{xU0Q#F5p~JSvRZ$u`y2zf(n;%!O1Yk&4yDH63Z$4Gw;#SsPU`k*MC&Z6J%4`K&mH&kSAq>CoNC54*WFh3rGk}*5VY6teAv8Lq9(oihshk2_usmF^t64>=jTJ$PwiUS49J-H!{v|RN7<W@l#1}<U)NMe)#$7kb+~z9h;fY^EBl@S+a)UAZ>Q|ZK!ojU+_C~HhVo?v<n`#}FM00es9P1@9g8B|XakJDBcIB9Mvf}86)se(0jjWkDkC0J!HRzQMBp#QfShh!*Or;XzF~!es<29`b)|!3(ZEDVlm1bEq3JhkEvH<{IX7|0P$?k1u!BV&XMuluxs2sRdN~G7&$+2Ht2j-lc+4r#aGSKvUHVW<16=zd|EBj{lkQ_T@u|RPXSHs&X)ep}@`E+OnMCQb<&-HmCTgW`1Mu-{IP+j4JrIIG%$;9H`bfhsDoiP+=DbWFYs-}TRK)fHIML(LuFuINV_PROA6|ZX|KTP4@p7d<Kdn?>k3YWrOi~5Wf4(5}vplPwAJfhy;v2B}-DaEPDX}rb+ll)pm}15*``7%MN--d+fVn=c4R5D~)DOs%8(oKgwkZdp|7Ip|owGi{n+nsPZl>2Q$=84Exxg(Y7s5xRg=)uEPMg6w^ZymjoZcI#SnpkT!MeS)o%Ho@$L74W>KEVq=XuUgANTO-li1Tni1xK6c>accEEk?Dv0y-Z9SG1HI{&uEmd5-0pMUu2{pWdnIW6p7F2DZmZ^z>=UeWUcTKnUplIAFYxPAU>2ERD};p<S6Dk1%@SJc?2Kl$*xLV~5V)$l3u0nfLYcs?wEdHtuN%Phfdtl-N&csuVYUE%Gd4NGJ@Uwi~-c=79}CBNCc9W|u;RI)QJCGc%j7f@R$=DG-xU~a8d>k$dalFW68!MZO!t~P68;~xoqD)NR`A7suy#|-pLfKVTm5SNa#{Ck+xrN#D()4VTCGkf0vfU^GUx!#S|ybHou_QeD<JaOU;I4_xRz0qo*Xkrc&3Kch*Q1U{%PJ;P_0)mWwv(qM&kx{1DfXjBusDwv>LQ%4QjyFs}q@#3Wr*=Lil0#HK&>!NeR3vawKj8I+CjiQ;Vrz7tr%AfFk4p8~0U9&3ED9vzedI~~zR#|ZOvmIRJx7fP%)f^kXLUa2Hp9&2d3xhLDKXcf(QY}!y)jZQ#^ezXQI^x&fACZ0j76en{**(h-u8cVYzroelSH{#Jw>mvc=fVG+mM4Tt4Fc#lb61wL`UOne}dB<Vsm;untyjTJD?j7CXS8PTCOCWADqq6kdY3ygX&|{k-lsfnPmXn@{=!Xx}`^z@c{OFV2TWSGXiV4vE_|O91m77RTAWTz>NpjYkSjUFhx84WkSzjODLl7fuIVmb=KCs0dt%(5Fy*+3socvp~-%NnrI6Z-wR8K4+MqYJN9yg>VNgSx@IAR-$SWOB@}7FUgjuG9cr=`matI2=&#-dmuX7X47m?|mtyAYJ{#3qW?0n`X>2y|guS4SeDmYhBwF7tE<w*`Etx{d$QP)-1ijCORl`;wwD-S?tNek8XrDzy<AG()w5>hAh{pk=p8$4>?pYZSyA(mNDD3*VDSkzMzWr_hZ8m9g4PN^oYBRp56UJp&m2z13_!TNnqp@8v-nwy^)rzi=wy8nQ$!=)o%`>M?!i0c_%OrWs+ABIS_4rQB$)hVyj}9O)$a1up9MHx{gsZD{nW{ttqSJ~Y$ww}_IpdfB#Q?HOz=Pb)T|ZPcL@uSC5vo*Q<HDcaH=I&%ygHB5d}W{K4!mB4FFXY)Q^t=Qn0@j+83m=70zCH1S-cQB)+g_N{e4Sf#E!u9>w*3_q@R5K3Z<gE!|0n-E3_2e5Yc7$NL<ftv}!oiy#uxo^U8r4=&7kC&jt8LgT5#qS{N)-9k4RviWrKN2SnR{aeprfQ;w`dL5{HVU_vBIPd<Z+#fs<R>Ai41j`(t$<Tc~^+3R&zH-t&+9aq8>_lexEvRbY}aKBw=$$`4dMbL{}SarKuw9Hnhf5t_1h)#nW)+ZY<yX1MsFnq1PwxHMDR29wjv&%H`?RH?W_A6<@Yy9+P<eBTA;%Lb&2K42DoO+A}iW0=Gft?X?S&KUE%@`qoM+g3Sqf*Oj3hqHlm@CT-s&V^9wq?>UFaf%-P(K|a-zlal7U?q*M5W^|L!T%glyh3$87MwOXjy>X4@tOfFtigYMg%(>%q5NjtXhzL@0xc;V5D!WO*y8?Boy6SgrZf8gn9^HeibK%QbV0MGY*X!deBoZr8lQ6k2^mTi30_PKJq*i@dr`eEfP0UwP^(>$@rz376YG&Za{U!p;t}K=F`ysuIpyG)FUAgqYY*8nNRUFO*uG*Rwi?$_ZJhFV$GfWthcmxF_vPTC2xx1Z^#Z^M2@ut%`>)98hBpz{x((5g>%7lf#__vo%<qFYO8#8w9Qz5b>1mUx!h_i=4oQ%p1hrTy-(ja?dW-aC`4c0)LrgBPU6_+w7tgPPpXl#Y%ULfdJJEdyTyul0a#%7S81vUr9O3ux2|uizC4M>Ynj+Qn(nPr$sl1QQHlltho4|QigS7|<<p%h{5Eip*=YolO(coG756b#h^KJg#T~?CDccV;5cdcHZ|;A0eto{^1i+9?ynJ2jut3yy+(3EgU2=vu(wO^EvItbVMDt|<s(Lfn_28~mQFBet>x)a*b*1>ydTm~KdD)bNZ<w}eTp(O=W2Vp>XD#LXqr0r6WI_B!uVdUyYX~$vKdWGfT1P~~1c^0o)4!il&yyf|VPrAwm85P^#`2K@OgGX(x+98AU#G*ErH!zk2Mx6Wce2cFEHxkXB@r_sTL1EH2WNs}?!)|JTi?4;Ro+=y5&ktjIx|~pCcnHxLbz!Y?jWlM)x3!*j4(K`ljK<zEroTwuc()8qSM!jsl}&qj9!Z%7DQ-+r#5#D5;@&y-rZPNZrYc@>Ab#h4P6ltSyY<k@ST8=Ccu!I!OXri*2u<T?<@HxS)4MO6|Qc%mDDWg8p{g6O7<V4GTAp<*Sd&~o&7olfQ8p}XqY-K5n8#mb4~&XFcIfuZi9_uQovwYm};@g3Jc#wN~=;v95ddpex)YMJ*)_mDy@ce1C&8KT)mj^oUB)>&{vv{9FH&dNn(CbsoL>f>58a<)2KFWe(HuGxtRWM&Q*z|Zo+MSVWy!Bw?bX|0s=iVakmdi6&5ATMWaI8z$oSIAVg<`l&}}_GI{4}1kJqIr2qt%e0<R=(nz4s9*89}it59ij!qV$+bj>hmNE20;2Et6#WNYo9Y#58o?~_W^*a+b5^*la^rA^ap2GBqBdBk$Vt3}z^cLt<RzmL1n9ua$B@5Q70}vIt`<XxocwLAtz*-Ljl@$y0;VrVfv^jT~EuuC2ZgE5o4;`B;bZ1ry{NAcM%SrYPmLSLo`l=bU0}9>)_;RPKo;DLZi7qf11<TgFc{)mGU=rlLZB5rWX_+CovGp~r2zDi8Z9El2v=K}vP#p0ET-}XqS#i??lixUwPDtwcA|>9^)n)W+NHoz>PR$ZhSB{WYEOiBsA^{S%HB!$YiXRR1*yG1B;%M_fe&sfB14c}KU?fY9qMQI~t_`P@s&@oria>1lCru?S?z|a;LaG#Kew%G}eu8sCkF0${o^D4jJ+=E54ZZAVRvhV!k6qGt7yuhDo|p%>)zYjHR!J|cKU|S1+gBoUFb>QOf`xD1Q+u=RJAlc@(2VonXE>6}=OvuE@U7tKB1C%m576%-qj{OeS?uq#f#JhP-|u!g1hl~UgT(6qXg^UYIQAg-J0jRMfMlo8X8wZ7)y`xEjE6l;cvc6aCQ;sq909L1K{#2aMe7+IoQ8UZ0CB0~te^*v{8Y3_B=^Skb<VOUE++Ci$Zub^GD&=o6Iv)DR|%R8%L%g+m%S;9m`%x$hzJ`O<S3|-u)e`)d2D9yqP8{ygGUmoK+$^LuPj+wfJ^*j3k)4!HsC4|uVRRKvM)E+QQUtXkU(4ySgtw+^n2eExe(Khe8f{YqBN{mkxX`ko<z-wDGtQ7&OV@hs>W8+uGsmZ$n#7%3E@(HYH6CT;ycuc+?Q)KaCDDU0Hx2&=CQg{N|{lpQrxUpDJSPbgUnN=T99HaY4Hez(IEbmeL0dA^GXN6zJ}Vpe6o^ggd90-`-jW|;W&v=(+C`Q9X1>k5Lz<g1n+3`@BHSA*D$?2#Rwx%UPKb_&D;1W|HuNg-uf%jkB4?nUi+NI&?FtWY!|EbN?T%@Ei$~WK$W<*LF5uWRvKkE;HzvRQcjl^0Tc!w?Zq}T<Pp;=4r}UiOp0b%ZtXC3%Y_2Qnc_|xU|g{`?}7!Uj2m@4jhsdemi*I-XBQYTIUEb=3?obPF0fr97~H`Y<ci%Q>J{0<ic-DIm*%5VhV(u`>ye|LG=@W4D&k#R_3fd;I1>;x1|Q!UBRJ3WziGmPP=%5}SP5B)+9`#WoU>AxvLjqG0K8thorYB;ytNHR%<d+&t2Zxa*oYcccw>R9eD!P%hH5X~s!Xw3lJVyb#N+YfKQuzel52Q0l>qZUq-0H8@Or3qe0l<VMZ+`3@`DU$kn)wM$EU{l8V>$nZX?ZGv1R~$!w|uc+1iTb@l>L;1Nz1>MYK4jrV<T{8#={st42}Q>)KvaekK%0rdK<bP*IDC9R}DprI_;XE5*UMY-sDsXyvA4;nB0pz`OB+5QFq`-OD;9!(E|v)X&eEX21+$6E$GU(C}oE>mIQnRgZ^DyHukm#a@hz_L<fw>#wc6-awdW2fb9zea6^r^HC*GP6gJRQ%y>uv7=9DRp1R&qB{@`fa^GZM;s#n5$H-QIw;&Fmue#Tx|$7{c{QrSj!;5@C5S*ODachE(s572Cv>n2H}kH4_m#8EL4HLYL?DM5!$weN=iSMcmOIx81cPA?Wgz7&96~-P8&Z6=L8_m8)<#JZdZYJ8-*Z8JhnUIbT~pOu&BMW7nE-w5<vXHIhNnwhzV&;VozrK)m_Jh`ct$~-`Ud*DiM74TAdeuqSx66!6kfHr3dTevlg288q?-ou#a3@~GlzR7TRMwL&GP~VaFUfhk(kfwUfHQOet`yPygY78jnvzI=w?ZS|DHrCm%rh-`7H7u(IW80jzYK+n}KE)GwifofTeNzdSNELWfqQ4c-@j@rFlu!q(m*OMr=jie%;Y!k6=kTyq@Z7*%>hBeUyFc{o+#jswzARJB3+l9e?OJZS%d^Or?!P{+vr@3Wr~?O$*W+E~^X^XVxoonf9=9@XW;068ZtR+)L%@76B~187bUdkmW}sXS3Xass%8f#TD4~jO;i6G4u#W&j(f<DWzA`>@v_Yud^<l1e%Wl;3d@ijLv%s0;hq(+XNK_#$rW0x~Rj_M?`_XPmP<;pQTIFWU3Ye0=ZT}&wwV)Wc-fOAXv`+cr4i%LuU}L1av4E{(Pcjgj}bmwl7(}#4>ZRRJRqyZYhw~D8bQGIneZ)Y$es;NGTvJSex!>IQbP<sP9ZoYmSw=roSFx$V3a%V3Ejpp@-yWB9U=^C``DDnIElQ)6B~^x^5=2YDE@`|Aw9)zT#W(22GHQy<Dp6nC87r)Cab)CanNf)&V8H^41|?D50lwg;U1`o}rhr>HzECGb1`rTzJqEQ{84h*#I^5CquTumvJYO>gZ?o)Q{hP|Atrn!oBpMY$?#q^iuZpF5i_T2dG;EjoSdiJP42G+3#cRm)(iUa;2g#FL*;yzGJogDImCk{G%?13>L^d8DjKR8q@Ng7voYODIYCdP{kCQlZ*3v`5c9qgtb^obIYPnaI53+ow#MX(G|N(ZB?TLGmq!k;v5q@&iF%Lq@A*PPY&Rswz{E4lcVY0YPfCQz|mbAP&v*)n3Tw^20R!p@sf3c?M-`c6{nW-`P~oS=Vz<4kWI3a6_GQ>BHCul2O(s?{^}-pJW@S=cB;o>S#^|y5vuH1a*B0uJ8(CGj|Z3g<%jQnefcHPRDYYW2UD`{v57z8wg$!q5FSRIJc`EC5uDZyN%G><&{F8ESl%aztGFRnMFCBmuSE;X$3ci96Q}a1IdNOX@^i<iS4mqg1uUMDCs0<HK&{Ued4lASTL=!gOq!0?pF(P|lW#Ns-A)Uth&YfOT+7qMgu<@PYazR7wUDeR!fG^958pH|;Pr!zSEda5zG)Xu?kmdW*B-TC<`W1Bmot9-pj^+pmPPaCo$RgR6qO;{2IY)S$K3NxTQb<h#@1YNc?2^iDwqNe&Mt9gDx{67*%(t_5WqEA=+^oq+5rne>m*1UBJeX<JgL%^?)#4MIOR+5=*Vx0^TxC6OihFSGY60Y#&w<W<I3nF)P(6@M>BvaGja$sh02=}0<PcVgDZ&+g5!rYbRdn!?5K~GTA$CvbXJ<lilx9tZF4Hfiq^RmQS<W4g(Xo=z0S7=XRxog{)2|rpU7A|x)f!6RDcN5<(_~|Hr1Y|bkmc{BT3$APwlQ*i!{iuLNl|JC=O)4>juc-<HU_2wkIm+;97uJP(2?=-@M+6F#TEmr<J<qH}+i`HyQ`UNB@T9_wGa)iL$>e$*C_jEn<t4qSU#ups-redWC8s66p4qniNJWA<SVUtE=oHh~9=p+8Lh`--A>hWB44faW+xyv%<IfB2xhURTkBg=dzE;*M8rgzsU9B{t*-=Sv8K9q&CWcwiL*+KzT^!{V61R56NFXwm4k0@(58q)Qf-;_By#8Bdo?-)n%1=-hV!C2YfGtNwL36IRKNC2$ARsLn!-j4>sWK5%aEux%1OMiYxFl-d;sB<|&RZ?mF?K!adT)xsLRKz%8cZ$J%m66{RK%<C{*Hg~W=QWP+%IS09f3_BEYg1|S3kHVI&Hh4WMK&ZZz8j@c`~f|AliTfK_7GSmU5g?5O&&{gu2RgZiC>L`$nnpeA?<|Q4LKF*QK2w6BhZng^#9I~UjgJvv2sF)#(@=8);E}tXSgjHOwoYYktpk0KbQE{ytSE-DW{v)av9V9a=M#!qr=HGpXw$fA-XJMsir)`;{strxA?R}0moTFPRxKgG_9SSmbAKQB`&M*=5v0FvNtV5I(K7I19FY(tOUVeK2;l(PnZM;d>zx|v_Z~yWY@VWlwrDsa(9b=9jl%94$vZ@z%`9m_-q)@YX&{0y^KUld&yT!kiM0m44FX-6l`Q1Dq6=<=r8<K2h9<p>&-`MLQx!3iKhs-d;x6wA#m@VTKk3r@Wbt=I6szEkYU^kq$=`>rSs$HC%LPG(We4}Ybdw(76JA~Bp^(@u_wt$>CUSUKL4^L>pX+=pk=oy{3u^Q`Et*8#~sqgavPNuBPC!}+-1fI3=Z3jtzPtbeAmh<qnS1QFEOPUnIq!iGOx+x2PunBE&Ss9}$=8Q@TOA<tbs8q7&>e3Y@HZG7Zkx^jx_ihAub~8pYJxZ$pqcWs(SCCTWNI|MNrVihl?aJ)igu%#}`zL=sLq~_yLK_BTnQC})D;%A!YV$H+u*vLp^8~4L_2QZG!Az!%9hS6!lLNH?Bg?OzJ(TYXpl6c~4Q%U}A=3JUcSFQ)E_)mL+CH%wN4=Fw_C4D>Z)engxcpDuRLD{fek});<Y5p087e;k>Ef1u7^=tA;}H@|DThB)l)&%PTfdCtu>m}cBa}-UF)0c^-|9U^tSWgPL*UFb#2hUxBHafz5?<Ld>WnsP`xW>f%=^NWw&;*{3Ioe=G>os%&6`army*7XptU!I3hN>+r1Qf`9!2VUqWjv_V*s!tUnZgkQs~1XuuBfBGRSp&tSUYYs=lf+9hZP5&3lTCSO;SJA+@a&Ey5u=v$o{VJUtHzNGKuW@I@d}_!a^ZWY?F*CEa@^W#Lif{el<`xak$I8!%EFVC>lVRbA7>yeT5dpwcTkh}DvYHMyh>VoBpO24#7r@Y~-fu@U68%(!<MR3iEPp>p;xM{83M$wS$9iNpcfV(BkAs*9DyuEmYWK;zUl>*yP1m?8hOd5pKi8X{Z36YgqGrhQ8(fie2Ld3Ob-)do#-C!X_w|I`tFo+;=224T8+{Uw%!h3N62Qh>=nVFGn(jsP?xZ)f2YHDRvVG0O)Z)Pjp4mgb;1B0b$9<|;3V4xBBbmR$;^_F!IQD3mM+9z!6=i6v56K}?wYu~)(k9RQpQK0dE_%(bOa4HB-&h?Na3lNt%KX(vm`tbz(F4;V{LM!6A`(;rLr9e$fBc4sdC!^f6>o67h(Ba-?B@%K_Hl9CfB2I_DFNK}$7Rcw@(;t?vu++%lMaog-FRVK?iq0gL}Avz!&!5|>lg+yek6EZ6`B3R2YC0%HGYQ-FH!@lSqMOyq<om_cowy8wVJd96DIPKK1u&meA9SJu!K??i?GHQAIfJS?6)kS*_klmBkW_V45ng8YNDDeAtCgc>Xe6yR8tS!sb4fuUk@38p#sNHG@ciku=bhh&8NbfGt;K)tWO_%xPmNNW*`*O}`qdcgqt;F25fGzBv^J-YJ?4yRW{O_zXWc*-Xc$wA1(=bYBMJ$TQl-;eWMxZupxIq==tZ!Q-D#WoC1E^f~G1wP5+%Y2-5IyXY2J;Atmr&LPx1}Yg+semFA`C+wD(PR1O6GJ0BY58?$Gey6XgotTA?Ot4-PeX7+lm=qNueJVx2Iw(Y$ZHSl3ygIZ4CB-6NHqW<Rk2HHn{JjhfTX$ZUEg$2w4Xu*MSP<K9+h+6=()R!Ip;%Rk9tCY96?27+=R)(@8HEU*~6?Qh5mZ?kl^GHA6?`IEG#&h!2P@yK^?J`@)3+2@}KP%L+8==g52Ggn={w>L`=}7;4<C#0|1!mB3g$J-O_sNmmtqH?GAJV>Deh@Nw8klM*6ff_;#86O&Y+PyhM3^zG`(_wcqT!|02a8`#C?S2C)d6*me8`;wu^PV-5!A#d90j3<B$iO6}+yIwjSB*>eTK#2Z86>BWBu#UTCx#$whW?z^g#fuImC8}Loi6zMeR>`0>)!;cSx?U6+QT2&R0#K~XSdoUdp7XdOb3UWE97|$EoGmmZDph?4jFC+5I`khtR&{kidL@)xOe90cXs!V6P@b8z*+QyMrRyK{?+JE=arNr5c!ltoDHS^ee08~QSINKz6l>GQyYbV_au=erO*L^w7cU8Zy+YFROn9z^w4M;RjffIN`mwang6j|Z(HiQYjzUQXy(ewy9DG04bf~hPxa~IIYgGM+l)(+hj$LhS1IdbIR*9=${7Mh!x2qTNSOKY~ZDIws^=l!+^+#-Q+#olr>?hv9ZJ~POSO+iRoE(GoAVG*4FsIIzy<YQ31tiaUT}>mx9V&Q@5^p}R%55n#uranUq3MN)6OljRs&}m5D7UKAKzR=N=pNYU=o226?)D|U7hadw$QbgJJN-;$)tUhSk3Vpr6f~n0v&sV>zm6y|(=R_&s_36FD^Ko_hbT@=HcM2JO72mQx(Nb>bF_&D;5g^AZ`*U1hib4^b-y~#d>F7KWs){~)udm-!2^E1e7@{kVif3t7YTA4=c{?AWxXoyresK_qN5UR4DS;}7{&gJ*SBui)v~IR#n`IoI(kgS&>#}ZB4y(;LpktnSnL<c<<)JZxOtLmXwOv<b74~jd85`TPZIva3c0rw|78gXxTH8YqN8XaE9PE3Ky`n`?ZCk_<BGX)x3d!JWwYxN8Ov;7x2mFr<n8>|(ejP&4w+{y`7$iu8QVc{5qyiyBKqVRim1kJ>8R<YO^+HewE#AQOr!!<s|7hQwZ~oa^0(yi$w?mbEuiWs>RJ&VVx%7D*Cza9%-J>giA3#=1qLZXddkibv@7B{!^G#P&ixg!CSJ_D8t15`5G*=kCg+XaBhQ!{BnvVn1M{*DvN>@|Ag8RMMrFZnjpxZUabS^^)>AAk<6X+IGCoXIs}2+JJ=dmtqQPUhful1nE$Vpcwej$xK%A)EnaRiS<k2lWJy)9ZGGJlKoi`z6C9i#=2`86<AvMAx)0syJ5G)JVMbS%4wgG592VQe=c3Ea%!^f?X23#mDdNLCU2e=y)tM(p(t{cj^DZP|T;-kadZmOk=w9_|dT6>^B7kc1tFTo|;BnvDiZtVUcFcV#Cbvnp&1=)oaatsZSE^8*tK2s~wtz^U4JUaW!g1p~)*Be!d((*w11Q&nZ(y0?#3vVBjY~pOS#Jte00WZT-=V^#ohrFXayC|YszL*@R$;M-wCdvF{S5%n-SNDubFGHQaFZ96!h{#^scU@MNus*x|DsaQVyFWRQAq|+UJ{6X5$r@lV;z1ANN!xAixO(hE*sOLxMDB1?#?)o*hGuSxuPcLb81n06m}ZvrC=9E|y-DPel_7>0@^D20+vbz4clY$6vfmt>2j8w|y?*X*1xH#$8K`)}yq<W)$aB96wz{Qf%xgruk}w+8*s(MX1*&VN(-l?1iMVi9!s=s|9HYBVTtd{*w6AbNe(S0GpxeL~TJ&{Xa+#%iv>t9~c(mI2H78f3_`jyiAJYaYdIyQNvcprNo+%>PWZo{md60=|V3@J<LfJV_mrD#S0zT<@<WS-fh~WGk^+iwL6xF0EILWXK7v{C~=a2vzt|FB?$H90#vuCM~8|e7OFRt&HmXln?`sv>2pVwX%hsmH_1Qc1h4v+K<?!7TuJF<<xK|qx*My^+8&33->X@~^o+_z60zdFue73&x+D##Ew{+w@*Eqg;d2<!n265=RP`fp5(MsU1xo*RVW^pRH8zikiV<gxBgj@FqJeMBhMcj~f?8>0p4_3>R(HW|G{kQ^RwyQT`}lS7n}j40j#tjyS_XRmI{$HHy7H=aLld&x6`*CClpwQ~mr)%Cg>Pyq@pbc#TwOBg{k!=9NWy2E6!6Y1LUl;5{%udwS5sfNt_s+FhP1mZ60FT)LV%u-&c+&RoPs{U~_@R+6v&^Df(_XI!&l3nLrL=4q_-quCx3`0UD7mYZknm~tY`ZDd>WOClfK^r26V6?rMK%i)9D}mxw<;v(b_{n;%dDqD$Ew!)H8jF0YT}7Xm#tN+L55{MdSf+@oF-0mvcHPHfiZrp%mv!AwI7Nh1L+Y!-6>#$FSAM!H;7cA%bAiKm_O@DIW<#GYLrNqxHHom12~C>3;KwYlnU(f)fBvp}veNHn@M%TV&cQ|%^KvGnRAOV=z&e<B`<%f1__x)eb8wcXGdkI~IJL^~g8L4<z^yMq7~;Bsb-&9_35xM4Kj*VA4cm-z*l87mGP+Kv>U@dWm%dWZi5K6rwwyaJx!$;=;_q3u@qFLIgs^%1?L!IWHM(`%wti76j*196YMu;qTx;rk1+44tLg+2_5A<5xH_BXTk!voO&$kZ?<FhI@$*&C5(k}U@3<9{SGduz6>)pD1wnM(-c}4B@|0*>zqV(gF9SP`*|GjL`&Zv2?a#$QW=d2Y7cOW7+x(fjM5&+YP`M8eZ%j63e#vLI#q7p+=*clEWC-(y9aFAxX253_mk0AhbO`V5@t;gpGbaAj#3nQ|EgT8|>C2@sMXnN`JCWs(|P@uE;1dKN(q{)n}CgdW$rUX+oc7&HDsG+b2k$`&c){9B8W(Igm)P<@a7vzcDYb`_YgpGIpZf-@T1lA+HuXBl60=*O#2|ZMD<={4uz@y{2;?Ux!-jxOytHip}#utZT(+pKsMnLY)tLKdIv<-D=##j-Huwbk(&P&URB|9bnt>ICnduesNp)Qu&6&Fudv8n<oc#Au}M<x*`<!flW%BM5kKhYXnru_B#mk$g-CzkawmEC2y&3JfTCWOXXR{eXWf$|JMKF`akxg5sdfJ&<^PepOfdO75E6vOoBn{VQKTK|$g<2K(tRJ_ghH?NwYj{C80RCXwM&Fj;BpH(zs5pajz11OU0#-`#NDFur1>DYCuic?rWEjhBARAE4pPLzomVx|C%;aG;tkpBAn4?lkQ_ita`uBkX?s7$2L0)Q=>&y#O~bF4>ZHgF(QiQ83}z-f!g$^=yRv@b%!ac8NUhUibr^$B+j_bD~mHHC1BfVs{z=t?(VZ7fR?UXncARhz<?Wgaf7Ng)0O=mit<lHmMbr~j$7Iw;0?*$VyqP1k9H1>de@x(<bmti$8@m4;aGPiKfkurMvK>MBCJi^Z-Ox5Y;g7$n6qsPMUM{3Lu5FEI6tDDV?V)qM`aA?IKHIT%<GE_?*ZV3;ys-?lw~COryYa|}Doa%7eZ69ja9_#l8buzH5#b4*^XyR`lUBkGcuWwriR_c;b|rIXedm2y2l9ZHSC6-Y5XZa;jNoYd{rh}KzBd;a{epF8g7uLK)PIMs}8uDh-5O9d+rA!x7P`LKDhL`{1250g14@4t2V=xO_$&(DXhpW3yu8IUpYhsz(skFqx*DHY+zzpkl{s?k|7>TvVI5aSv-R`xvuwo6pJ-%i<+fe72zxMc-Y4CTuT$m`L`U-I0`QMW3*I~GN_(FPcQM?RJJj2u;FD_p2n15{!8R7O0cf))MpiNIfq0Xf~et}Qc%eZvX`RbiD>>q-a7qJfE!CjF!SLep>7T28r?b8h00p;AD2VF!ym&I14Rav95s^l}WEo^w-YR&kn8@t9Mf;WlZTyY!)!2DtV^{!Q<@Cf&zw;!}ao&T8Fk(_EI{<p*nmGl|k=%PCWCOw>x>2H@k@aOS~8dLRUWm^;6Y^pS>NRG3ms&3TzV)|M&vsfg_ZaH7YfU7wRl#<osmKD_+&{=-Z7<K;?!ep;!%9)EoKnWPG$|9nB{XL(jVKc<~a#5Z8`yUjMoQ(|L=w-fhIFvW~r_OJOhm100t0dsv?8{SR}sUMIjH@Xi0Y*P+G|IJL`I%j=?Hx;Ho-Au1rlCS^RbAek*E`*Or3)POToHm1V=Km|4IlVVfvEIAxf^~aoJL&7+j?H;#)i1vJ&-0w0KJM|;C$XoE5bbMC@ca$?SS~zQV!?p+IuM{YbpCCREsgj0KmYL4`_J?Ea$4BETz>uA-;T#$yrSm?wD!kGCCyO)ar^w&41RI`!`GoCRYLk*uc)z4fAZmXg#=4!tKn1R1D<a)@qAbS^ZHLkmsx__SizTl@OIu)y29H@8<xm+zW4~v@Z#4`OMbI?J8DSxsbptdO5oe5E}*th%ykhW!Q5J_)*}*-C7J6GgLPkeTy56G#y=AJROAh>KFFMZjv45g0HHoAAub(f`S&oXON;Fnr+HtPX7;`T0A>BxbG;j_c^8DS?28Fzc;dtxa9%RsdZX1q(Zn1m6e?~qq2z^jodoj<1q2!WW~WUkBcn{Q0hjHRQ3;O%g`#Br9B-I{NJr_$PVIb3B!{Sepg+V_sYu|We!%MsPXLrx#n$LPPm^?UAC>B}12kr6Srkab`^b~}eV<(+nU2XtdX5?on12s7&gy*3ZHAf4^Yq4hQev({qup|ddt;<rjL9P&qAaJk|KO+08H+^E{3(Z0z3u<#*cMC_Cy8>gdWv3S@#<xXwjl>wR*z!eCog?ViH^qE{sgBz#OCyRH2>~wc0e~EOdK1nwOmO$KRBDCAtN1Z2i3=@BYoK}GRpwC<tJa(bW4va;{ojVz!VwuW(3x7W6K+nI3BEEswBwwfEy34*Y>8zV2XD7%Y>f6mQY0D13?vB>#VJN1LinoAVRjs7ph1ULX-UjHPIF-z897d9|#J)ckJZ~)&J^ub<IKszlTznN+{BTz06UXI@Dw>EMcL3(O<m_F4L5%8FC-`F2&5(eKxAK%&@8>(%5X^341{u`R2#1NwmIQT!Nm>S~7)@kuOkv33{ImtA?#WXzza&SNQ`G(LRfa#skZoX<K`K5sw2#KLP9%-Lo<vb}52jQP}l!Q~ZkjeEZ!1+HBI~8oc&F)Mk89CydLmD&?^5@heoEMq|5TymjL+s})@#ZBv7qlikqFn`cg)gb4u;mr3%NwO4dv>hYbLlSfya9vwhpkmYDGIiQV^2v=9@GF6EPM5h%)l8;<;bH*_NiUDMmfCssoyMCx@h+IlNBUGur#)Ut-Z#bpkcy%79`N}@e9eBM8Uw8^qri>pqF#F_tG73sD1$gY2vv?tNtWVzk`umo|h#i6H*8}}=NI&`d6-q^ShtW5wR%j`_A)?Fhk+`1QXw`72dk1VG=9L38&{I=Oo(u4g27OUJv@lqvI$&kS6)_Yk4~Vw^;{IL|rW{#^f*fJz!GuVbo_q!sixtns(|h539P#Bg$!o^-v)AjcZU~dsJFbK&?i0CRWwl&|;C{Q#k^^;@i=Y>|u<CZRXql~0|BQ?35S<1$tWP#zcFFUMVfb2oZ9%WQsVbW5XP0T>+wH($?N`!**ZAqp$TQbJ#nF;m4Cu=PIrSI|6eWmV13M$)vKDpRn=wKFj}H9vMx~b56x@T9FjtlvRO9xIY|EryU;=bup?*3<zEez9EYfErh)Ty_hCWd~DCe}gGf;en(6Ru%AChp}U}z^)j0ko%m`fZ5ShXPg-Zk%xz)0U#n{rH(NhrFv2t}(F3H1=Z{3=cirG`3jW*izd^q{9+N^eeC9(R5w5(f$nedKv4;t!&_TO@9zYSRi%lJQG5Ee1Xl-GJ(dL$8{e&8MONUDwTWsYgO0MjOiFGoRvVnsRUqtxV=h?=L1U#hN?$S#N3YVl2fvOWqX2-;f=;h#YGPnrCdIH1NFa{cWnA3+ICA0@2xSJNHGV)K>ZGXq&PA>bz5ya=F!3%+tiiJ$XCxdY`^;+R^j;P>8;~sk_{NoW!xsX?u;opHw4f*<2p}^ccP@cZ(JA0<ggDuhLWzN`2}QZ(ZM3eR&d%*D|qrG~HXLl0m{qq7)4P4nM(q6zB9_%BMS1_-)`Gv(pG9n@AFWEAC^g5KrM;E7xM{J*vEv>;UFt7^j+cFy97s=U42D-T(~S#0%QBo(sfr$1Rly<0Y?nBeA(3rH?@EOEg~=#Hu%gU03c}T{TzvyuP?}U02F6t=HxSoR>{W7>H@(#)ZZeH)aaPan@44Kf23GiWtOi^m@q6M2CRI^Ro&Dt#ynvOqp0aH~sq=6+Q`@7uFWjUP<Z?Wh@^l$#f%iq&uR~^mTfUSt1ELe9&SWuqn%I$5J~|UlK7#q7^akc5o&rW<$(Tw)MRmo#maCC*fbyqcbzAW`fK+B#oQ4<qoorP|c*6<_H4_J87R~+EQ4@`-+~~COUncm|A=)$LKW;Vu^&dd}?#opq0~&=G~2TEvJ1MuFfkC*U%MFlSS=W4&Mm~X-W*q8qEGnqmOK4_P&yDlEo>bS>f}Rn@i0Cv$3oItYrT&DwBP)b*;<l*z2!D30SyahZd^i8=<vaJLe<-1rxbW=0DgtCIv8-g{c<Ltg!H1?6fLn#4+Rj>Q`#A+{216srG6}H$Y*u!`_Pt&&hhF3Xi1;%JKMOpCsl76|Ws9maeQCIE`x4=BI85q>BXs%(*Jj)=dDeFV!@Z;a12@1BS(`G$b@;Zjme_IRKOugZu<tJ21`md=6`ES)zUdm@DBwm28)NtS-Pk1*k44*H0OQ>SBT+*|~M4Cv3MsW%l|7D=~4<d4<Dln`=6{zplVl4RV|qyXIcnO<@E|K2xo3o2TC<V|7aI;8$aQ-CX|bG8BZ_#0aAWO#O*9IG@a3kMINZ78~o}iR@CL?SSD>JYjLfEEhnYnATphI&BG#jQrrM6#9FDqVMP;^hd+ctVDVWThJER@STOul3B?v<qfUl>}8+E+hQ9~cqONnJ5e`#-Sz$8t-&6tkbnfe_I8%D47dKHbXa4>b;d%0H)%G9cCj-z-h$%8)Xtq7b&B$=!BIXM%l=CLYvhvuaE;UkG?)Cqh>IMVH~}bJ8_q!5>gkpg!OiYZnw~i^baj71N)Kp$n~iEtZQvvs87M;TYbWPTEwn{TEc+Rpx=g&q$LU@VcKme=2OG;NZ3QxGgjFI5>#$a&znuGu4HxrmVCk5bO5UvS4q);zxZ(Ww84~02c?l0Kd@Fdm2s>W>1N6Jd5?+=XEk^a(6!77r?;*P!0$SkwK}a=GRn&|Jx!(~HtO0a51qbsNOs;lD)i)mYFyUDpl$XRwqo@{MX`-@q4Fk6`IyepW_8#IV$5}xS9yy<AlSn>`>y?~!z_>ui>ma{<*-8)bJx-{Wh_EE6D@>0uJ8{{YqL|Z^V2H@2aY2s40tu5EjF!h{_AYAc4KRQq0oxbt%t1L>JsK;uED?w;IB|U0fd51Me<5nfzT8}wZvS~e0ul4<g!&paaan=Ubod_e>5VuC>s2I^9Xmo%$6<=AZ>^pIsFd%8=0MW|*!iKzolH>u;ZlBTb@o^B9co4H%QYG}x<@K1(q}vKSlub5%qUbTcGIgoQmOo};D{2XNQ*}xj0W+iY^;#9m{&RgdUP42dQVmoVkmUf2|@!L*QkFy6+yfX8x9IeEIDPO1+w{f3a&vS5E4!t#>lRPj%q=z2IUhm8)e(WUw=gc@6gW4YoD_?j$rSoU98qCg=J{I#qhcURpQzPkxMk9f6I=Rl}$v-=~8x|0?DIg*Jg%1YInu8OkIvi(JafY9nNdHP{3G6+`R&fD<b#gvNN;PUCAyE#SM8*qXtX<X~hQ%jF=pbg>;6|jk&R$T_PCV!R)+ZL<c*4wy6oFdYLbGN96(OeS+5GAmGukDa5<B>V-qaX3BK{5~Wihf`)v=^UQ^b%%F;ZrB1X|Ptpttw&a|Z!T?8b%>ZBF((N>?!{DuLFk*H$sa?H!Im718sKOfyT;;20YuZzL@m6Ju)sl=qcOV{*AOE2dI+ozUqp7Z!{~@J2;)2&ht>e=Ztt*;{F`gX6T2e%`IX%Oa4iHTHf4Pk`4dI4YnE6A^7A5>+OGZLwYa8Tyg%nO$Kn_7j7VY4Aj?0M~3jj{_9HR|;QTdrr9GPD2ScF6^CUzKLFOp))zpoSr<FcWxE2EX0(rri2E(7nz3qs72nrlgx1>@`$YDfM2oM{Hkh!r9ROeqJR^l;sG6{PC%aA}un3K(hoy?XNT&19{<-awdW2fb7xea6^rLr*38O-0L_Q%y>u068BAK%_S+(H)2ez;ztIBaSgQl%Gr=i(kkFI$OG3jjFICl+<1cBEU!?L<b=q_cVOMWU|MYAN;#%S!M<{cy8vOgUpLMyg&{!29%%z&-<1w<#evW2L{9Zz(6uuIG%heDLQ=(J5oO_t&NhT`bJlfzUP9p4WaGl{Z!R<%>%_=0f7?GmyrQ8^QpEfJj}K!y3ecq7!7F30n8|sQ<pw}H?f9T8U7LEEDMRFk=(1sSHT8|<k*7goZ1wt8l9fQJ(C12m;YNC1A{&lxau%vpVim0lW_b34LEsu+?LX(xBbw~lBNYc`A@W9DJLFb()_@-DU8Snh(s#Y%x{K$tp_DQK)&1&wX;lH;dM*WnC2x_lj*cj9I;7x`*lZ`JpwG{z<X*DV&}%35mI)E_sdS@tE%uQ>=b56cl@E_Yb_LzdP%mC;-7QLOg-=mHgG|D!zGJh;>@~eE(agh6rP!LaZ)Sb26xBIk9iTm(wmV2;RTI;G;%h}9jICW<5^srUC+pV^B+U^aP)j&#gS5aMXe<RVe>lcQl-E77yx)eoyO?Ar|@tZD7;OOcjM(mbKqGHOCJ#*`aZQuK7W=jT9c_-3<%^}1*HR;G?Vc=o&;by`{S_$Wn`wCtps!^7;bo?WQ07Pr#3cOzQi(fs{babgR~S#Yn0$<svKx~O}3J1aHJHl7p#GIG+gqEE7bRaHbpOc{WGJ)aC9tUz#@_HLJ#9lPzzvwD1f+%rXQ_d)6C1am2M`oYDE@`|1b^9fx(p?v%g3|8bc!`gM-k-gJ9EW(h5*z9Z=#cZygeb65={twU*~P!!@OCPtw_ECT~<rBCq`wfqvpP^JxgE-9H)34Ze)Kd{jq2v)g|B{`)s1>lemy2c1iSd#0DN=S}>sgb$!j2sCa3*z=%EnrFX{wO@88Cd-wIp10r)MPZNC@~2SY1}2a?2r|GR)BldqS7}VkdtQu7!KZv2aX~Lrs8KG?@8xq8ViMM3Da|d5KEbVy!*}9D=|)%D>ZA)A$mZB$BNMC3_yf_26a%L`-;)ElsI6|O-jrn>!wt918#ua418T}S2$K@+)c_8|B`)hhZZUaPB)_+cQ_K1M?uYO5v(;J1CJoAp$QhRrZL{Tr5E@{AbrU=usUAN&)nl=&I-0`FDZ_I(b#OayH|G8?aP@!p>&q|He&qha6tjD5;*V(hdonfv54>7=6pg1NIISC!<i)9>rO;Wiyielzy%bK6GLwrImXCuFMJ8M2k#^#?isk2y39b^oTuNI!B~PGiCV`HhEB^#(Be#$ua5**|6+ng5U?<;Z{=1zPR1t9?Ik=XmDGP;No7X~iGZ_c4D8gzqQYqiGHQ@Dwje&^_`o3uwPVOt3=GPvz;Or9!2^Ttk{h(awyOu@s=AG=V;uMu3+XjV>PMIBqW!7L*9$RzCg%iw}NS>HEE222N#Iv)IHmYW0OnpHB*W{;L>yxMoETpcJAZ>`+&tUPSN>{q?JEq>0FTtZDza?%OaNZpH&%8kj7}s^ek1L~#P!pzq9W?=_*~lTx6e@3u3$RzSL20&w<A*eKAdSZCsE?IepU=b;SenU-rOieSbt=e;*0~i?^YY7uSy4{P&bJ2Vwy(GTgND|h$XGnO6lHu=fC$n-o`6j@)t;wx)04_0N#1Es?XFpiG{~<)O|$7GT+V#g4Ui?!czrxg+%RI>qC$^y6g5~BpDxR9GQjxyKdtmQzp?MwxB)p>J~}=uzjr6fOOzF6iBx^5X%SnW6syh+2ZiB^W-U}bkwCh?)TA)F31Ji?Azo!LK@>VHGSB#wXzvdjHiORr8-D}LS_?d^FERztk!4X;c`iGTeC_w`Ig(r-?jJ#ul2z$wscNGoXiJ1F3zvsv-k(AO_>lbNV~g8GE0PfHL){A~k*|~UF(PZcRb953=N9PmdBFEV_!RrQlp8QfyAX+?Fyyii17QQ+9x?AqSUf*1q<8~A6Yf<yWB%ee>8=w(D(EAPpX&%92<T$Uf2>_+R99+pF}_WOSzxT_PbNq!c=h4fZ(mauX23!~Y?HtiS86|%`)o?s;h4PwI4CJlv{kK$k3$`ZT4<Bl3tc5YSyjmgrj7#KsNJ>ef?m>R>Ej=%ypV;@<MzDpz#%)TJ7~rpgi0E+Sg)iu=JGsJ6<Njc%E?}}0op|<8Wq>dbd`!J=}V$|(Lpk{VuY*;ZT{VNXe&@f(H2&scG{UK+S<_i+TQ1A!#PT)f<tAB*P$R|>DZaI1)n~)_h)<yL=4DoGZ70AQFi$B$-lnDUw?S{>HUWns~ER&JYE0xbGp6#%U7`I`j?k}E3Ju)`Ginv+XV%yUfksm$y}3S&f-Bw32FaeB^~WS|5i5PjsCpoV<Yc(^FUaj4a06xvYB~U(@BqGKZN9G*Lwi6$_zJ1+oof-1Xw%<nfuhK012!H;#Ak&@b9M6YzeY<F?I?`1;qD_#v1Jpc69R)%FoxrSO?((uHrb55j8zLp#}dICHJ6bbmGQptXs9BI-IG#dk8q0vQnUs-N}-C1_7{rDg8Y`?+sfD#Mf=96nrdMQwXtAAU*2QEL_JXw8~}mj4Gfr8Y(PX5dET3S)VIYS5(}%xVl7Df!)s_R^Jr%13b+cznLDcRk%_aAi66EvvS-a)h|=Wan0Uk_Wi;@>C9!6KcAt>Ln^2Zqq9tdJh>;1PA|53JunbvcHepO*0~n)Ofh06dd7}VTK37|U4Y-^*W4b;w+B$iNrwiub<7!Q#lpKY(&Coyq3A0G#Tp*<a4OjZZEwMyQ4Qi^LUr>ZON;omKvWW&J^W{=1qFPJTM%McAXD8(2sWjP0HMYNexKg@W&Do~`(ccuTqubNTlg7R?=fPX$#X0MXQm+yX(=1&?y->q%SKaYv{|#Tz$Rf%8m3T2hXPa>SdPA7?1ye9Z3@Gb)N%w#z9D;9mxLj`AWj)665$gS*{-?+04w>T6E$c<A54KgcUav)uH$1>KWb1zRu%5Jpe$+mQ$)o&5Ze!Fcb#Zi4vC|+1%&3QgHRYl2~USF0+GVEaFZarzO*vw-Ye-8kLvgrq;0@WuUO)M$Kt?g$HuQJohDLF(N6|-W6?pZmNcx%C5;hFXrC1e6BxoSgC``ve=M&!9!2;RI)eL_nS1pq50x{FIdGdYO&-R-OK%RC8A}z)(SodO8ZEg*1{$ZfS)t$X(hO0e&11YB`Vcb%o^V(5SM3{J3G~wELtt0nd2Mhycj7q@_)i@<>X{<bZ{Vn#*KuNLSx7M-DutZ<6DAP1=EzbrN_iHRQETX$Nwj?ML4~>)s%Zv{BOTNoVy-=tsMFcfZrP<!f}-TbibCmwAUy<roftKxmB_Q6fb6+&n+X6EgOATECv(kmRHKC}MPj{0%Q{EGciKr;GOM6c%LB$zvr=vZ<v+-Z1`fN<l;AU$|KVdxRZdk7I3JU`81eT~Dz=gnC<f|q14z7+Eud_asp1hTB<5q6Uoq?KYF8!}JE32lS~NQF9>HHA*9F-SG`3d<XI9BXsF`ER1ks$?ij&`l64E`Pv{JD;(DKS}Q#PL&E}xXj+o|EVSufc;dUI@o6t)T^+VWBYef->4jJ7l&<tQ!L@KOhJD$FTc;P>xLj4N3AX0s$&Tb2VIFej^CZSnO{Z`cmdyHQ){Y~|CDUTL6zk~_Sskuqah%dEJsJ&iWXgSzobbYcrPGk*QWYLFVv^1ri!k@16l;bp!QPs1Rf6_Y6fUv{@DCV`TzVO>?!-o9<|s1V*-l%sMr$e?@VXv&PqK*YOCg3%)&VZx&qWSW-tZ!1kNDMJhyzNCLOs^imDvEc2T98O;<ukpmyM7UEBd0()CY%Au{CDn&i+@31Lu$AyQNfVMd%rR66P7qQ)ln>y?+2FnpPBy)Dxm$H7A!Ln}T%0OY0a@xXRZSYG8e4`pRCaenS9;*CVRRsCO(!j0e4U@gQ{^G#TgB`?*4!tRJsNtIAU+@-^3K_`ZWk8{But@?FDuZ$pQA;N69&>3sDoSvP_A*a66?y6uLC0q^|Za8CS6td-MD^Gj4*ZCz{g?NPs+fA3HCwWO-#dqKK<wC(zmOtDa5;_i~=A!abOppU&*MTSKKHZOH76$8_*|7w!CQrG@bx5BqHZMZ-!|P$ag?O*T?Ln6h`z1s-9z+pLN_q%XOJpS^L5qEnb%}Nm=dcORQQhP)-K1ss`*~0r;X0i3(IyrhuYs#_Bk<X`P22nUfnu^jNYd;`pIiQ>idKVDw~q@uC0lv8we0GBBYoV`3mW#(4!;i1GlX{TNc9Dn$sW^G{GOj4fD~^D9KqOkvrP08sbuc9jflK(RJ$q#QrpEVm>&+f=7#bn%k-*sC=y&xGe%)awa|+gK_=<sZuoEujCPzpkNb>S&~NaDUQf&tV2&Rf#I^ira|uy+#$8NTu9x8rjv>HW1BNCZ4!J#;^2ne!Gelj}>@p+DTS0UB6s1T%yE=%?*0B%6{Sv+!ok3j&<-7&iOM~4-&qpp?2zQ+3PirbV%~V*i}^`tfPW=D)AZwtK61X0~=$DB${5UI1vFBuEfV`l5(p`6_#g1==s5@^TF!gzN9$AOZOT)L!NS{pQ)^yGl22&2M)A~W|U%9dEn#M5lUvd>!(Vg{WGlP$sO_#If@B)iAqw*_3BagNuYF(Hva%D>wNZYyYcc+4Zf>xY3G>_!=9uZ)Mh)Iv{X30z%QxK7oJND4qbdB0hi-^HE+hOSH<0w49V1#RI-ubeS!$1*rM@T+YS3&R#mdNUKM3YkK-76NJ87BY`A7<7v2pE5F^39y8RV5eUkDlmM&v1t*TIQ)biy?B7|5W_m+ahECB(R6sJ#gv=C&)+^Ywu2C=vuINoMlvp4Q`RzkgOc3mQ4nGNh#Rn(Zgo&P#ozVY25^Q<LbhUGhBI|we!ZxLQZD?I}m)d(;hJ-@W+QKPgL@MsxXY176n0K8f_1ydp2wPAltC!d^jGT#)cvZ5{;;f6*kbbhtMKiHgogr7)M^H`{m!m6k2CBfAq&NxgEkE-!sVQ%8ZysHtFTB^mOM`jY`*v;~c2}QC*Q?g<&Ycrb@r^I&3x^7CU?4}5xOkW3<U1^2I(pTQ4v@GMpRQ>8O0r7Kf!zX$^hOap~<I*yZr>GkbFAB|xdZL*W4NoWCQq*&$T`xlzrY3q5CRg&>C)$Z}Nf}Z#B!`1jeivZ_gxtb~QnWymL!~Jnc<;sOX32vMLbs|OaOJc}&P>T1Kyy&=+ItAPZYXo7^indRkPiR5Dd{dUQ{Pi+ZSVeEXp_Ia1edmxEU=i{u?vYHQFJ-hX)@ClWY=EEF*HEktocj(e6L8_l09Yf=<F{G@_y@$aa2f3D+uWmTx@|$r%vcTynRfviL=!b6GgX7yo^_!ry-Ib@{aO6t%$VxVse~591nJyRP~cxbY=2h-7_Y=40S%g5HSxpBYSP%b-7)_pY8Iiz%T>v{^X#FG^VopR9FZm>yg2T2R)3Zo42{+>ah>u#M&(rxx-D3RG0r7`n@RxZxe+Zycz49CJ3^VVF+51zA$Vo_dX#A&D1^k=d$#~KuR8zNx<oR3i$4xK7aO`gHx^A?hm~l?{9^GT0||VI>ZdFcuC5${0i>ErDx2GP`i>`8&&?Xlokb$Y^J>z)#r&&bXFtl!=xN{zfPP(G~2Yja>BRkX%3;=#g~8d)n#(=r+V}sZhUyO+W9)?bEJ^N1`mnchD^w$=%XYW+|Ed;e~id!na_=Hq-0hz8G7x!es<2&<$6eqxKg@5IsAPDXE=XHeJ{{AMFq49t~xA{hUs(tIV6;aOJ3zJdN3`>EN1HC2BL%Ui|ae4<*HY)!MZp4_O+MA0Xt|H0r^-i8YKObdvA=EsB9B-5ND-}QHrZMhctc*`Hr9w6?hlE#pL*va{j7VMrn~%hS>Y(bbo9+7y?LOZ(z_8$Fb6XV`4^vo0s$4AZn+Nv?@MsTOcP-7vSUwwngPib4wxo?K^e3#tqYgBl|eCDVvX8I!Nn}cY{-T_Q@elNh1~S3|9T@6U$e(>to?|-5bxJcjM&Q!ONq};oG^hI7;(bRML`ySpn89G?zdLP1s>H1E-mUz{6yi7HKc>T7qwUUttO!Qazmc<uFf!3Pf(yWry1cnKi;t5_DL4RLSIMAW2Otq-{hz?+JkFCA;{$&>bpuy{)X&*^-19FFJ-y0fG+Ibf?<2iSfMSgf>Ku6=^$CfsoSFi2~)X%9YVYB9Qf5bMTW(T1tJVRT}wJyNVn$jUHG(0gTTm(o7MEW9nLl%Dj&v6$xdbf$W;SaB>T&r_@)4D@Ns4!2HBm;H*46>4HJv>}|EaOymJwhLjX(>MLR27MezR!H-#>D<Y5Yx+g3BZU+2Tr1KmVMfnv4QK%BL)J6cpOx));=EuJ+hMl9xG&R%7$19@0RU|_pBV~XBR-1wd%60MUewUpa6rNOm@@Ic8nsE<1zhan1R}PikFR>KU6y0+u#&@r+XV1&EH}2B-yO?c7-}o^hpB{hvPy(n;*vvg&!zhGDB@!L2QihkV!BxGI)^&FwpcwlHdM)l7g|D>iHJ6v@`=^ERSv8#GR|Y_8m;6%(Ok7nSo&b&aZe38@AwTxK#`gMul`0z1G4hF<1YgGgUN(JaR6$sQERLM>?+WBW5ThF%2mq%ESZ~DQTu1d~-iV7pkFXz6n;}W<3=5Q#dx3L^Nwa_hl(&q>5LmsYX2rtS<Z}eNIM}I&6IsDQt3tT4xUw!Z;dCe;L|j7X>seF?MtKv$YsOX+Vwhf=g6TCoveFU|QP_h>9zM4##(Z8gC%h$MLsgUu;!Ezeb~QB-8}Izx+>1-e$46#j=MuBzhbhz&I>h9<$ZfEJ$0T&6uf<QjD-AAIiJzsdFpm1B8LF&|fZUze(-~Q78|u)Eu_An7L1ST@mlhh?WfUkt0Di-xO83&zB+fXPi|2U7#*|g8s?ZAF^p5Y53E)X79@@b2nN#;qw8oa{n!Wzz1H;}`YmqVF2GLVIJTDVMV=b#9zS47f20)<a<<wjb<8J_G%$C}sSZTc+@;ZuP>4a*=>tC{G+~&K7igVlk=2a8agFn`7*bc5+n{~SHvx-J60`Aaz07a7B*i@V&rNFK}9lJhUaSH3FB}avmDhx={iS9DP&=kNj9Nlmk(qDi7;m7a({_V@#H5JDURhATf01$KYdGZZ@j`hgQh7x3oce@JdIBhXmnSko2_VrUZ5-s%#5glu}KH-kxMy)1erw~pNcvqr$O8fh2V_Aatk|5%)+7#+6^Kem30`V`vGngQlgbVOG{ZFmcK~cxcR_Nz%x=s@;_;v;1btq(H9UgD6G{k~|Ji{o0g=xW8R}tD>EOy1XEk1%kB`GFCg*t8{D&doOfvIP+fuBHn3UF8sIsfX<!QhK<;Uh=}Lzw|{y6pip=~4KaV`yTQBePtXV4~~82LZH!-ZRvzWAbX<rS&Hm5yreMtM#|K&oO{BowUBFEbaN}P-+aWK#J*c`{BFfq;9W9w9b;+^XG^C+;KmDCD>5Hhi7ba-E9?SD(HC#L3{nqhs}#6%Gj%an9M<W|E<eMPuu5wem->F;;xm=fQ*ShT>cn-l)VW_sR%#*bxm~yl+HR<hnp9M82d<C$F=R{E>ZD*J7rG>B5Yq{n-x$olv67}utz6<$#XA9NUQMfSQOz#8({n$<yYP_as;KVaG_caP=)1F8S#*cVD!r;0)Ht6<aF!0rqdh<4l5K?KvvSRD;*?@7$!oR^pE-rO}|-dIpr$UxgkY{N&(@89W3%V3;ff|Wh^Js%Q0wr&Mm81#c4vtV@`pFo4{@E(uZ0a;94p9H+?}xEp`*13JiBv>t>tgvivSTSQDJ7t1eqknMh<}ckng<AHRk(4<_&fAqd2}`gNp_H2k6(m||+q%k;6fOu6SqY#)FVJs$1)oJ=ydbt3cO<)`-_Ucw(QSNikQN{jaR<IB$^RS^B>3qn83v+DUV?OY<h0h`}#wmF^>8#BC}xPO8vX6&+m&2OAv0i2G<y1a9@-I?=%Nd16JxzTm_XPa^m`fp|e*E#DGys0q#>1KM}l6?Kgo}=ATgdu!HTBvp`^0cv?Gyh-V%;~*>ijClP7p&V$+eu&lc5Kc|tA6p#f1c<3^l^tzpTwRvLbR_n!SgrlW4Z8Li3J1N>p+0s(D}DLw&djB|NO&G??2Du%W2_MbNTgee>)z3@rs@o(Apm#l{7~I#O?E6Gx){%4_}9pR0-*Ky`siG{mF;l6%s6^t%gsL4|u-K#PebC%<DfDU1kYxV+CLK!P|LH=?ZTrZCE1P`Qjru!;4=(E&0vn?WiH;vYv4%fp4Qqf!Yo-*F}f~b8D?yk4Qk4WUfOD)_v)5wOJDz|41lSkvF{hAanjXW}xR^g!-t2xOALlJ;cN>Ew*2r=6zwB+4}|nl=WZFwVkx)T@c2yFD97bi4$+YdC7e1jaCCi6Ca{bsJO|5k{8-FLChx<5M=b5oi?G2j55X2T((n2B|Higijs|WykQC=9i<yPbq*?#9HRPx{t#ECB7uwg0k1DS0Z?8Q2c`QwP141ERI1Mo(3qiRQ6Q1?BTwr0eRhRpIwlwCIchv${yo&AtMf6p8D=ie(;M$e$-54XcFQ5|jgfLOCXaZCvYg)jgP$^IED}BQryNT4w*RAJTkva~B+A9=DSC~?tCuC(hCpmtJ&Jvwy!0(4IvQvD6P)%Co73yj{JXQ+0o{Nwacs2KawX~f;B1bDjC8OaR3D>`^kuuqECb+{pL|)<E&Z*G2e97*Q)JMa5!lU*EpJ5Pc(8)0k|5s$Zala);hP?VDcb2T6M6<)LJ@@z1XXaYv$pOHnB$az2-zNAs3K7aP4*MiL|dr%URXk$At?0Tv8F3j|Eu5CwGSEm9!gy*p-2mcGe>FjP?NQ=goXM=fAuc7OjD|6NLfW~ikYwbY*cHRg;htSvDv^A)`U9p&5v7?Xnni51U;LzWC|f8U!eLD^gbI_4O@ZG-v27D@&_WKeHIao2bMY0w)XrY9tVtm0@x|~X=Om{QUt-Gu<Pfh_!as2_PYVJ*`&!ec<qCz&G@2D7?)vH%3<B(SEx9R#&*Sc>&9VLE4o73rUo@9yP=s|&zw3569OJCljJdLujs_o<2yAckFGd9I)KC=%h6(TKpP_wuCCT)suB^1PAi5aAGzq}jAH^61IQ`?4{|qm{ZQ2qxs-a=s8W563x9Usa7w}P>O4;Km3^K&@Ol-#@D!v>89#1d_R05T6qI5L@YpYB@j~cWpS=6^_brJLI|9?M2m0fXe)9Dzl#1>Sqi<5J&{B9qM3><saXq)us^L)g4%kA>D+gwvr>2%X7vLWa`l5VjVX#bfz{-p(VklA`5N-d({k<eiIkFA~Il|6^36U&4`3x!+E1rv|_rm!&;>&H4*Np3Duh(7O5GJj6TnSU$Cvv~aYPkx*{dS!t2kI^tK`(M))$L}{GFzek85h+dIt^}EpKQSFlII!2@U{Bdf?ju1RW#SnF4M%f+kwH_ucQU9@za};XRd#Wqb0W((3b~t>M<55N)WpSc1FZyE$X;8V}t-69r)*sN-eJ`xCbd=t}HjG#_b!~mPx<B1n9y-{d9<Yr<kf(q|ZnYm5#p*eWH9&&S`aLp!f`-WdV9WB;mHf&`zir5$tR*mpBTrYC-nBYu*`wk-n`q<(MXuP;_q*idHQW>LGmjRh$?~4RzwoI5cYLK~KGu-kh>L?)*$74ip^v$n#LdA4GMxNZd%(rWKqd<Ckh$416ZK0o4(QUNtqFPecE^uAAjjkAy^wHk8F@KE=~C<=_}vnaq{mUrbzzHFxr}-qPO1Sc-L)yeWpiAv<&tIo1+1&)7z3;Cb2m+f+Rl&IQv2qO;w0?u$&Rt@72;He>zOd8aJpa;vSFr-_Yw@^<F+K7HS`qv!dd5Pf-5ce(#KiDR47_8NabsYcGSxjg*oF??C>7AxWfV1eCVrKuv6`qU-fy1uRY@+2CsWn%May0=axgM^VpDH;GAeuDKV&gs3BPj{y9+rT|$rx8dtktF_B+{aiUp2B$-cMy}MY(LOI+#>|Mx&Phy_4%R`07EkI@^!7l0#Vy>1LdK2$r;{AW9~=EB2eiP&6fqJ>dj!+gS%Em%{4u*FD_lzmEue5wRz#?Wm6KqVcMo~fpEo*nL=-zwUqCV?y{1S1@Rlbj&U=sA<*#rtb!qG9T5!^B-Xr5|9(b2PlDuyk;SxElDa_|%SQ?@-AD`RjwmvHoepD`Ho|@$G}H#%$uhUG)O^&JM9he2{mZ)@oC%7#5A%<0eeXt9d1qxs_}BF4%xtNd{PGS7;igTvgRB}<^CqS+!r;J8l4n`86xQ*+qF%O%PG2Xc7N5#7dM$!j5TOm8+T1lr<aDEXcVk_-X<r7X^ZLRybVWpDQE8ULcLGA107Gg9GyBq5BO8akujHF#amr{`xVq(5QnR3IEGqyj*?)}6WZ!IE>moXK_UjM;7GBq(Vd}U<Xyw+<ISC-ZM4Xek4K|KR0fS{>s>LcREPNL!tx6gHKYL%Z+(wcl{Vv~`2N574@~EAL^|sl}XlzDfIMMd~-{Mmf1W;As;qDQckb1V)tPeCc1!QIAPlShudmJ;~uRc<f<sMdqNtISZx&dI&POn}}cuv+URqQL>jvS9K_DN!X5LE5>u5?Azz-d&QHa~Sklw92YZ_ZVzN!_H|`oc^@8E&O@snk1kj|3Ps^rK7{<Q(WKfvI!JsW9)1!X=Jc>cp}S8sV2x?3o(AV8pBd3c^{6`B&<-pgbvRp8x|WFsP)Ye@6kiRs%g*PKXohjd8%1BY0e%HMOA5OtRo0a?DAvd?J!Og(b*3+f*Ih76E8i>>B_-_|=#fII57N*+MTA)0Y+;_!m}BeIW;)TfOGJ7hufbEM%KW<hhFF2aJy5L5*W~xj6C^xq&Sd%6jU2w<3PPfUxBh{Z2|+rlSkG&f?!!__!3Y19A>lJHN9v*wf4Vm`+ri(VuUXG+Pi`hf+Z|d5_PesqYlYT*{fD-s0@FMG~5$SF+FYu-Z6Khh9`aYpldZ)=Y<2Nm|iu>P(lHtuj)G;YPYq+~`l^`h)aFxV1DkGUh*Axwt_$CO@!dOwP8PKz^<bXCRUHv{;ISZTBbLa$4l-%or3>uR!zLEXVV94c_=8gHYJd+rbJ_TX0eM%YFujE)%5jxyQG29e*7Qabq6dR#me`SZ$7Bb>ty<fL&K$9Jq%F0^}U8`LOppfXT-cj?3R?e3R?vCB1dwTfx&sD)sUopx?#L=VkI{b%|e$4xiq9U)<#o&;sWVLSU#H{zJ1h_8^ZtBJ4H5c&BhEf5GHxXYvEa!yYC)tHWiJY;X<{$+R&}LzvOQX{Z-5QO|Xp74+b-j}>ha*`wq7KW7;W2fogO{L9y^oD$#Tq<s`MVTpDerZJhFxa>_)W^LLui5h0(f*d73lJ0OYS{|F(yJ!G$$!V0NrJ!ih4j?!6XslGW<XN^z)A414o+jdH47pME<>oq%`_BUsh?r+5?YvRvmtl^kYx#)xaAb2>uOgZ3ScQt(6jPjvYj_4|5B(x^6q>fi&JV?Y(4==ET*@yk?bB6!hianxGDZVO_e_OS`W@UnR(GJ389<fl;W|q`mFfhFbSb%*6g&c9G>AWCMTn%u9O(cY*=3OGJy}UyqEOlgdZ{6^KzvVP=rlsxU55<^MVOYIbD}7+`FB2<gxaxe!imFJOK+iCTTtLZ`9#b{+4k_)U$ISjXy@eE=d4anuy@ohR_m3rL3CHi@VWvhaczUhB^o)-WtYy%CL(Zpp^6Xa^3jHDGecejd&P-OU5*K8mgUw?XKxuOVC+Wj$N|O`n+oKzGqcoP$pR0>4S7zZ221{F#oG&vm>iCUbcQumbF(}fA{gAk?7U*^Lpy!88!$?EnJ?i-B@gL+g4W|8ozSpe#JjfY??VN2$~XXt(kT%^b3o#G=JG~nG{k_VPV`|<(%=b}<eZhlC`fS40I%fI?KG@5;jL{jVs<yFUA=iZ!-mxe;f(-S`Rdsk5!GJ2g-kIl$@p`J;_>|Uhi2$lvJTItVqpG<w5byVUQb=Bb47@+XpF|X0U;-ovaQYO8E!ZM!L<LE+ep)pr#Q3QpK4Yw;U8OK88Tbj5bi6j@1%W%b(YwI25>#c<;2YrK<D@z^ALMc`I%6sw*^bBsKvw%1MII-O!@Z}a4;?#TDmeyxoL~R=-FlP-8dk`Y__>RW?2@`UZHl>&(E1=z>GRb#DHmUf+we3_mTyvdOTd(P)&g&ZNFDf62F<O)z=#c6YZdv%D&GSyKPdcgv_ZBdvmG@Bnp`GaR5YMq!Qg(UB%!#;urymKqIZ4R<rnpY@oB{=+&qSJ3<KxmM8+L^dMJzNXI>mpD?-EW6b0J^H0t)2m34PBmz0i7&Zc&omVGYn(tgs5DbPnnSqqEa0vOmrRa<`j8y&Pvo=bS&>OWs`ko6iJwy;7ubQgjY90>uU;^6RzP$gL4N<iq;W4vKy8w>qW6qx`HZTJar~ZQeZenGxGRY%Ia~9G=BZXJxt%89O$)rW!b84`xkT^YudnRvM2Kifg0V6mSTGwG>KC60Vr`q@h8l>^^xGmLEZ~LK}B@O<2Ql@CZ(q4GPJoCfXrpO~}GbFOFW)?H-$UP_`0<z+cK%Zqd3$I&}tTZpFn&ha()rh6Y`>#8?>=7*~r`J=v6FURueII3idmmgXUsZ)iVW%)lt>X_JM{Xgn)Jvs}ME;UXW=e=ZuuKcm8!o>L6K7T{b35%Ja`4JLmy`AbZq0YhoTL{4EWH^i-CZ=xk4DZW+=0*n7|&t^c0D8e&HoHF!qM}Afg`2#ikf1Ew#?hCOUHrcV*q*y^+==ho|3?6pztw4-i?>HlLNPP2z^8r=$F*s`SMvBnkG}V7!b&{3VH@KX(r<@>4icZ%Y7NzzpSwm(4k=X_zB1exl>OqU$T6OW#&})O*RNpD3D^5;ApBGXnIYyl4@|I6c`q)Om{RK|B5Trcd#}UHG5Su17bKjb~j*=$ata0<R{z&Fh7(gT;<G<qSrL@@(r<@iL6?Y1@IrHVLAP`Qc3m~DM({zq-1m&G+7_m?wXVW6s!XvzVg-~VJK-&r>oX-i)ZYm3>{$gduCWi6(e%&uSn+;x0&B;fQtH)Dcj)7xMN9m^fPPf$6tT_;H&=NT6$2k6zpbtDSKM5pG%Sh)YXB;ZGd4O#7Fb&_qq1V?!;udQqjK`yrC%Hv0DC=5Zqw?Q8z?J3uFr7G5RWvX?f3!aVe6N&lWDIVhYX4#reH_jzUbrN-U+hWzi?N)p7VvTs7V3iruBQs!_t3$8&7;9248l_ybXc6a%N-yeEfnQCr<mqbbWeh6`?+H*j>922_r77$&9WR)Zc4m$<}(TrhbBl0RDD)N($5`R&*IY;_j0+3aLR<g8;6ZL{TrkY>OB>Lz?Vf*!v*=&@K<9pzx=wc)w7I=mgY8^One%l-PpFaP}d59)35_+(1fJvaGBH2pmp8$j3+b@C`0Pe*cEHzdiysiCFNS+TrM;yA_>PLOiH76q1%gA_$3PUW@c#BCMf=Z>MTlD1q5SiB@ppe!?iTAwTO1e-(dAvoZ6(sZ=`6jOtpe4F|2R$34u;!tuhmZuvN3cEJPLUz-zkPH-I7>(4!H_Zz;ez0*VkwM?5HgNJ-Q7*sLs6}T!p^$Jn<MRjQdfv4xniub6Z55}ejM+9QXT)qVwIzey*w~s&E{|ZwL<LLA!Px~-KqGBb#m1QWf&i}Bg>J1+q8+dhv`&Jwp$2|Nizg^u>Avq6l+%6*9v%55ab9?qm8ogef93#E;JB_6evFJRLQR<dbu<H*G9#xjQ>wfvA;4bEhNamKj-S%dffO3Eqdp?Fem@h_S!pIKmI52K&8aXeTIW_|&C4$rmPC2$b-p!t2m5;KKWS?HiHyZ-m!cgX6(WM-*)y`q2JLxCH$6cfN%Br>Y7b2;(rA7anwd?f;&SG@E`S`~CT<L|JrSUzd_;|IiSL)<r;HfB{$DF~%}@4S8aEmz#Yg{!<@fFcj6}P?EXk=KH7#O`6Hw|>SWsN8XuU$U5D9hrM@<TAD<Pf3NLE+bMG(CWt7&I^O0<)QO^?CnfX%Z3)~khns~<82&|hVNp1hWQM1J=B_WVU|5BEn<m}F=ig`_shfVLFK5}-UJ^ZpVNy{F_apIbd#6nTWK9_mFv8}>T69cx&n&h50T%=7;9`*y(hLYfr&yR-*jk`f^jJz)%GpYFj1yggz*mpFHR`bT*Me#YBFG-ICP_~Nb;KPucKZJg^&A4uF{I)1DyXP_uGSs34R!UPg4YLW?~3SNCU_S@HVf*FAjG_Xkmiz}R;igz{z>2S<mAr_RBCfe#%#Fe2=I4zVz?1iq9pA0?n38<q)Hfmn&dYYGXSo%CiDkEg^@VMD7JaEX4>JFN92|~pT3Cb%;jk*0CsV1!I<;t77Y6G-EC>j;l;J6AhO6rdYFFMH1tQa9Hpv}Mg4sE5WD9*y5Xs2wMvZ@VDukC$~Hk_kdDte_%kvbG)?B3dYFU~L#^s!4t#H>R=3g18ZpI_szzkU7Nmv3J!pl#z#y8i8ZD!u*7GvRan%WKV);vHj-9<)8}%4Ah9?)ryht_e`Hc+k<NvOgGHqut^^AQ4`y&jB5qJ-?erqyi-tc0-cQ%tMw=>KkhvB=@?V@vt+@@NKjWHD=3r#bc29M4bw>zG{$771#}@Z92`CsA`udr`S+HCf_KU(b``}`wlVnd_9YGfGsE|j#n5_#KRL>a9UB44SGf=Zmh<-RV%8~_tf|K04Gxh^9kvkEP-cbeA_|N-xKuSu;n~_?Uf3cV@Z=jnv^2iQ8#7b4>q9;E|D>+V$NDgAtXUGh)R$>SC_6Rv2lTP$&3QKzjq_Rvzv7!)1$OXFe+0zcLga`&J?7IW9sm&*{;mKO&E=wxqtHKGjwza7TPc%%T&XYTjA(bRhyRqqfKVFn<q$}s~69d4`woD?69N&PEOPU9a%nl_Ef$rfSye{G_b8>hDh-V?}muqT=q8fwS6KQN4=Fw_C4D>Z)adXT>htSDrBh#pW&dAJnZ3r1M(A?E-w7TSUsj5kC0eOd-wyQ1b(01`ei1MP2gcYLb<dNlcMnRt=?lqRLS!g0%xWn=4fdV={m5H@XC@=XS7+_uh9R&ye~{?i%!!{VPH9rhV?6S^JY`ZrKE2o+S(gJg>?}ZQu*Oc9>v!6MEA9;#{g(YzDz`oq|m2DV3!<*GRSp&tSUYYs=g|ij!VFj;yvX?tOK$AklNOXf^bOAtS$L7PtSuA5=zWCd=ZEgzQuq9+4Z$>N%vk!S$I@=zaT~fZhF<%4LVXBV(i%X6|QM=-c%#WpwcTkh}DvYm|Ri@v83@?2W5Gs@Y~;SVk69JnQ`wjszmbpL*?vYj@G6ilE<>|HWCMBi>1Hhs4i9(yB0Sh1C3ML#L+jMVTSzA<}p4FYshQ?Pq?c&nf5KE1jp!o^X>|rRvR|WgLuvZ{!>Tzd8VB62ZibG_)CO@h3N620>I>-Frjs7jsP@k-p;})YQkKzW0ns-s09~8EZu|Ri1c)an5(=bI&ij#T6QUv%7Zz`P=G85A44$6i6v5sASRvru~xzj9RQsRK0Zf0=GxMz0twe-#L9-2NsT1gw3DS|Rsq7w1IAL3QEmj~^v9BYr@ze<yEB*n;jN|LrZRrs5lQ`m_<JdVq~rvOfjZm(l9gmj6&vtUJVJ$-d#ui@-ZmSh%4At5)R|K=M2CbUIta*hAsLzKgv_8uL~A*wO&7X7wPKF9>AvV5MOyq<om@FI+f<@w9>ymnoOWthSk^IhN5YLwkRm^Uj9T74pwOOMb<vsw?Cwdi8IEZ%^S``13jF@FNjU{8->haNYs)fq1AbrCJ1o9FYPZ_qT{l34&Q?Ah>D>hi9Jy(_=`x?(QilI;U(OkAlqYqyl{$AVVhg+HJPa$sK5972|Id&i;|Ke~%d8$=hFLnR#-hkf+1(2@0@$qK233@^zAs8th-0k|pfc=ZbYJ9j$E>k{=wX*Mm`7N=q-9<7wzTAQTlsiNgki`-CH<>W$(*iW1h3oVeD@NL#xqotf=*f9eQgM`t(ftZ6#7wddn(4lR>Jcn`9)&d#%LcnK}g$^e1<*F2KRmTuxVGz4WK&-A*-O|I#2=bW2whffo32SY<b8~CEF3H=7GD0_3Kz`I;rL2>-?fqDi0yweP#DnGjvprW9U_a_<-25J7?3nE?fXem>3>kR-jNnN8TGJ45R>1XQ2$xP~&DLZjdFb1lGmVlgoaYbXDPZ<611Sj;8AdJ`Njc(uPQwU?1e&#3U8y)4xBLzFl4U9$pq@9DPx81H1V0N=CJ_;zr?QUosR~X+Ftr$h%fL;|U-`B68mIs+Ud&3G*gxAVhzlz#7XetmCd(23;a-_Jcd5IOt%uM75!n2uUuuN=92#jh@4z>jlV&&?hPhK)EtwAPp@&=W#{md`5XWmc)oSTWCsDLVX8}kxcJ8^grIJx;h}e5=t&6lc8fYS0HyN&rDiuA?Q=-`bYJ9!d+p#dUaX6LU_!Sik$|0b-8X=$-o8_Yt!bt@zc$67oxLGHE~84FA07<AZd9fyw*ZmPl(%QM2SZFv9!;k>ks<T8tR~qLP>|cCvE8*em~Z9sCGSZ+ikwrsQM9s!41cbU2Sax$%<uGiP0~9rHAv|)r)wpkW|w$u_D|0SjaH`hz*V#&CM$Ni8pXtsNOi%!ArO#$6!535~3!|sk3FT*E~`I$+KQp(}?sA6}(1?Hy>E#wv-vz7+adqbRgnH<WIQj9RnQYR+SnkuOT1Z0~;NE!b9k8U($QwxV&b@kf+?~XDX}K3=nwyfdi$W8BokB4}AVPqQp$U{8T~F-#IHU?vRICoS1BuK$1%CQO~*v0)=z5i3aF#&S&4Y=PnP`=vvkF>OAvd#FDg=v{|br^%71V@bU8bvTun|pi5pP%yFEr=9QN9s(6@^A(@JfO0+S&PY_`g>n~p2x?xw#P$jEltD@`Zbt;Aekx&*X8<!c%fe*uCzep~xZX?CblUzf4u8Noon<~m1wN81F^dAP~-c$USB_QCE;=K_aMFWYLdw77V{)*dylWE2kbK`Dj5bAZaYlw_xHn3V%(L(Ze{&}=~<GVxVSxdeQ%Xh|h5L^V`>Shsj@{C1P>u%|&>7_-FT4QQ~Yz8}#3S6xg<-pV)cg@Q`lE)V(dCa$f!co+<B0R(h9_M2d{xRn48vH~8yJLYt%8;J2b41$}@tk4eb5!U4##j?C=5wv*sHG4rDq?2O8@oqdac__WWJ(6+WgTR5;*>y6SwoG=g58_XlWF2Wkd@*omX`4@?XWUFOrceW3H+X0(LK@NG2Fn>8JB`Oo_cLOyeJVTYIkPxF+6#6fv49>ab5;2Ou6$eO<BonpJ>9#Wnc(KSnPD>Q352(!gW#f5|d>Bn$LmPT%28&8QAo33(|lKrPZFyM8W~@2F0qqhoI|*_S}?SN+$8q>D+FrrHi!FH)mRVpuZMs;2$r+ZMaDmSWMj5{X=Lb8f$eb$aDqSzzR8r2AVEwCd_`PR&2MD1!ME*>@N%Qe(P0lgc7CjK>7q%f8Ell6G{soACqk2Y_-I^(8Yk4;i>a9M65&JQJ!5CQ7vCgj#Fggu}!nd{A44lOo6L=#-x{_PTv>$;DJPBukD9!SC+6oyZ$QlhJkl~awtQZFj;*nEa8$Bz+l9K9>$Zl+uU*W*oSnp+Vv2*!%Z1ew{tfXb5nj@nT*4jUnj#fv!q91SUv8|MjnX_F~*R`D-zr`zu9{CNFOTu&B1x_?RwVh=kZ>2q(zj0z#HcE#1SLU{VLe%mYy-kh;}7mG^(*<X&MSv*G#7?s)Q4H;S9p+bCw*VyG~p})X}uBaMJwNQ};o)fiJY^>$v1HOZ8|y+|cl7wexG<T#@qsnlgV(8>HwRB+AN8pAz*<5y>X=cJa-FOilyij9nJW&Uw0AVrUWYNyj6nB_5FoF5gjK^z=<pO{#*E49jp~UR!?-Nuc2>Qn_;+jMp=JmioAXj$i!Z`i^Ni$yKbM9*z2W?PYPA4BACNk(KN4NYCKj8>85fZTt-as&p}Oy)tXI^Oa9SBrxZ`ed74larvr<W3*a9hI->K`S#edH?)Jm9>63a&Jv~n#^h)O$1CT#K^RUSX@&l6YY-=|>;B|uok`J0#A5xdF3Y$vTBKf|-!)~E(Mtr$;qkI-s$f1jL@CLL;vK+X#(sPD>b86?+?IRe`SY@uJR>*`$y}<PJ1D5G*VTXuRA`}71duLa1knt8W;W3sCX<~=)rP11zEyjryY7%`$jnErJl!S`cTs;CZlGgAc>%d|I@_rF$I;+pnkGQocy`_s02xSjop%{ARQq|0i_|*|Ni(@9#4*(bI#kn_Y1eKh=Y<@!A#w^v+lvVVil(*_0Iw=nMz_FE)^p9fPA+MweVt+~@~L(eePS9bFxVfA&wyB_h^jF~DnoYN=VFR9u~3(F-A{On2th;YtHKp<^6@J_-4*mDkEXfc;X8X<tuM2nPnRKWBs4XNu#pK(n!Mo0gx5@@{ZgNQ=$@?fyBU32HEQQ%ql$Ss6H+R5W7@<zn0Na<f%)-ot3&7HEZxrNWZ&Y{D$@%dJM;n<UxGBmHGuWF%T5W(@hLy&t1k`PjB?m%6@xOmPN?d9sk1MArJfTnzG-bacMiGUxuW9lS+?<f-@~L~^Z2iCC6?Fd)@|GRMX5L{BIu}jGSYFasP6$-x7~%<TkId`wYYD<Tq(#kx0lbi4-4b75S!#z25V`T{8L5&T;U8ap!M}(4WI3h?|6==o&T#~W<=@7Z+0Z4FaGzkKsy8TU~pI*Iqz93G~9uR+^8-9>PsL@qt3^53}0@(aB19;q9c$PlETh#06DoAIH!X&;ToV#Wjux;&^2`)7PcPm5$NJzrxr$J1qXcxVM^i(pV0Ku>6;*e3_^j<>L*}*V?vtD*lI#9(kn_ZMPo;JS&|wGdk_hz=We~YDb~yY@5#DQ_;Ep=$i3Dw22a>{m+$6QR7zkyw)b@|F-xGA(juXUO0FE-CK7n<c&<3K_^EfL!Nn@MuC(yQsn|3_mB<Ll-8p*BI-a(n4$T-VVi6XN6~=iftXQ&R0@NBFRl1i}#~bQuxm|JbWQbLjNWn|o@jWt$I4NI4%T<0m)8h-p*fQm>^ItwO{+w9W$5eKg@iyb(d7Tg%YgzdBN(1E;kbGX3Q*%9xKLMoGmZze;X1yG89K|p_`t&Kjr}Zz{Gj8+UL&e){e|OXbRosttqq0N6YhIu3`wY>DAm9$Y2LO`n#-`#DDTNm0)3NJR6{oO%T5@JLL193WPLzomW2Qij;arC6kpAo6zy0->|M|<;k83K987dPgwgBjs&F9Itz&X|<Gn+V&sl@Fnoxo{{$;t#&^|UWS!g*(@n}(=Q%k>F&4EHHDyK4&J6d`k6+Mp}de6_JGNqE`h;jY@0#w_!2fhK|Y7qAyh%1grYKTrQlYjseL@v;>9{!O=Of`D&VGF^v4M%Ll=_?3oO@K0xqM6fU|vg#^Adx&6HjN9TP2o93!GN|-(+x$uRBwk?Z8ByRTkgEHfghS51`g1U{B3$^0lEFA-z`kvJ08M%nzUCNrnB~YU7bXno`tU&jZE*Dr#pjs3T6byv2}aZ<ughxvt?qLS@Jc7GFDm7Fc{-FDgDa47dfa;WE;*^&s}ZfU1bcpe*!PP2<txF45>7Q^o9kgK`%>Y`LkimYJD)Z$mZ(Xu{$Vl)<^8vYk6yOV`TBb3`l;QJ&A^O_KV1J9ew4il2~>n1|F)(&szw*ZsKecXA=Yc;SlRas*sf9Wemi9^1|w`=>n$s=Vrajtpu8TP{3Xx59CfS0yJJy=8*PB`cjQxf&B#$@w!(!f8lZsXQ<?FQ3Rd*t6T!a}19GZ$U0Y^O`-TVwRbiE_)|Cp9)dnU)n)HwQ3r)XSYdPgo&bf(0#!3O<g&i#NI1BvK>t!q_(#tVudd^Lq8R9en@t6b9aGSKvUHVi@16=zd|EBj{lOAI=@ukqu&aiH_X|Buf`hzvWnMCQb<di8lCTgW01MvB4IP+j4J&=Mx%$?68eWu|T6{ZwZb6KX(wPnhEDq{Hnoapgr*XLxCv8@xCZ(slR<=fZr$IF%e`m$1eJ^uCU-$|+<>d#k(ewJs|^J7}MMEwSAez)1?cuH){@OI+<1E!dDm;K-Tno2Pss(`sZ#fG=jLhu7J<wn)vKW)lE=)ai>jC0l}c!Mzg>1KLel05%o&joHNxez`g1*#oeIc)~#%>Pd~b9!%}V!e0U1?%$CcGB0s9h>vgs$YEbpXWKhf86KqpTwRvQnYWF;N=_k5iYzSv0y-Z9SG1HI{&ukmd5*+zyJ2PFYojC^|Y{ix&HcJ|9w3E!vj69q_y8aDk+Wvirf2NGy28l56?qMP(u1$XV%#FKl%1=#RN;+R>P;r2fW;7;`y)u=Ix(~DzhZFF~FC7@OIwQc7>0VHY}0teDM)n=*8zxOMbI?J8DResbptdO5oe5E}*th%ykiBgSoX<tw$szOET9X2J61`xZ13VjejKcsmL2%eULf-oHNif0YY_D(ztY-<=?}kF0F3AIL-UQG_&^&2q^2np6lIc&AVtA%f6U!h9^$ELFXm&tv6bY6iv*50#I?62_-MI>m-;@C}@z;Z+6;*vSySiHsG?HGAiLwXrU-sKgS!UAktB~u~R#rQj<eeKhPiIs#GL&Q9t1Ig(m>Zt72>Pn5Rh^+(%G-c7VnVEsFw)cprIEzwWauB-1guNY7E@0rT&n##x<@xz8|jd7j>QPfE;nXtdiN;@%i(FUI5%549|(xBuX$%o&Sh&-^KeQoZeeuh<q$6eo#tF+4@Dv3T{eMB9*qEvrYd?~|9lr9?;LY=45&8e(&Ly*B^uY<5UDAWR$^t+iZ9IzKp@qah<5Y=_myT1Wb_U1XL4am!D>tm&2>RmKC@?|~^Y=*<YM;l`FXYT|gZf~k@q-xDr8xL(_v8iOg?=`Ry{23tZAg%1QMxYk))*9OdS%0Pr{j~|3c6hf2z1U1nXE4~+&5FZFiy?5;83h00JySio}gWp42mr5+sg1yX9nmW{EEi7T7KIpIB1(#_`)eN~0eYeHT*L^n7T4q?)5ov4|@Pxgfj(qdu)@-!CUtEHo%~~>rkdZG?eF=J>4N=2ZAhh?timUvAh-jZhMB{;F-f3HVei4s@j($SeDY|E6MC?)o!J@F+=cfD>`T6#{0d2EMk!$eU2T_~xMV&A%<EoUyy62yOIE}`3#dzz^VOA@;LfWQAYfg4UGjE<bI0+L19)?Nsn6(EwG4=Qk=H#_2PLB>?W02)&F*%@(kqB2;>vpOV5r|GHh9n=k=;n-L0)PQzm4F9%n7e+cYKUA)JtI`9zQ%<=yKgvc!SQe&r})Y~&mDLjg)ck>fhpt14a`3Io~#9>m;yZa;Vce>j@8M#U;o&W7_lQT{d%B34yh;KzCx+!?lAi%)e0?zH$-$9J`&e+8$}I=s&~K^Vjdirk)E1b@?3y_H0X=+p@qRR)d4Fru85&Xc|f%N7x(wFVakzpD990Z9!!X2>B(nQv50ssp56=R<A|@fNsbxU&t9*(x@nlS-f<;Nai7TjDy!rw1ozuGOHR~XE`na<!qDv|Xql~0|BQ?35S;=y#3vgxyX1MsIDD<TwrH=rt16o7XP0T>+vUJu?N`!**Zk?t$TQbJ)uSc17|@poa_TV_C`u5!26jfoWi9HsH)DhV9v%4SjY=)ATW}9j!dzKyP>tJ<W?Lrx0u!KX7wY#z<QLVcibeX21X1bu%g`sv2jxAj?hF*4A(SjY?S~}XHW}Ip6(fV44dxn0fv#GReeargM(9Z2qD?uc$!sWkv>J+5B@*f(eEn6N7}^@@#F=qu)X;;TdTD!e+U4=!XCiT+;Lt~&ha&zUs=LL;jZ|$~(MhuYQr#8<pNVcjb;O}pP0i-h(Ep+9X1UZOArYfZW$`<o;%S=p;22t&%$43>Ok9dJck;8|(%$7*iglK}DaOAcJ9H5_))F+&*hXpKdD;8NRJ|6?1=9thv)y*?i%eTv<*TD*#`>%CPFdQ^t+ryGCN}QL`<d7K?fa%3J<kt?=*x$?%j4Um9^1TaukrVjFmjg7<>61S!<Xf55fLvC3+(zTO%<Wkr-pdz`nKxJlW4q_iOp-%y>}`ZB#b0W(IDXP6Rg+boZd_MbY}{`4c=pR8i8aJN#bwCeT)_2DV%qC2QgX7_5%&Xy@r4f_rC`ppD#KAFeVd+uWJ<+$l8t@C=b0$&hSPW^Elcp0+lY&d|8C5-VAm<xN9hCuIYJuap}6QfG@4r=7pEnO-cF<(=v@qgez{$lzQW=rF?&Mmz9((h~MZ{jGJi<p@!#Y6%0}9jA)o3vEps|_cQQ3Ns<>v7Smoy>IP*jA1T0eCoQB0qR8}fDvVj$2<v&!P#g44mU|mZ#YcTf#EgjIU*7HDOi;{yn15{RdpD}eJ1Z-~zotiLW=qZFmv=}AH!Z>)Bx+F2o0!4~qXRoho@LQeSjYQ{df6sAJx@$6K9ytiN(2!Qp#`4W+%=lW=|=PJ#=3ITzD!Q%_`)r8MUBV;X_mux0z#Sq!`2LD_NBQ-HV=DW$v4U3l+mnkb<3@!W>MEzRsdGA{}`3YzT3LiAUbyT>ofo?ysksR)NzT>%B`Jq5>SANI45%(Y#ft<2Ft=!tE;TA@Li^~f->Tm@qYD@nk@IQB222Z8qy5_gLZoLV#0H>Ua4YV>2~CJe6ddw^Mjyj$9JVGq6SW*+O+wp8=~am_J4D(N=@n}-PRXo8p?1htxJUtoJpPBbMysu`84h0A(3p%u~!eB*EwqWlXY)!;x7EZv_g9ad0)GA2xQ>#WRF`flDvw=F&I(LtEUoI^yZ8bz&Kvm3T}uj?;`8i84W1tU|v=9ZFilo{pn*$KeAuh=h%@2+7(BME~T;NcySX|wt@{K8LD%I>e|qcQ>?BHX7%z`>6Zg73!)V3Nr07?T%UOZCOIZf1%hYSXoO8Ot98<Zxq@|hRX(mCw*)~pNpR&Ey6v0s4N7eSQy|Md>&)qi&^$0Fz5PmFxnNe5XEDpjhwXZ>>6XD?mB&Y%9DTrz7O!djMAm2v&;=~3aEdnT<np2A?aL8t2h!S({+xC(`CN8|a9kG&^qk$sJo36ZygBV&8L^kIPs?k^&ltz4zLm`XC)a8lTwn47+duqLpTIn>4F?vW9i>)R2&KrDc7M|So<*X}j6osk2sFRVS~x$d`H?OGO4v->(KJszxkc42`x!(RObx~-{@zYg{B?|28)L1uq?t9sYG(?AzA9Q``?mst5R3yi@IZ8$7rs8c^$uY2F@NIn_Ziva`guuXTliM+bP;G+{sZ*82&ODkC96gI;xhR3=9|(khkzD1e~@?`0D&f&6R`(*+!0l+0lGQmAM+PXu6EY@Z#?W_!m~O=GD*cAL3-dcgc%*2hI$22mj$v1k4>a#lgI`c*L*okPq^a8d60kky45n`dz|!cq7Eq03&R8+vlExSDN1WiI~Gy49~a~(^N_S=gVFNX%-%(90RzTiBz*p&KRSRf)T6Ot)RN@bVl2m(4H}Awp)e#S*_WGZ`|UpuNFZX-Ea|0<BD-IRriW=6K4SbEsT9_$NG3a05p~V5WfNR0zk^z$s>w7xg`FRY&6r8!K)94&TEe5N_zsm`_GOF)j_#SNl=O=@JXUw0lo>#kYM?snEjbq&Y!7A90x1!af=3{X2Jxpvk4ak0kq$smT?VP%la-Vm<j5Ip6*CJ&wj^#!Bb?cF*l<v6W!bhSnu9j~j+*E42!w<ahp~QIc@arcHd>y%#GVCcz4ce@5gyt(IrcfLjS}n~wTsnyHFyK%cGk+e0w{59gUBU%OqoQsMP_9a5jee4D~~{7^Z?t;kk>t4si&*UF#*l8+}dfYEdvFtv5DJZfN|NxlrrsmS0XZ?xFOGJ)L_X!tr%;85tGBQkj}6IEqAK3A%ejj%+4#;OJS$acK1UGFY~#5RBw>pCulu#LmzF4sC^IduC1EuQ1zNJ4nU%G$_UT|m!r#h@RiRiSaMwIM4a^`-IZWT&RHo;ei5!2U{qYXora|zytNHR%<d+&t2Zxa*ex0%yb<6kUp-qFpxTSKkSULTlm5z~cs#%Tp&2@sroyu+*O&hx?Wn|n*Hf+H(^J7Kx{|S0JlIqLQoi!^XfZm$wFSYn|CifH(`Y-n67nlPD;}GlweM4XQ%tR=edn=W5*Hik-tBQs<8tB+PoQmkj&p~-sQgSQj!dt1taG9k6FUsBxk)kQ-&epv&~U^`S4Jr}?dTmny9~Y?2ZT6<pNUhJHR<dXYDfM2oM{HkAU0702EiSRP*E09H*y83dOTd(P>r4xdocp@v7^*islT@JdIMpi9rRMo^%-Ng9YU3gIPD^t)_Dcm+DJK^sC!hRI}i<k>o|T#9AoZKU)vM*l1qgPeDTYM7QAe%@OOk#^D9vVQr$l;wUCZ`8b6`KUAUXU{O6yXWe)aN)JX(#m@#YwI6JRSwglI?m|xnCsAT<8UVH5fEI_1&i>aS{)<#JZdZYG7-*cfkmN>rAUUFJo&BMVSOn|=j`W?&rpLqaP3lbhP+tljkm_FwGnNq$p0C8&W=kF#~_9~M+f-YtuJv35yRo*JN2a!w~O97H<8srySwav{O?wPh|8RT!}1&rWS=!Q;v>t|H2>{J`SK!Y@19=9bK>TN%Cv!ua)Pe&9jSgH?zm}h?Y+EiF%ZH7d1)y!gs?XU~9Gy+}KX3|?`;rN8tElF0ImsCyf)8cBxQsn*D9bNW_mXy=$sn>{|0rS3(vbnquE|ssU!lSTLn5EY7hmIY#DU(o3rHw@Xl1pYXgg>xM3(^~|eGC(4Rx5Km?ICjT$_$T__5&`Kam;L-7Xd8287bXeG|P`h&L-S}&;l6GVgz<QBm2$&3^l^h^MQdQrSytAQiit7+pJ5u|K?)=dI>csqw}7Uz-gfHF+tvqm$#Dxt8)l_L>6eS&v^N)mgW~25XiL(dImIUCgXQR!N79%$79LH$V@j|3FuHTO!Nd~ghUyqmM>Yp#4>ZRRJVv?7Yd{pB{-TY2ig?XGlCZaV5N}FkSZB#+9<A2-#(gRjul+fUym?kqQEp*Br;y;G5HBMfoT+0G}JTja1_0!nV0WI-ArWFiY$QtFb&J;zm-a|zeqtELn9@l)1b-vz+Tg&6rf-o0P&T#4hcg^dpcdUmQ}kUnE3iusNXZUII0+tV}C_DpSaEZW&>2zpG?^XU&if1s-vG-Q$POt>jz);2iMY<DYZeo=AFWx0QBdQ<N&o)pm7^um<PLxJo|mF{jxhTS*}zx&joKN%6F`mKP3b=n1589n9%~k5eCKV8e>}C^I}|zB;~V(3#ynxb8>NhFQ20jlduv?X>M8c32t>9z7tDJH@aeXsjX_1aOUwGTRq3bGc*1`)F6jc+a1D1ZFNJ9rY!3iF1T&pKtr@2Z07>)hBvnw^kBHeB_8C0$t#fj(E_KI^ZCnfzvgGFvyjbZCo3Xn9gAq2Egyt5`}J2h;o}kX_|-v=#j@%s2Qw1}&nng7?ZDj#J|0}|*B`DL?$I0IW5S+H$-3tz|A?l)Cu0Nfz^j!<(RkW+zbGIQg<dJW6gn%G*GV!fk!C-CxnGL{%f~^AA`_?bT65yIituyCO;<@<E(I)Jk|(g;9Mozyn?vp)IN)~DbhQ2yQ-hs+oB8inS`Z@QP;xMqryCOryEex{cGIws3>0A)jnu<8%?mhwuraihLEon~aPnADF2B{NMQ1*tkZ?KU^9SX6-nA^67w=?k6{o0-*)}L=bjnO0EK3Hvv9UFmTpq!UiR6iycSRIu7eoP#v{4lsD>h&4xn=8<xlY~$t&<>asDYo+;t5Juy6-#g;Iv<YM@N21oEM&DWojDrpE-aOIIio2A0wlSP!pzq9nApCtPxU}DOKK-5MZxn!_sUA$4_bKKnji7Q6G_7zn_WetTdAqOM#8r=2Vy!t#gYx)B3k0J|kd^0Jnx^gn9)%B(?rT#^SY0(T<M_5kXqf6SBz$?RiNzJwYBx@=j}N4^1r6Xnqx%nWaQ=AoE=pKn`ycH-^}r2++Y;fCs2v4x~@#TM?!|tN*o9*ZgGPrE#NiQhfApSbpzLz(}<F%aWY>QPU!}I02<Dg$2dciq<Ps3z1N_f7GO~wi41gjAV6{T?EnFu$p$pr$jq>*z_2D4%j@KsP<XuxB4Md0R2@K=*er@N91R}Z_i)k_Hcg$g-M3SQAlc|3}{P%ECI?xGVd=T(R)h%^10Q+MUh9y>Y-i)v|+E4+p&h#c&oZyWuEt+-?zg|uoD?AqQ7?^B|;>6!Whav-GdEyd&GP$aqj%|kMauqjJJnq#yrLG#a$<URJcdlIM<mzkhsNk{8(AeKv8P4Fuv)82_#n3Bojszy!vqLx3B30GXf!KV3PzES2#Zv?`#Uv;h4QbEGQ{WwAHJKD?^=dS}2Fu3tc5Y8G7UsP)CVu)V$jDG%x9}^m&d{M#$pfakE``;E)~F9W?6_go+swlvk1(bNe|`O<2{-l{a<O255s&G%BvaaTR2g)E^OEbda4{F+x^An}7Em+DcPVoP|NrPT4YLRU4XK+xr}CI7hcs^h%i`btuT#y|wpVoM9s9W0#7ES%-iWzJKyRzs6sG`}(&p-@aNv+s2!8{oD6cdi$4W!sq&z*P1ECJH{M6XnWd~$*Nx5^$*Eh6QE}CprcJ?e=xX4yTyM%BD`3i13ET)em9Ru1xhUJh9sMrhb*1cH`Y2x?sYrkVP}}(+h`kV%$D(r#~|~GIu&Sr)gYTHup3U>beb(u)h<s?v7vxWzEL!zwZD$`9b)SFdKT*dTTo6MuP~yBhbOe)w4x*%^o&m2SdDe7R#d0&sqgavPNodz6Vf?Z0?*3$wu7X<C+NLl%X#?PD-|%uk|u>TDMhrSZpy+RY(g1aB4bp=oVAidNP=h(l^}brE?rS#;{xfD83lHK??!-UH|t2IM`@K{RHk(93R0?^DM%H^)ZtsRU73BGFd8{?|K!hS=;#nEv|&J&sfH)F!qKU!HZKE4o6K%EPmnrSFP<qM%w)>gVMzg;oTvplvV8RHseD%eJ)3lBU|Yuwk>V5H4H3V&>}}|4`$RO3dMlOed$xDp&cJ@S{7>Cf$WjkJ!$Bo^*u(z@<R>s)T=<8vdQ3eYA+eP9@CQT*{64+)%S;}dz{7fka%m$bMd9aLy~l{ClIJl5&P+qh(b6K)bzmdml_jIjXtT0kq5p$<UzpMsou-|_z;Yf9>sRRJ&8Cz~N#91awKs$c>mn|s^23`vimmI3?rT?%0nm<onTQ%mp-+pzE;$Tkkn8wZReTy$eN`|Wmw+Y3d&-Si2V(mnwXG8c;gFnJTk>a~o(Cl)l$de&A`mHjivbC;>uceX?!A(-@Tl^BL5v36^s28Lbfh@M*s<{|T+`&dsYa4PrB`$it0fIFxugtYN#nB)%JNF#x4+-SMwr(!<KAUdiRAZ(%GtvltxZ8Bk7eI&Bo53LOMl5xU92p2Ep9{x8mG32qi;IH4EdkUV|*Oekl6yBa949O?ORF-j?w$(-4!~mHf)*)@tg<zr;hOROgZNd3e(;3mk0?9(c?n}fXP2$LhIBV0ch5|orP1>gt=zNEFXMO3oeFOx(CG(>FEwJS9wWv;A|1K>{2L|2Xm0209g<|hG38rOQaM*Ogi^tt%Mso06G_Ze2#d`wWU!760XUJl?^SE8cDKgCrin!0)&+ZjHM!@+z86)k0tv~f14?GXD<K4TT8!9W&FG&lKKVl_fi5$$q5t#b+`c}E6J8BHsGargbFeDSe;kBZ8l1k$+AwUGpA;V4hcte5RmIaGBVW(nL&++)^bdnE_8cp#T;+bebGINwD_+&xpHW>sYK5_j8959?bNWatYhkqgd3Y6MScPqwY+^mp*^?iqBRHD-IHQ79MfRte|dKl`2A;-atc<yS<Oh+mSyS&{JyGpSbTldZneX^Zh#1#t$aGty9*RJa?^CvWj?v34FBK0oHN=ePwHwbb?#ck7Ix2h7*>RR)Nq#npCLoW5B7zZSv|ZAvvgLCMUk1ZyBBH%uvx<mswiiDUzDg2$66ggW!T5)zR2m0Sz`gw!!BtskFa=2%ev@oY02rf^6`=g!;ptc`d6cpIbFdBUbo5l?j;<JXQ(CxowB_9+7M)0G2<&K^rPbTRE&kKgy%`}i^Q~z(LQj3khUlJ411gn?)&Uv)2@~qKz9;CRzb;ipaR^-Qje(u%|IyF@{plQwj)x_19uJU*Rj@gQp?5H`9-Hx9zwqR%I>XZ=%^gW(5nRT0kLIw&Zc!;xB!qaF+9GkK%st)yf;o5NCBYELK&c;#?4CHAWK#Wtc#~7m;Ey7s>1KawOC>uP1g;495&LV4UsUxKFGU?Nh;8%e}680ySnl{ye!H%`l93pcJbwvjB01ajl#*kWGJ%Ie3IRecdc~B6F`PU<h<uqFP#n&=1tl_i2gu<HI`Xe$6d1wx<uIQ2X{zu(7|kpYC|g#l3Z|=jJBp4J%>ft3y=|^PgD|sa%ILq8d`eJ<BH7rjPi0Ui4k$O(3Gfz`VJT)ncj8if4o(7bwGM0lw3?EL&s>YK<-eUnY7qK(5KS%kLve?yTW?)>auu+@R%tTI}P~ia^0?yfek3urp<Tbr<>(2L}#07;*2g{68w5V((+7rt%bCn5Vy^U5{>j@X`e;cAM~R&)IlAEk`8-M+R{1veyr(G?Rw(2+kCH4^&<j<8;%{j+S&$^70av=qhI_=59hb57x7#nsitLOMYi>^kYW508yq*9n^pD`Z{W62y>YCAmvBjr!FrG+L`|4eXUkr%d87i8XT7eb5$PQ&c#RToKCsGdDKoG!wltyXK*Wj2pK#SX1~|&CDm74ELq56(Hahx*htS==r1!#cdCiO=Pr1|2R93ASAn^DD2TDORpqN!2`22H3iJ5-+se+=vb5>s5ArG}UG1)AEB$eEwo^=rf3g>7O4bbD9&%SNXT^_2@wW{mYdFI22C21#VvsO*&C7e9q<K^>Z-x8xhm%K=r<2YZ<D=q6)@h~MrG8G+_Xk&PvAi^ltU%a|?!>*R0N>;~KMc2{mR15_op)681E;Ez^ABM$#kz8KgMv9v!xrX*!6)_h!Rg^bso$?~-KMcsdr}!^RK)@x%dm}oE1`;v%@Bmf)6}JN?(~K+T#@)^!)az!~5E;vCV702Eh2-u0^Jw|TcZbZgmV6nO?~LsrxCp-0%_8dL8H=da-O^FhON$=0#?%7Y40a+FxLPgBfvG+2nwNhhk1tO0m~R1vqo`{|c!&`^&c`PFW6aq#_=yB|#{z?tAw6a1h_)-@Im5)~sLuV3u_j*3=UUHEOCeZP#LS*Ic8|Q`-XICclnl(vI>_e4DS@1_h8mRxyEmUF)5L)wE5%bRE#qC<VP$-nLaPoF_&v9xd!oT(xPhZHE(LWw_1buNQ6f&%?#$$4c=G51Pp_5YybM^Fa_3!|vXa+6(S(!Bzz~eE*y+rp1W1;J>!Ro-Cd&Xcp98PCIJ+z}u<7F#qyZO7t38>Cgah6UidB0LLDvoKxhcJrOyZ-{x!qJt7ip(&&b0PGe=XF&KVE{{aFZ;sn7Fa~htNzk*6LJ{=?b!e6><y>G+owAnEg(z*lr~Y#^%x4Ul!#3)~ntKB}(Ce^a-y1x}{SmlomcdCfUT<YKeKFivcggQ|D=jSckl$Ji92OTE3VZr^v=*n`V>w$wpL}0$2BpNiRd4zAyB_1Bu99+YjBYEMa|i{Z;4<1MmLiP=+*Nviek5!X+z!!H5Svj3;fkx#Q}w59wyL>mhQ7n=+<u=WZzGru@1x8HX{yPKIe_Nsq#?dfc0hJQ5jVj3JL#B)DyUv-R$gK2-LbgY)3q^{m&=<GtueizowuH_YpaBSxP4Rj}19J!6g$?MlLERAa}|G!(3^nNC+!2`BQx8HCm6EICGZow$UkqiJ8^r1`C<?t^XvUue<Sami(t>d|_*q2bYL=hwWsBIW-zW&W5pNYOh;l$D)6CF+?Xl1=9A;+qGVoCd}jyDXHQ^K`ky&?4ZIjz>;QJR%WXzN5bA>6@aOR0Ss)mf^y@w*DNFK*Lp}a_2Z0uV?lw^>G6ozxc)V9n*4>t5`oh8ujzq%i=T{w2OcuE7#$Xp2590MzJH?_!|UN>0;!1W!7xxE1!l)V9tH}#PO@+@>LPXXtjb2^~PWF?XhKVXa|8kfJs7}B})H|$<YXoSI%>TFq}Tp3jN#GAWmM_{mIcflcJA^#rj!YmT_aWNWDJ4Ysx00mk5%><7L-W!F+OvQj!tHJAlEA{r2qDZTVcdE%(Or=VdQ>MsOUGxl}uMP*7d3s{s|L&_bsOAYH-;q8awgY@$0%COeU;4Nv)ftM*EF-67SGnU7j|x=kSNqW&`6K*xmg0&?ecwo&zuqrt~CO@OxX?7SxcGLY;#?=oVj_VX4OsdpHXW^z%8W2y;ssHQK|uH8(|3pr>*<P?my7ZV5+O>HFrURAD)Zh@by=bCq&T+&keI>lJzQ|&7H#57i5us;}|0kKRGRbz@&hU~h}#T02`p)TvXpYRqDf`-&rg)89X<5zyVE9greO>@D+clNegUuHp{E<@T#XlfE+BNLi5dBKkfubD{ur9S`AJz42@Gy1e@)XvF974vc?q*Ut0w25^v@Ai8F^W)!EhtA1ax}DL<zQw6krWZVR=mjpm1ZjwC0PAs=of4GeQ-01@UmCU<<*?H#24!@eP}TWTXJ7hCJttm#)7o<G9CE#LMaAE<Y~%U9he^Zc@n7FcEU(e6+qU(KQgKv7&{6Ybq~lsq-vh92y9=?m*gw!~ao>QsQjlwIFQ0E87RF~GHp#CH*3vHdr;Gx)!Wmvb>+8cBKHDMR@f=Y*|5w4xh|-VW>_|vo{O@Ifb_V9b;IKGy-m_L{xC0TnQC$Gkmq3_Cosa7nzTAA_(zqi<M<6jIg`MF5a&j+lP6uhiH9(uncnm?HYwA2KY(3s1(8a+{EsV$t4*Cwll*AQ2q3Na5H$em$gaVz_Pr&-dgfyA4)r4H6SCn9i#*Xl^BsCQFAQDi|-Fk6TteFAclXao+<AOYqd#z;*p0M#Q-_5P4l)!py@9SJ*mOwA1MM4jiTsgQ+B=FktTybdeQ}0THi&b)6Y2k}gv1x`Xkr9x)bM%~bJZ(cAnlV<yA}ks!jPp`hv1G>ts5LyQbT6%rH`LW~yW-->5UVPYf|t1Cdt?%EQoe?ktNeDR#}|sRWy)XYzkFi+IkBvdsq8M}ZN|g%Iw3UHvheSf2FfcS`MfTt=6V=^0!XVZPepmndO74cieY;6=~H}9>tC{G+~&K7inrPR?x+c>xF73AWru>-yguFc8KMzEz#V!I03_LsO~oZr3N6Z~W7nxFPGSAD<jih@!hj^5C=)ZrOo1B1xeV7K{nx*L`|B_N^Ovt5*Hj!cR3=hv0nja*&y#O~bF4>ZHgO<RiQ82=fzuL`l?kZoX<vkd^UhK?4N;$#>l5x6?o(=Z*A&7jLgu=(L078zYGYZF@UqFnU9~BVS?1vaO#<;RU@w@ImxSkkp8l8C>YyCsWhwOin{Lwt0pG4<x(<bmti$W^D-E&WpUxPGU}0Kh)m4P{5W%h(x5Y;g93<6cQ0eEk`IGQTyuj2mqQFleRrfgwhn#=)=U`+-xbP7rgK^4$ecSc`n)E1q%`xsU%aK_wOc>Dh;e!C$;OZHQ&oOzm?$Y`bjHpXqm(}`P-RBtKl}=h;RLb@8bSO0jS0Lr|xb^T|a#FWfBU)z(_Wb^^?-lpUSAq>CoNC54*TYu!rNWhm6tweqK5bqsQIlT%!(<N1`)>^&y=<TJ_4Uy8Q@bIXff*Bjxc)KxD0>qUs0cs)ZB2DljV_8&hr0tqtk=k~vhNwNU8CatcFJB1M%cdATUKDj(0*A#c|AJ$OP+f<>Q;q!$D#-~+5qG4$fxp}k)z6Ng$q?QKmp6AGUFi?tmwlhf`2In<W%drw#=ON4G{{e!YW&>D-|TG4NQbI=^ynMntrp^a>}Kga}$S*l>)*GJ6Pm#7Wk*v%UDjNmt)ZMoSQl`#AyQJF$bXGHffu?^r@Bxxb{Q-P4BxVJ;rL{OQD~gVcl%gT$kVV2Wx^eiPB}sDN}At)Ji`F;PcmT=D|dIAO(S#JD*4TOv5iKOev=3vP_?A%ar?6#PR_+(c{ss&&ecXTPHH#zW(jYx3A%kmn;4CWu^Lh{Oi}hlT<;}pRWx4EYGUv$Fy>Z`VH9pZnMqtl-QWz?Zo{DOfl;&`@i`$m100t0dswd4R5D~;0I*NjjF?c+LVLPe=`#p=d4fg24VWs&Gfn?dH%<q3*1t2A$&v%R6DkE+6>N_|DSN?^xi<ldhfOi*5#$`q_2NFHs_^Pzxd`q&vSnNxR>vr#GW=%v~QT;<s0@9F1#SIU_g5v2+$ik|F-9r#`~AQ|Ms^p@ALTew6J@*{`z14eLVid13j;#wckG~DUJe)+xuTL`o-lB&qGO2Li$~2*4Xzy`Sx$c1WVgi!>7mxyxeBu`LF=y?VpM&vn01Mz?XgScHYx=g^!aqERpSe@ey3;#ph2;ezSQyYDkZ%WM^DT;M=G!ptexVbrE8NxwTfUM<gUmGS?vn>%R23+N_C<e<bv&$QxdLkU9UHGte^uLUmNqxOAN5-@~LXt!}?K&HKVMv-b@MDC@tT>)mM0yJ#58zL;=^Cr-RU=Oy#4H(HGpP0WD;P;r+DB`>t=B$!VqXpqrwcG`rpW|S#5;If=DD&bLRp(t5D#~Y>~(owpxQ#+qhlS5QL&>!NeR3vm!Kj8I+CjiT<Vr%r6r%4*zM^JrsfW{0hivo#wA9+&0?z1Z-(=oY7&r#z6^Y5X?S)Gr$&oFa&p5Ay*O3Za=wA&uy-WX{w#^ezXwJfK%|KO+08H;4k{3(Z0z3qRm*cMC_Cy8<~JVmduc=fVG+mM4Tt4Fc#lb61wL`UOne}dB*Vsm=EHvjHyc1SlMOdK1nwOmO$KRBDCAtN1Zht<bgNBXi|WR?MO%TK<n>6RW<#sk>zfhjWR%?PaF#+El~;&`%xsgfYy6D~ZsUfY`*gDKkSFB5tOTS5_q4+JQ<)>&KE2F!8FK!j|MAB0F0LX-UjHPIF;z897d9|%glckJZ~=zsOQx@IAR-$PrMN-WZXz06UXI@Dw>EMcKO=&#-dmuX7X47m?|x5doYeKycqW?0n`X>1noguS4SeDmYhY_z^#T!Nm>S~7)@kuOkv33{ImQNvaswD-S?tNek8XrDzy<AG(~X<K`K5s!n8enQwOx@ToX>{0~5qOjZNru-H8`S!a3ZL>*{Yw+3!QJe8aoiHxrs+7aJ=bwN$jmCDxc<at#Rx7$f+NMTpPIf~xZ=N|g2@?VyhDq|6wFf#e_4p3v<h3hKj}BmCkmYDGIiQV^2v=9@cB&E)h)yYnBp<ox=8R(kfB|HcfCqV)yMCx@h+IlNBUGur#)Ut-Z#Zqi@o*le_{u)d9e5puFFXZ-DdWct%s%;^tOcc*0zCKOEDnT@)ycbG|Jafku_G}3dZ0fJsVCpQLaFHPF#9Ie3N3{<M06QG64!GZMGc3lcfb~69vqmFo|;<nT!4Qx=!^29g~2k_0V^}Eh@nV%K(zfA_xG}4%8_*_$PsoPOo(LZ$!Aoth<GlZ-V5jBh_AOvjv3d_Uaz{kX_&O$aV1P~pUC|xtK=#K_uDv2PSjm4f?njp(CsE@nXOR&jEm|JodP$+CmS@o<ax$8e66~+Xs^4gDw^wOmuceL<-lO=SJHyl{OQfeGuJ=Wqb0W((3b~t>M<55N)WpSc1FZyE$X;8V}t-69r)*sN-eKja1T<#Tv={VjoXiATPFPi6QFAs>i0wB7uBhXMf!{cQR(>0&?m|V<vp$L3>2Rslq^8)ha}uK8QKXIBZHj{<{C$Vu3C_N@0xc;=t$q9O*yB@Y$$rP8j4mW66zs*{Z*V8+8XM_nQ>^;(1V_OX?t_p<?-NWB5|PL&_|w!BK{z%yT!(hRBc+(NwWS@-4+9%iEco3#GzMB&F0h4|Do$<xzr;e5u;6I@jIX5X`1%n7+RUkmEK=WT#7Y!^0VI3-sM<|b(Xv-#=jvubP+k$5;V`)Mrq)A+55*-y%x>|(*>fl-FEJaOj}#!tD|Mc`m6I!S=!63wql+pHtxy$nb-U6`=%W|&ku#@%ZIwl<J+Vj+q`YB@%NK3a+b~I;ZLu_m*s8|5ibx6?D{HA6`|CphIs4xw(851XuOt*&1=)WcPbeqj3i6ZAmH#5tk>e4-b?v(X9~X!-eYzefn*a&;%~)$j1}T3oOgK#F<Hv?0}aHzhJX+EzXu<mFFFA*CKHFRYZVsA+KwA254}sy@J1T*INB@%l`heIS%j+I40b)ZYba{2>3Mr`>AJ3fFRj<+g_qY&N%{@bGL1`wD{jn`dgH96e1CM8m6R-q-{@70n`sT9hUaG$3{mThXqX_e;%)l(Gw?h~k{3o6(_TsH24yTCDZq3mEu;sc$n<k6j9J<U>v_;n8}v?=dmBr|M}0}ejELf2-tFK_P|SUpe{Ab}H>%1zD=WgkrblOHOU>k$cSr~~Ey5inYEaFan8FC713O8cWzkYt$NP$U*(N$YPfRU7m1Fcu1Q8IS1)kd6HJZrjM)U5*x^mOLOit(c!Yy<~jmQFNmcw@fLYe@>)(mF$rMX5n4|`w9H_76Z(X4QF%dMnlQP)^j09La97?sJs+q%{uI(GK!Gyp8Tu0z4paf#5%t(|icP=JXzCvzKY9Fu|u%feKvtE{l_U8b~xGUAx=e)W->EcdV?OscdR(hUHEc6#+<!gI1-sbXL0cI0?`u}>27gP>~1ccm+$22P{ewE3wUqU7TCe{-%%P3k7y))!_P%5W>KON9=c`zOPI(yq&-X}=DMSYs|74=Y*BuugwYzlHyo)>-c$(rY&Wfjk=2L`4o9iCe{j7mSkU)kyoSE&}$(%T`TOWN7!y$~%JuH5yEnidO9X)Q*Yt$W~*Y9_Oz^vb}+U=$elGB(49@GFu@!F9yMciBq9sG&Iqy5z%Q+8)z#K<x)?kD@@IU%3>S57%-bu$GJwv?3#kG>1K6Fn%q`!DX${OwceJ1#U^2`Jj3v^RJTA`%*s97%;||RIxrHw{YoBTU{;jBFw35Yt#z<LmcccZ$4H!<)^)j`QGlj35Lss}zz?uA!fDp58;b&*A`{%cM!{hq4eRL7H8>?!I%Nky-`H)CQ_uEb%T`9t<?Gh+%ki_m=V7{TC42wL_0|Som;Au?55Mduu!n2Ifkk9TZPgVsDKehjpLEY=k?b;KP)Pm(&2O`w&5vq+q)U(yHpF&x$x~l#Q8~+g22lr7bn(f%x6>4V9V5ra7_2QzW{t4gUBY0kiXPbhtv~_<<G@Wg5Mk!Us}Fy?1DJfwfw=sAM%cK1UecTvz7;%OL>!j?0R1kaC(9JdYO}sL1wOs`#<I&Hpasq!BwhzVWQpcV>_HxPL>X&<GEO<f`~{P%o%Qb<4||yKtPUAW(y2#)A2<zRMhB;%UIo;UfA-+95fp6_+2rCHC}-&rSM4|t@-JVvdPIDWlm1K8#U%P!m`G!G;<7hIsi|q#AwmJ-f*fTJlJ;saS{|F(yQnQfz<7v+lV9{W2k?b@G**gQ5*1sl<M^^cQxGu)hU6mqa&xV_{pSG*#O;9P@=ib~_Y2YGFm1m_%zGmp!g>|SWXBq!t`WAZerqLkP&@o0gb13xz|IfFhRTHeA1>vWmU!qYzC%^VeHo*HqkE=GBmGhjkJTM0Wd=~CnxM{_NzR1^TRfROKuTt$;1LL;LHsFUYmydoqyvylmqDucWF>V5IdTSD#moW`CW#}`2=8?rHXIb=Shk*t2A|EpQ-xC!fsk<GFxC?*FCs~-M$3~|+_M0!xBiNKzC$}F$3ADZLV~@ccClKo2Ctypl3H0;041(%5V=H;DWk}?xvXp=0;gAM=n*K4K3<y{@;bmPb#`?*CZJiCTRW|>WuSmHCvi&)Fs@i0m&?w~Qg<bS1Bx5+oJI|n{L_j#78o%(91H0TE6{ScIU6Dv+`;U;V*L<y`fPVFl<+d2<VQ6F>3xFMBRA#Iwuaif5bxTmK@L@*DdPYnN~eqfO>jB7oCjaMyn-dirA`D^PtqX?mgJn3!Xy;ongM3RrQ2y(uEAT|V8rZhQoDNda)uqB5yBe*uJYBhb@Hjbcng{G=r`%F9E!*D+aH>tW9cG1o05C^AJVQ!40t`&Dn30WyP~rgYo~)v6d>g*PmdOq6C7L+O#6SijWmrmlPh7r;+5jD{aFh>)hNXc0JL{J)=T1IBOSOsu4!COyxj@3Ue9sguosn|3B{4=)sD4F)M8?X0X8Tpru_Q~I0zb#Sn0|r<)&S^qi2`FcjJH%r}i^}$+E7Ty+ZA%pPw_$fEmOlUPIr5o9Lh{qHe|tQuTPaw4oY3DfVIn24Y94ky3wc<@E-_L_6rEy6H2<Zo7OcC2-nZGOZ&Ew7rpXI8o@RM0X$>0M~K+jyT5LWxlp2>?N0q5BLI>4Lx_+SmEyorN~#J2&CG5TrMFU_cVS&hr4h$llad+Im;aEuc(s<<S=8{2yk{@ootDwb3wkeO;JhnrM&jq8CZZw4JT4R`K*nSB=kn@kG|(Z(=2gqqpjt%xSEH9J(vJ}?e#mB_doOTsTL$WX11xf&oO<>`7`BsX8_{VpwHh;tn5`Lc?50CLV9SV@T$C3Z~!8iG?w!t)ilU2wrZQ3IovaS&@#y1$_p65sn89b_T0~?UfHQOet`yQygY78_S4&b=w?ZS|DF~oTCh|%05Q+}@U^Lu$l45vZmOBZ3|m?kXlVqxs?DUg%);>ruUnF=G%u-|W~ar~h^5H;uRFTz5iKdF*Hga`I|Jr@A7z7hA6zP5RfR`kr!Y&c;}0E6Yf~nnmP#9m{3Vynqy&FpnHHosT)!A5&a77EcG^Sa;FXycC+!E^+wPcIF)spGdNWeGyJ(gljhs!m1EB>lp2Z04dPeq}{~2n8qvrzyM@s1xb(IWlnYUS&lKsuc0Q3@SGDhb;C4tjG;bVfl8!vAs2X^HU`iLx0C6sq~YiWUj0fAhrpl3jnW-@+9EDS7Xe>|3KjLdYim4FTf!w646M#$cIYWb4oODr=7OLdDVcA-FuQG%nXa-iuo*-EOxky2n-url4zu*@s2P~QTYVvZGD(_fD;WTL<{SR^uD=rQ>TH-TvvR&>xa@Ng8prkR)TDBVnC)ru^D|1b^9>A#gqvcE_{8bc!`qtl?t`oMnCq!gfF9RTr_w+;zINqah7wU*sFV=ras0IT0K$2Y1Nkz;>FI-j`B{AL4G)Spb*24BW4KdPgjSyMm$`s)W@^#|9|*ZPy1-ApfK&zAUeNpgVNBG9-EFwBFdY@Yo-*M8ZZm@HQ+8sLIA6y-Zs%bya08_Yi{TFhvH;0S|ac8xJD?|CsUMUwK_!Ua`Kp*guYzn9NZh)Gz9r8KuJ`UJN+4&R9_r5jzbyVO=SN;va)j;)?!;(Hl?AZn09YVHo<qPDuBMpKq`3>VxsZ=fOO54LlGcEg)n4SFzK;t~&X!Q>T4{%C<y%lZ7}w_o$K)mg}9vy&B(vyMfy&6W>Bn*I8#oAB`ndi?63$6{G^l!KW$gJ*Z@@OI#C1RoDB_v;T=4fp67@G)Uerexi7lYd0h-;=Qcc;MB_qi8&ByJ8d&i9)ZGUJ9KR%j+bW#YnTCzud1yf#u^MMUjb9d969X%qzgp9Y<UxZMhV%cuAhXc5_gx*=!EEhv0zQNz>8#Q%ntZ@@?k7TWLXvh(pQ2Se|Z7DD2uC3)xM>LNZW<VKh<?-!w1a_`$}eL<W7I+Q7+UMY;S|qZXa{ghImQjL#pG>v`9*XkNUNwN;#=GG^PLoY5&WeXuMU?8e5{Tyl8?GbWNJX5JN1oLvwFG}1;@Y^>OSwda<tPv$;(6SPi(w4nxmMvEsXUFp8>IDFH72_7B!C2?MOmX)b#)PLpxQsB6*6Ml@0E<#P1{&h41EK5g7VWw1hQ$m2fnhi^{9UMQUp#v#2W=DNQYW;pDrnAyaRxAZJYMWDGR<zD7W>M?klK6~(F#_Bg1*6m`OBAW~Co&eVU5a*mREP-DPM(lWHfYaFy6Fk>NRoG2Q+sG)kw){Y(9A3)iUXPNx&U%`o47H=_C$aV#sWM*^>QG6I^T*g{aO95mAd99`!0<ejg#V|f5Y;7cLGMD-CvgE)Q_4LvBe1}btx<;u2!^Op<0OA?DX!F!rDqm=P;7hRdx|XZ^LTZ8J`mE<YCie@Ht@fY@*s{rQhm@Oab&)S)eDcWgn5B{k}bak=w)l5fmmF8b=|ijWVDu1+oMv56Qg0ghcNt`OD{44;MuqA*+Xa5zvOcPHx8<R^zSec9nVFe}3N%v%F4Zw21!ReUu21=m}#e`*aUB;O!Cfxx~5i(?7~9@H5^Xq8alP#}{{<_)*~=Y2#dH`at3q)A3_vIRizh$-?-i6DE*YQIkv<Rq*P=vERO?6U+#Npn**iSX|-!RJ^k(NQYzg3bCN1G|^VCBCZT|!fBx#VlQ-+{AB2nPe2_dvQhJD*VDYD!_wzDQW+tOhsVu!;ekVTRCmy<OAsn%NKjr$YRv8DNHt+qFIV2wRU4oULeZ$W2FF#9QBr?Ic+o+2X2l3u0d4->cW5h3MR67eMLT87lvQnLdTsA>wBa1xQqe1AiqxSXWB1nHdvS(|ppRWDB4!-|QuzMK|NI(%{q5`DzI^*?0c{&^()DlOQ|awro(Z4pUtVjb6z>>w^q}o&S0<}^ao0a2b4`Gn#e<GEmHols8toSU0g3QpeGcf@?D^e1A{8jHup5$WW*)M1Qr}qXAi3A=jE9|JhHs;7s4-i{D;|T)C+bw7^;Lsxs=#hIZPRJCL{+;yImLzoGWkZ)jMn}-+INVl=j&Ol18hM#alFEaA|9U5g42qUY|t}0abq>sty)o?zNfy=2RNBBm`_OOWC=Vg<J%6B{+^)shArpeYp+zm97~!M(xep8j=Cuef3OK<aEXjj6?4`~3Ly!iK~#e5xw>>kiH!@SOJ)?<{k<Cjp53e?nI5H8f>D{$xhqJia;6|v98-sH&30w>ZNg~e%>9!;pP{2eu+WA9S*9AE+zLmhs@l8^7;Q4U-8@0+T)lXvd@z$KV}~ULaB`v+=*aTXv#0W10rYIrp@D53Gen9{csE4+=CZe;uk91jIO?rbvhUg6c{>C9;qpIqQz1(|_zVY?<Y5p08<3yCbaCMy#_BQkc!b1K+QT0ZCGh+7)-N-8YyuDK5z3{Fm=uMdZ}lD{qDr2}5I8dpF-J>_NY{algjbe~I-||Xeue%I=6zvGTXdRs3Ioe|G^}5tn>U+ME+u^%(bnD&Dy)mRkjf8l@+h{hC%Ug)JqAEK@?|1wB!xaL0=wieltHfJV^#5KQ1w;8bX)?K6z?fFVjYO>ht#%C6of-^W^Kuzd3qj{kWgaA;fp||@GS-;$gZ!2OS<<;%EF_{`vox?aMP>4ZqSk95M#&2uW(J1^QIa}29;jXL9CWE#N?7Ph$W5BIw;F4h2Q>u6B}V(%Zz)MQ6-Y!A1Y@LbF?-Ekvx`tw~;t7TP*!0M|H8X*tNJ38EBl^CXT-83^U|^HjnXfSVLwDc*0%H$+T}NB{)X!n|D{}wA!#~9>jAV@Si%u&okwmKPXIh$6q2OEJTkF6#ypxgbA%va|EDS^L7?aQ4{8x9kYD!K`po#V(A_fN2I4a#9ZYi(Sfr?)Ur#VR36Mhh5}?k_!xpgPArj91TpE{kF^qR=m6+k@bNj~G1rzx6-c-yBUU!FOll;_rkyM$vkDMa9x#@QjB+C=r$3hLJN<2@*qyoj4{t5~HkI-7j!5bk#NSH^Bqb+M4AkKUkgOzIs@Q;+;t?vu++%fK^|sk4RVK?iq0XF|Avz=+(Lq423(3e-Cu9aSB3jEaZMx9ysTFg)P4`9jDAMA;>g39y*`^Xb^DsUs;j~l3!m^I3I}&bef)x1)WYqHZ0fqM5s*BbfV0TZ7&2UVEng8Y8QQ-HVP0A@)`DQgESzDH=8}R$8-eK|eQM=U+@45jZbhh&8NbfFC;K)tWO_%xPmNNW*`*O}`qdcjrt<<?|5nI?j=V4e8_EE!G{(puH89&$;US{?1GR)FhH5Nr?%I;pM5x`~*H>jeV^?gyILL6&#0F_}Mqx&MKJ7$dqL=U^9!92p^B`xcsx1}Yg+semFA`C+wD(PR1O6GJ0BY52==ew71G@hZF6m-h+?rTGkZN-eQq|lFw+fy+Xwi2Ev$uAPqHb(ov2}0VQ<TLDXHn{JzhfTX$ZUEg$2w4Rs*MSOfA4@%^3N!<uV9P^>D%p-mH4of1tY61k(@8BCU*{K{Qh5mZ?kl^unxUg|97C@X#0SKd-8q}qb>RX)!o=|SvI2$rIr82(VIT#7Ityihh8j03af2*bC9p1@o?Q0Jq^k<Q8`olqbu?W!@Nw8klQu-c1p6TGCMKyspZ@*1^zG`(_wceP<LHZ$8`#B{S2C)d6*mee`;wu^O7lr}L*BL08BYKi5|Q(sSG{yPNSHTi10nhY1=d(*VI6nPGUyUvvme|c#X$$NC8`arL`ZVMRWjO|YV;fyT`xdJgg#M80Lqma18HdKIgcwc=QGO7u_Q*s*+NsI66!l(jAVM(q5tt#)zty%l~8gqnG7AHxdOREd1lgL3qhYs*FUP?6YdJ@)vL?m6~betRO~e1tIKt}N(MHdSerKAjh}9oyAYjis);kYcuDZ<0ZGd<;k6dhdP3YbBT6*VkEMMUU4PJz)=&p^6iPbmJ!wnl@cXf*L$&LP+ivr{M%9l93~o4f>}qQpNLDPfN{oK-D?Oawu3p4*g`}F6i51z_$3lkjM{IE1Xl_>7PrQNKLiNV64qn0~IR@)Nk`OgvPMs}#z2=b$NS^h&nnt8|sNgk9y!pT?x24R$#@Nz?rUMZtB7eeF?-<}Hx2n`Yc@6pK9@yyU6COf$`;y)Z$K^FMhCJm?KT}z?W`Mxs4;&~3&46N7dEoQU5hZ5&<);dY{?1u>afdwA;>2XL1d>#8k9yWc5Gb6ZO*BA{b3XgFJ$HGiM%SvYSLc}zBbKC{q|I72sh4o_fRC5Ymwii&0$uVVVUFW`HLtX+SH;7W49Qe<RHBXHeS!$1Sby>A)(yK_hALSdTNPbLuTwD;h=j68*|^M54ty9E`$ckjbsH&ep5z+Zb5+D#*i=#8sCCMVr2jA=_nzXvECB(R6z`4bC>lt_+`|J@^;g^uoJ=#Wm>YLHgHW%VT|;Cnvw_vBiWZW$^UtH@8{Zu=&sy?jSiUp1gWw|gRyT{NlV>cVT6arFO)o8a)EZL@WHZ=_RN!j0C<mtYxNBbikvzUQ$z#3+6po^<72zR9@Hiiv@Q*QP*Wf1-*c}TDQik-Dog><=i02FwpQAeWH^!QHF`sKaM=gb5Q4uqH-q=0zihF}3AX73hFY6$i6Q=}n${K1^7VO@9o=g)5f~*uzv9yeLX@`~ZVG6A}OyKw2itdR9kKqQ6&bSoR@ziVM;YEo!QM)sfkKxIq3p~A6it{pHValC%Y064o`$Q8?E(1d_!eXa0j}jnR7Osn;mzXRA(0mTO=Hl$K%)q9PTaX4^D6RHnCK3*KHz-!^Jp^4hwCASuQZk8;PUm)0EnTFYzB$v{1O2s71OIplZo^Hoz+&RY?jJ%k(O9cfL8dFn23E*1G|+TeGhy~SwPL%KEEt<dXMb6c_gk-eBa|qG2hu0F`s<cXolsi%_?To9XR9UVg)RoX3{Rb>Az~f!j`HlHh-&#_a-1R?k8PSw<|i9bWeQx~GbX(Zb^5;02M;77du=~-yRwA!+4WbUHw?V{lS3KOgvshtVF{P400tu-^e~>Z-R6#~$3CQ+)vkxg9d62)x}CeBn49wJ%48hI{5lz?nI%06!|HKwHu6Yhh%tsdUXkFo`OVh5NBU6NZw}6bZ`ZS4KacmKBQ2r~1l};OCyp3-?pMK9xAcrTMzkvlqfw0=OVd!Wx@J0EQ6-$n3uh2kpR?o`-F4y;qK>A0g_GvDp1KdZ4Sb<RU&kevS*l0t;f97stDRr-=8Ba6*Od8V+8{;mAW>F!`jn_=ibyt@w~KEcWO5o9XY8_2cFxn~5<`oCPdXksE%As%aQTk<qNi_)YEl)PWLSm^^V<4zNCFL4k;<LpV7#8$v((28bo}BM*LO_INv>l3^k~%2YcGq_WY8`GimY6RM|uYL-WbJ>Y~ybbP^F8J>y=rvov(ZvB7r&g?GwkZj>}g?9HZ3=GSnM?$+yRry`dch_5dacah53kHzr3TI9@r=4Z?8xNGtSjTZ1@xUH2zP>r9G1A{Ogsby>!Z(IWNw{H`gRj9wy04v&{zQw8(MAxcR`6z>2AGxpoFSGVPJ;kMix&!3mQ<Qc(nNaj-Q+(AKgy{-mSph63sB7k%WBZy|$GqZ{AFq!N`sy003_pRD1-F1glLuNi|<>@woxQqJBa049^$_vPy)7eJVKaK_;(=-9v#<TOD0LVbH>%7Z|q1w+|T%_J%NSet-A&#jg(4m^XOuKe7IWOd(4UtnY+Fnc`P&Bob0C-ioGP(tRvYu<+b#h5d?dud{kx#X&=o8aefx-S@d<MiaMO2L`QW>)AJ{MD@iG{kX>wdypL<kyEUlp!^laF8d>8_wJc{I%h58v6_YJHgneYy;3BcZ8DgpEvS(&Pm{CcI`M?U(xeL-%B*-_7XLs!=;98&%B9nUGSc8`CD%!Mxk=3CxdwTOB$lXX$oEC;JwsR+(P#*r6A=_!6Wct^usaU3N-Pj!*eHUwvuVW|YHDs~D8gbwX9=OPzh`EA^as@l9*XxpT<%&J`7Z&$5l@`yM6@o5z2BE3v#rw{F|kFG|Hx5kW`IlaY>VMSTyzy6rB+-eUhiuf=@>=1M`XxxIY8eOMTuh1ev&GFVHy<exGM;0kAW0j;kOYxr!3e8+P{?fhQ_Gb2hrezPMXeeu7S1=<;y2ZO`n$a&9Nq2Ufh<VJM?P+tOJ8g)LdWB79Og-hd(6di%YkQ8=?1IWp}z&RbH3D*E^D&sK(fv&0Zu(0)bk3bg(JGC$(D>&#o2vZVQ_=KjHPTvF(WDp8;RzCsj8xzuG##R$@kzP@PDH=P%%aYVk*n>zwJ$LKHO|fPMcu&@a!jB8`MDDegF?hnpyL>mdqEZ6uvAwTziCF@@lokm+RC49uHj%(<$8*J@#ZSE}4K7y6b)|(bPQ|7fszgRW?#|J3*739rb!f&|5sR>BtT4_?Va1Xi6QI`csM5W(I^IxM%k7GbCqt~NL<(Nwj_;94#7X%YTCVcjnI2y##+E66o&WNQ@#n;{KBls}jJFvN&+CNHSj)n{R~jg<faLSKoSN%l{0ShfwmcQ(HS6V&<0yvd(Wg)GJ*|Jqo^hM+9xC2u`@5qisN#OC8<iajUi12N-)D$M1Oa#GJphnoH#QZQNGY@^pN?IpsyK!9(~>j02?_&}bfQem7&8TG4CgXjhxA|n{_U^7{Lf#$eq2*=%uty~u?0Z4Y(7uE1<tV^nc2jFOeJnt=>$$oOjahKs;7Ms63#nI-84jfTCPvHW4KSL*<DizrwEzr(gt0r=BtfmNy5t}4|mn3G-jEH3p5GDzkt19QeG0C|9SdfTC0O{jF+X*_iwsQ69jy_lIc1WGO`Y@$FDTRf`2+=B!Y!$kyTd_+Cv1pV%!!VL2!^%mqDeU+vZQgC-DMP&xis)fmGe+Bph=7)t`fr72(21lnllx1NLp(18CBt@HNM{!z@Q;xiDcs*M|=RXoIU~C_cyJ)w)aTPcWh`d0kfPZ*`wzfLA(ceNidb%hRFM7+isr)8p2|cgacJUX5s-CD`-(!@gJCFJB2ZlyIsU+guM@*_R4e9#YWG-}$t8u|!RJ^$(LdDDS^DeDtz?&ezvN*H7(+YzAgb{Neh?@T2TaNT4G8__sCHQ8l_KMjh@B46$A#$I8BEz;=y__uDCZF&JU{T5nl_6+`=F1?BbV<S%*d<)~W~-W`h~+-L)gzayW@YetSLvlT8>(EtT3pURAfRIs8Cp9ub?7?4w~>)JAN+BZZfs0yoWwXRf<tTr$a(xiXXUugQxTFWVya?VX0GFA!*FYI8E$64T?UN2)gkzS5L({pa>%n+vuh{qg&hTEiV?$W1P8sORw`8U1qn)Dc}i7$nIc7}DcO><p-*B`72&Lm2gC8tceF;Of17=X`T!<h#Y>46jkV(xq%=`#(#s4%6Nn#(eMt}RpUQxVGt;6#r{yFMqAjBTCBeEa&hFW<g~KVGi%*O!&*>+!E&|4vc`QGdQN^s_vxo*&c7CF(a|^SjM9$5UcshPM;<A27wNyX^nw*HnrDQ3cHPDK@;F7J?s;DL1MP|7lYWLjTQ7V4Sl)!5f6>PdC%+lH~axdoFNG$%XI{DNya$%4st=Xa0Y}nbUg%73;m*E?AeBwv)d8?bw``R{i3e|2)t6{o`K0e-eAzNYTDwf|qaDN4W5U#DW3sbs#`*==|HBTN>|Q{{GwFzP!)l*VDr8<@)P?{rB<s4-fRblGc9zsH8XwC~oh6&FB}GKRgd5K?&)1ompew|K!`h6%#CNTMeHgAMkRUiRZ%tn74l_s?3ty#sFXT!P|LH+Z8@e+OR~n^TkJSp%<S&E&0vn?WiF=rjng;DS>aJx`5h3G1o<i4d&KbwH}d>EXiDl7_9r!<7%@eHvW;&ry_57^+D$RbIw4|1PIkpN#oLSmVXbEy0p6e;xz9I)6CvCAfT-Odaie)HSeNfEc;@@8J;-t2A!A8x87(qQZz9K3P8nOCX~F;u9ILsp`bxVzu9RM%9>H8*nrD&%BX}#p@pJk{Ty$Yf=EZ{#!l^gN=*(?{Xl<+t5T8BMg4%+7oGqtuZpeFW1c2ya34YS*#R0ev@8lF;(g>v{kqStkW9zqB0Wcq2h6{R8fSGr=03yB<#~GJJt;BQq0w%8h<jtCy%>{6Jk+wB-u{E1GG{E3J@cm=O7*t?y<%H1QJf^o#qbop#^Tk>5^X~cwyYk-zE58ImJ%I}v;7H9YlzM1_1gTqv)LitfG}}vwAOMZ>HOeqj)shMupL$(YaQv!c9B^I#4SJhvZh;lR2dIozXztspf@A1h8tVnsEOmr3Z_bed{4OW;CgLuY7C}mr@u_-8Egqf6h083;96&GT^lgRDFYF*J$?`(Q3y@;6VyaotoUA7LVO@7_1>|UE1>_?@9LU`41N!7T`I9i3-&TcY3fjuwXlSR`k=ph7hI+(RWsy1^xYOSU-#KSYnfqHN2IY?z!Ua@I`YkrTeH#nesKwUHfzZgLPowo^(E+iHbf0ufzaOnDz5SeBBFg35se3yd8cjd`9(YqI{FD=r|6!Q5wS}V1dGCMpPTYm<mcP(2DHs4MXteXA4F}&7j?q8jH^-(>z;oC;xroD72~Zthgq%Y3Tc}ftvT5Z&AfT$;3P~4co-(hW7Zz%#MI+En3LD8I6XRmjX{>9#pHlCMj~8Yt=p+eL?Ak)7?OPCqMI|02>=F=RRSL5Vea~&sv&YI^^8!Z`WhGh?7rc&1;@jAoZ>6{Ja^!A6u$5j1g4B1H!%C;d$JakVhZrwhqE{kI#ws|e*I%hV#JQX^y`8CIHaC@`wFF^yTk08R4cR;-Vo7c_()vOZ4@;es@?%xh<R{eMtW*$$#Vhz(V#ENhZY9QR0pigxFUuk<pI(5U)<lzhABtZp&&=tc`zZ8r6-?J#UkRlczQ3Kk0ZX`COKwYKYP9E>ZW1RddHP8#eE|8tE`f%5ZrI$EICnkxd?iZ3q!Y?pk=l~{WC7ALv#w<5T9(&?2_jh<M6fW+7;=v&ozy(KJgi9-!n;laH^Z%4*TFU+dhU9_Ns1(UmPQX%2(<&1RpuM$$+B$oI!x|11G#7v>_w#_-pjGi5j;fp~gd*rMB(Hy*8bGKQn&$e|86IoZ#qs!bE>^jr3+SYLM}kqUzz(a&aP`U+-Matj$$fjGH#8toUkP!QkL@_0}Vuo;Y`rA&?$caB?iKSI{lIX+C8<fqM5;-r2e_&%l!sQ=l5%ZX^P&BpEoapqfsTgIE>gU`03IrcItfUd|H_lKA?g&uP{k0jH{Muno43e8nkTIHCMNc6qR=$L^lDu~;eroy1ly9PmAC(h6DR-eqT^S4Z92R05R!S~Y~$l6r_4u(V?mClWJFO#Plr>B}da3~cIV%jx{L*&E2<n=~6^$1}+WZ?)npR>>^PulIU!Y1-NS1bJ~5iMYAPSqzhU4Z-YlBY?iSt!K0klP{4T=`2l%w~8RQ*+tvtuxdTcgRRcHigBs71|!0)fwI<WpT|!tEA>G$Cd(MNsbd{-q%{$PUxbA3$dvi%0ZmbLA9>9GV(CaF%^VF7`;LyEru>HVewXE+t?DEgqt{z0p_zw2s3h?wFa5i@qDoj&`5ge?pwTSXe#(&trrSe7b(Hn|c$@qk=AL=Im&jCCvi#S{M>$ua6+-8PBqd-!C2$5GN8l7Ub{=|DhN6;$2{!2TG=ZKw=7p{FZ!)dhNtN#Om0d+p$fkPf>1_tDv380Et5Kk(u?DgKE{WeM2O_iByq))fXdubJ&J+7t>kuDQq7?odO8cAS_^m+kE}b@;L1acx%(ynL4U$e})v>tY*bu?p&qgS1Xvw#ye3l19rMo^JH4`n3<obld(aNub73>-NcOlIOR8~R%CrVQqRpmHh1z4w^qp(<JdySh^b~^veNQSMMfSx38Yimy3lqAkFbC!{)b)7p@*B3>cM&{E7)&qb+Y#+voI}|tAickou;o2ENu{`SMB*5|<HtuYM%X$MnF>^fT(~Sr(BFD-^c{O()#5>HTikfSypue~v*~TVZH|}5sQl`2+8N${?S({HxPg9xsrZG8#(3={nUnuGtvUlBAT1{!Wv9s_x-9%>kTCf-@eLed;e=hQN<ju>mYobQNLZ*_W=Z^2N?)=Wj`TEvY%>g9XS@yvwS9vT~5zoz1;EXHMXl>or9+{T0sR-8<<oG~+U-Lu0<fJZ#avL2TjSjhsRbh$FCAm=fAgxkT;-6?&zIeHV9f_h>*a?}f_z!?G9H8C4E@AY*Cz4dOQ6v?6ph(yv6MDP0jb^LBG)x=!i|Pt?w#5g*7!wWR1NyRfXwkpg?&nbogtubuqpAVEagnd!S4i=QDUJv>DT0~YlJIydTRo&8K@%-7tKiGITU}eW3t$Lft<k=QA!#r0q&^#%%*o7Ue>6R@i*wUV^VBj2*PmnB0Ul{aPI{EU*@Ih2ER=7hO4*4R*Q;BJwLnd58_d#kS7?u}Mpu1pNOvPqitwh=CG0-Gb($nwtk)iSrz^sGC+2JE2O8p|MKoY;V-2I1-FC21M%pRoKw3?r-@93+=~CZ!BfQ>J*IT%xO%+p^GpokeI&V{pYu1jRHjvY5w#?&LylA7&5wj2-Y*mQ<!ZtX&u^rTK`M|*6MFtv}VN6-L4#@>BSpf_TE&hNCVuDz`9OdQ(@uw<`9eo!XDy!$gaYB;LwvNRf<I(ri#VjE(x|36$#8W|zX#PUIXACQFXCuJOO?XjiJz8%Z{7du?z|C--7Z1nNGw|3UgXK)(@C>Xm=Jxb5?g#C&jXlb!Wx(DnDO5g)`Dh(IdaE9+H$`J1L##mvPL%jVsiEbHA(zTKq^2XP{1*i{!}cM*6I;q%zu_=-%;RW)rwpJr3Sm&#X)oHK1iQced3=O;S7)0eFUkAFIT%0(P%)01RK?mHikv5hL&sQ;jo~5^D`hLXwS3u*f{0rrnW>i@_oLwZ_$6=FNWuvj>7f%5lepU&tCn_jgI}FD*I&MV{YR0ZQ9Q+CtnjHN$+-$bP=RsZD%ywPJr9)g(}?=nt?SP~n1aNR!*a9O`_BoR?3g~-?NFrMi=qCJHv#sUtyxcVQm*kN-dw@+k%33Htz;CkiU%F}faD_UaHzE_7a|qj9_#9^kjU*&*+n2V;Df<|=O&)eqKPR_vG*pyW5mrP*C3F_Wp(bBVv95MxP52^i}M#da$jSk@9rGIgO{(5w$IF7UUWTBSzFmQow}+`RevI#%H-Y={#vYhQaI0SrhBZDu)Wi`H2FTdJAXvg+eyyPOSNc+^o-xgIufNSbyHHM4Na)2zm>R};!dEJha}S~1P&8d)t6LHE{-sjSXU)F)A+8ka*Er*<98Us7_+1lnXZgzY0{o3s>R3^du=T#Slq}_1loo|`CmdWzj3XB<DcrDqpF}<fDs^?wt!-E8kuK^yC?E3LL!?0rYTh@vUI2?<qQFW=XR&8#o#Fnc5Ku`ZheQJzz4!y1;+W{;LVul^O}Nx2zvsV$5_qykknE0o<$R}MlJRQ)<RyPCUC<3t!pq7tJ;d)2xb#J?e>K=T@_Q?A^830FWYy`5^Zf|83-VPz9h7jRvm3Fps2%L{LAa>$xN!deg)0~!m%Cxt*KMB>vtijOpB1USx!SAq1SeMRQ^mHgBYd%7ci)dG(6;@-f(NQm;h|FqiM4b0am+B*xDPiXr;|?wEvQNp?ij$&N`I0z`Hu3TfpsRf1T9`RczALm>$nH4?2Ij(Oe=02+A|ZdY#Y^VnXWV)VjUDy4dno_@2j;y@Eht)6TtO8muR#v53&p&c{NpCO5SMD8Q&7paxhX|6y{<x&LvQrrD`ccKxc+AmlI^?bm6QNz>8s*cRN>Uf@<3O2blviWd3t+|VF--F2}1U$G=%MlP=A98)l$qHdjx8(e&_FM|mJcY~UW2OSfVW2w^eVH&nV-LRXIp!NNh2W-7%$w(QrjK->cY0q{A!lJ|<PE!S)2p&qp+H)~+XSgk!^H))&_~<qykLN*5fv{dj^)(-CNo+s1r<xgQqHU)FoiLv<n9wF9OSqtzEyI0v%%Y~ydbfOG<~+-`mii#e7dq$#AmbcaNjcKC=dtF=f<t@2!xv+t0^O=BDWvDOIZF|06Op|{DDfRjWlCWyTfQ4Rq@#k*!&Ri7X4F4Bv&DB^vk>dbXgrbb$}C;p{QIAhGY=-us4WCmDN)&!CnLEo$nrB*+x~M$g#xD<N7h?>;<X&6xV0JaO92f4wNGYD#wj)xz5RWGS_Ui4fQ1PQ58KDHd+hNreVI4BJVmb5fe1xaDBSuVpRBKif=mhnmTJ~PanY^o<Il;;WMV3D73i>yp$w!xOA8iA(cEVmByX<C>uoPUi67S9H>FI*m#ReC`C;Em8p&dVi#5%_&?xV}5Jlp^vh2GoK-p)lSSy*5%{X1yTb}5JTEK$gz*fp5DJT$^CI&E4W!Cb}VGEV%5)-_Wmo#Uu*oqiHCrPg$o1Q+G=M<`?pPG#sjJr+E1qq3mZI?n$Nn&0gm=Knt+AG|6yVnWATk)#iwkb=#ffV`t8-Ce=e3=>=DrY%Xyf!oULJH67*i^D{dvfbs{ORtwI0Ouy3zcobrG}(nL+Efv)ANIVFi(vUKK@=rp~54t!c}DTRAwdMz7sf9PuXfgQs4ZhaNk1!B+9O6I`oq`RVv!`wP?UE1_*L)_Gr861MQmD*vsdxDdJm?APm{~Bao;TECdir@Pe4w5gPS>GApLp+RAH8Y&W0>AStF4;YZPizy~Bt4hwH=`&=$8(mc3PhtQxf_bpW~Z36ADY+x+%y-@xFVFpkII>-^JWSVL%Gc8j}wx$<pGwUoY?ZrGU*MeH#uzeAAdO8g9=6Y7DxCR}_B1wa7+HW;T))AR7Zj#IB)I}MCQe~o;su67q+RRBVrFK3>c@IqMjwo9imNW3ZtDL%);=)~t#q$a`PE#k{BGodIgly#W<PNHa$CPSDQ)7kJ^mH2;Efb8D&1mJq>-ZO|Itsl#=uy_ORJ8Dndb>l#=>>x!`xY4TArSj~cNm03j&|EP&zC53!EmZvYB;=PI*%*bLT=^gKRg;?`ZzR!;bm}3BuL{9%!;A__7fX{LQz|&N5@iKiqFSqAqQoP#NW|I^Lb+mSs9&FPQ%58FT(XSm6GHx5_hfDtg!fDnX9;RZ8Z&g5{D~w71p2Ql%Q)-Zp+uP&^l8_#M*8)85{wk92Qe1tHU7z(dh*%a#^N5i*YV)rl%x2GKk>v)_bxRF#{!htP7|E9I+?Lut$);*5<gGR+lP-@QI9jc8g^=^gYxm7{h{`zw7{{D>zBjs$Rqij^i$0$|%n~eI{VugaBK|O1YzyPq)ykoy|XQ=og}@l>OVcokZvD#@Yi7mZ=jnUm&)JI$iHnI+2G6q>qg1OX;{5<EecF3Yb~jo3_hVLzQkzN{8%HN}ngx+7I;Xi5)Ai#e1Bh(iEoRKS?7A&wJq=qImwJG)*wpc5I^vT_$w_g0zKX4MXgQ+&nG9h|tK>1mhl!j9CWoJwq`Re{3G#G9K_aJtbfRGp!wHefPo^etmd>eHRn)kq$!bekc`Zm|EiPkToVfLReXVzWiB)=ro#`Vg3zKbA!z2Wv+u@nS!&Bga9pht99I}3hm!YKm;`Q+@|^qI>vg1G*rk-rK1K14W4syFVdCdWP@!T92D@NlYtrYfMfGm1}REmE}R>DcBoZep~b6^F{L`n?5(8w&`;(F-_2Ztpw=l^Zlm&x<eWa`2vJ72iB0%522EcZl8L^Y9J|0=@n3?NkGr>;N4MEO2xJ19ZB;!$ewzp`pZP#5e3%!*yP!GV7QVZuag@rVNKsTq4ojF5h5`9%8GXY0u$%<PU1+JX;I;j!FW4HD70IFiJJO;wkOcm<C5TuRgD5gD*rKTFB7P(dpZ+L7MW=xTL02i1!A@jFn%EVdH_GRLI|Qt1z-lMYSwk<B5(E=#J*FidCA7gX!!%W!ukmE!3C+o#P(>^Bm(r?}kQwoTP6~dgW)?tWuxdGDlJ2y1sH57y4o+2PSI=ZaGzgJJ%8ry?^=o)@+0N5EjlnZ5)md6)N!K|gBW39lHY>bzpMxxZn&;a5e_GLQ^Pw!Iz%}NWTR`#}n^_K=qeSo1jHrPL;~J>R*KjtKY%R5maQ;-rN+Wkv@0jN-6iVVOEbpe3M!wRyE-F>X2T#J$@B(#q`0!_jG}OtMqnsT*hf}@wE;{3~!#%~>rkXa0_>Qjujuz#<HZ#3NC=Bb}J|Roma$exe@KK@18Fo1N*sSKqiU@`CKo0@Y*#73FFJi~gP&Rzz+*t=ZYUUL6_LipE<0MGt@G~KqjqHby%P^veCDZxL;W*sL0`Qw%=lNYiiN!z(+99!`QAu{K(MEKJ{Sj;RoHU?_AJYLfixW*nm89jrT9A|m8iNBJBzWfp4kozOO-mun1tLD4;<0$ZlH;0EdBy7^ZXYgVKPb)BA$oDXi?7X9tdm#KPtJOwdAwZ6<L%Ov7i=?I7<}O|p8b+w!t`3@;v`~Yg3?3u=XraQhL9Bk7T($-lWuh(0%8uW98<N<R%53++F03FIb{Q77oT0p-Y;y7H(61t>3*=y5cHC%H3)I41nyT1v|~p#X!*Y5s9_5%(*k{<TAtmuLQ>newVo#uP{CLuA0ciTl*)&*WQ=`^FoqXAP;^d)8y1!xT^6;8MZCNfWGcY(?VNo^g-T2-6918QZw=)QXt0XOQSndVsd#@ZVt02eg1K|UjQUUkBl1sZceX@8B1*Kbk&5Rb;gO6;OLRyng@Kqk@fj$Lly!W|=V2@jY9&$`V3<55@of9kfw7*Sy;SJRb9dWVlwR0^8Z0Ry5%1^hS+ovuRR!V$rXI=k>aHtSEOo(S)<|Hn!F;2oAyH7nVCDJ}Y$%oA(4I`G7A#xYo+-m>I4U{jg7?%^l+S-{<m4FP<z$}_6GL`wpLAC6vZNxn2ct^{Np^!{Ct!Lz!ZqJ4mg1C#bhxRlV^~01$GkWnGh7bQF7moO5;G2~s<;`r{1UwgsR~&<oDlolZAK^vyjtyq+0n0ph8&ohb>0B*+*`jwC{bTKM5)t9?X#wfRD#!P1Bv@DYovJSTJ5;4Z%6aEH0*-wn-#nx9+`9)y@aVyq0)K2y{09hjU&#xd=Pm8E$%0E7nM3AElLHunDEAUDgZI|;nMp-=Ob%W;PK^cCP<^@HSQ#g%6Sr8-6E$<+zX!hJOoV@yG59sQW|%Zl5Ww|?nyi`H@0!=D6wG`{SUtMXayFkNRgDJ0;*Q2l|hS8iz7TvD@#rUX?n)<tkPsUvskg;YfrWj6B?I-DTQS^+InyAy2^gak_XnB&|5A((bVk8r?vCbu`VXf$`ZLq4wKda$6o4@JYh*=@^l75au!1AbR6&Fq-`A5+D*!&_&G0DM6P^i_)r7K5;E0rm(r#0`OFwfABF6OwpOw(EL7_D+kQbqwP@HNjgxi4MPF1qZpw&GI^zLQUjC{X2r>PdNfIgA<irVux7Bvtmd9bGRNDOplix$(#sQ7-bOPQVOsBT4QVFjeRu!7*roFt9;pio748ADHP;6b*c`jU)nxW68^g2O#S*b@dmtAF$ELH|n41<`D8Gn8Ik72K{RtV^H?6uCc(T~*$vZp;@D_G<ZA*9F0G4jp=@k0oaM~^<`v9%#-K#m#G6JxgaU<ifldKXU;n$^_c*E)TrM?w%854@V(wgc9fU7_$7ycY0m(uza{)@k3}oWViYbVI0tl^z9eYS3eNVDpHTXtSrdT*;UQej&kCYtrikY$RKF9?Rh*jppXT9$=}G%CnoP%+%rCP3EBa!nLfJ%Np<+eFs*Ys)*=@TTpu?1G#`;Fdl#&Mr@1`0F&&d{CLK#q~5$oqdMgl%qN|^9*;+RsK6v6e$fO`sK}QJxuz&rxnwSH$oqo8An{?vG!=Fvklq#6Ffq26^Gizu726M<p4l_?3Ly~2UWlo&Q9FSlthFyGWVo=y-4#3rC?$^K>n-6O#T_EmVEq+`A1CCo1Q?h;w1;+&(?pmYP;A$M%CObHZy55SKGS^4L}V62<4)6xZ?I`qWtdQBCt;<5+vVou<!C>awN=&kCU|Z#YG@;e-3FvIR6${2Li%88&-q%MmzOHVJIasJa|t3WdG2Fx_2e{~?5R~J-4ZQ4;2t`nNNu5R>B41lgiwSps;HPy)QsRo(nqR#kh3I2Ef+pUaxwI3M&MnvNWkrq@Z)8Z**LHgcP2ykt{YQhJuH}q1(3md>3L{;qq^hcp?rQ|mS=xE2(Ei=H5zbmJY|{G@{q!*7QdRpkE8k?jGH5-Mz3ia$BEV8fLi$)R++v!-qrt?zQ(&xCX35i(s(o=T8D3pU@okX-d@#=SNp()#aSnuu7$)t4M{)XPz%x`_GCXQE-*cv4_kq>s`8N#C~n-L+y7cY6Ph7aO#eqfj7*~g0-QAAw{%8#Y2%6UVbWUVIb&FWCY{Hf!?3v3Ptk;A{;)z0g#5G4oe9D|07fi+z=9SIN}zN9mkLQo-uBdzye!4xAT02O3sHlTLf?s2EC|e1?6Nhu5qYEjG%5&}od9o@iKB|3bU0N^-hQk3l8O8RLIj!c89k;53$P!{BK<c#J3Af&fc+q>NrcnH+WqSle@;0ClV=Gj9Ycq*EH)*7BSCn&R^;)lWu;hG0Ppyy8FTuk;IZLE)&eta3KF}1wk1}~BS-X_dY}U*df(-|ApkhozS-&l3++xyw>DFQbw@H(#Im9)#-Y8w-IEOmHuo%D7^Z!zXw$mv<}Ej_d|He11+LYPUj>E=+l&lq>w~RWRw65~U?nNb3kJ-?=B}DS0#fVI4qZ%?oG!Pfx=kuf)HOZNP3KEUkLPsLQVfyJo0laJdn5L0RnX7d-HXt%*tZCfFpNtQ6hsqPo`)WVQt+9uBOzRrh$7wg0M-aX{06AbVh2<y2u_>~sUd9yNt;}%l|navZ$cMT!%Bsb-zVpvU(rQyIn_V@K*1R*t8@85CG#C};KvLnCaRvMU8S9$D!YpmD2Ay_AV*T6bog?4^-lD4f_eISf%M!5E|1R*C@x=8U&r*7aH*H0Uor%fkwLs7J4zo!k`TB$OAb&h#;lq2^>G84toX&{y@9rDfkr&{EpX}q+#sNRsH#mp<5iqYc#hJcSeq5wz|Pb%BByC5EP5|TPxZ@Z#^krfB_HOv4ICgmzgw(hOtuhGNC+QsD_JW7`I)J(+kkrMbAt$%KGF&u+CtGMuLTyMD6GVOeI&!<<g>cVtU!YC=fn%DD2n6_jt|oG{3PAbCPxD$Z71GDw7gRbVT7-?^f_7md*g}odWPKMG-jZQ2#@4e@Wbw{&%d<Ak}1q00tL{?axe9c4~XLP-L*@7fd|vVR>h91qi>&aMV{wCN30*zD{{w8lS`TG*rUD{MoTGXq+$ueMrO?JcU2aGZC}ERj#i4AThb;9o~Wsl&aeyMieIK0snCiV_RKJKK5T+JqXyJ3bFxlrK0$J+O1;xG|F5GjOuv$D9;WC6#%HAeQ<gVVOko8q`qWiXeUh@fLiL<hPLlWf5^$AAd?3Y7?F5fw99UK>hptO*R>Brh%Qcp!3ye!z_LnO3_!Q1Vo|-Z~r{I%E2899eF#Us4LzK-7^2B5tXS6K_$`Znp+o_ksh*oPy6ue6){jB7Qb{>eKH<#i9J~`KgjnH~ZAi(y0j9b`SVvTYg;XU6XMMWheeM&P<YHzWs@+Ce4co*ToA&Jny=(No6Oa21T?kJp*ObvvB7qRn503h2#-{~gEfR68JI!8KwP&<t;&Kbs+m=nZ51HVGmQQB$~xM-Sz@)8j6B_@9S_1BN@0N51zxbMF||3`YGb_IzDzu$-)to-jmg;-8oUm}88oWgXF>5Fu9;|#bMGQKxFNYrw)j!o~z&W!a30Ths=YlhJI$-QEECB2CzSdu1Q(N1D-sw%foFMp5FF0{Y&pK5MnXlfSP-)_4;&9EI>DCtyYB}q##U9|9wE82i?0B$u3T{H1WN8>UuJY5e)s)p%U0pj*FD-OSJO<cj71qBWFTDz&8i;WjZGZMY@tYA8qnAK-OIb~2fKKJ}+Cp%u>j4RFQ_z=&z3#6t7EgNuZYK8hpIs@tHZ+e1nLmlR*{Z{GHrVuo33Qpm(QU?IwO7N)Cy|gqo5eM_jKfnHChLyYXo^{G&yhjGkNEHoQP4TH1tJExFZP9pZ`Ik@0Up|JvG+K3Hzzw3OOng_xS{8w0`TkyCKgWrAT~5vQF#h!E(_34(g>pjma>!8?y+VH<cX&_hU$ST1=DP<)2U)I={oPR$=8#kHXE_vHaP{e)GDRLEMG(CQ0Fvy+rs5JQh0ep1C4OYUPT!}nep+Itve8)tlJo#3<o<UhESz=g!r1@6{{7oufBB!keEqnlm~U@^s{#7*3=sfZQlt=>+0NM)rd(L_Z-t&ikKL4I0!lTtuOHx0Zv+E9{eOJ|I!F8IEmR1nh~4}7ogYe^R<*Ij8V1V&dF!~VHf5>GJY1kjApQl#Nt2|Jkg(6w|I%6=lx?~!L%x60ZJHq9+g0Gzp^%Yvfcv7x#R1e)LC(v`^vd*!ksfh`7M00B+!h}}ux1o(ywcxl)BE6)c!8;>ZH}Knia2w!2|54j&%wBKaN#4$0%Jh|?;LJm-F_6l=4!p;oCTjBHUq;40kpv`Gh|L<@@n0s^(UYJp=fWuF01voy3b)BwRc-z)S&S4bSO0jS0ME?ckAK1<fLw|MoyKBukyX(e)&qUp}<q}o4oQko5KIoTZPIEDO%_6d_vwq_=nX$Oy;1x|JLx)%l0{6Uk}9s+0D4>ifjg+O#I>c$MB=<O-P_3{P?#uHK4z;KinM{Vk)AJgKyDsXPZ3iw^Q~4z|se|!w5fjffYj=AbCSFBblJXhYM?ARIKpsSQOz#8>h@5vn!+Pg$ZsUU~@iK(EtT3pUR8}aI?yx3HT&YfiEj@&Z5k_9C(OOpl!el+O>s7OI7eiv5+SHqy9qEZ`N8)x!$UDgWDP5g&i#NI1BvK>t!q_(#tVudY(--d%+E}3e{&Z0?=^b<;`9CR7(R~lMVl-=fhl8L}NAarO?*Qux_?#uFLQGgEhe+!~i9ybqK!=Si-CM7=X`T!<h&3Mu!xH^Y@xU|1tauk5`zQ%QAhgEmK-sqblDq7r3=hYS&Dhv8@xCZ(slR<=fZr$IF%e`m&N_JpT3T-$|+<>dzlYR-R|o^J7}MMBN8$ez{X^CnYv!csp_b0aMHjxBqW`<NONZbUfDOox82hTn0q&12W}C)!{#F%0cMAnF)+@)+adnAN{#zdR>w{|6|XHX{iVhJ|YFG2VJG{ga1*^oZcI#xL@6N!MeP(o%Ho@$L74W>KEVq=XuWWANTm_`$w_IbsWa_X<OtTjA*YT0j<^zzwNmU?*9HUU;h5v-@d$0<k!<j@V)x=zyAAp{D+5nURi6ue^gQ(1su2czh?Z4%O9SHlE8%YyUw(+?|<^`---&B_N|6bkq>ye&cyR!eZt#66=i10Zexfq`{3=or~L{aM{QUl+xg-nxbTb5pO*Y)^LEsb9#cWZxRk)RQHi)?T}2C&-D3z()~fZ0gk?$QIvPVaUwT|^*2Km?68cHx4X-}PoPSOl==tuTLMrK8I?gieV5)~!yI-8<ePNo}`_A=aKK^>H-;p)%O}ipO8lE`u2A`MAx87*e+)4scahC}tFVr;5DoiNokkM~;+JqKNj(b+TvYs-k;Zf+Jpz_xGhAF6Ylx}R)Ca6Azh-7S9m<Qzbl!AdD@cPOVfaaxIb^_Fo)1<e8ySw%kjTu@N1riB5@}z#@XIIFkV{(z6qs9Z~-%~MIu|DQL!_4)0dgDDQvC*N?ZkvdEW2DU(lSe$%vz*@kgP$^IERsI+ryNT4w*S3k%MmGqMORkkVt7hNY>y?{?BdFTMJZlNzOQ4&Mn6xk3o^l{W8IIPO|RGI-<{14>js30W23c}t8ctloz2mZkq)*)>tnqmecdiH%YeD%Ctucd&#*DJ-vg6m(3=t1YK<*#)Wz{+1ydzOz9(FGcr+!YHZ=xQ#nWFV^bEF?A_^Y}P;kRUc2yfN$0-95vORtfB2frU_7mhpTeSFISVDXX>fW83a$o`duYOlm4S3S`(B7pIjkI8Ea+Ib6HC+o!S*Q>Ct9QY5no>DK+E&!=F=HJWWwe$V7j;w`n*}^>jABH-`EhG@THh}&LC<C_nL^0O7pT4jz0W2h;>AE{?|&7S`2!KrK8uLP1IxVCw)XrY9tSP`gt0?ai^#^<FtJM!1dGC=lX{?C$j`Um4d|Oqid=)&K8V_kFY1JG8CRto);<3O#A!6PE5=)Q4zpU(6%sdfjQf%snz_)-!AY1B@Gwk5J>eRl6O)hcU`}4Y;`HbMb_S*K!5stI7>RIswQj2_QGw``Vo36lt8UIXCIA>fRtb2Jhq>#A%7)0LWXZ%vT~sB%#+5(2Z#eD2@o*le_{u)d9e5puFFXZ-DdWct%s%;^tOuo-0zCKOEDnT@)ycbG|Jc$Pu_G}3dZ0lLsVCpQLdodvF#9GI3oV5=M0FWH5*KtEMGc3lcfc279vqmFo|<CvT!DWy=!^QHg~2k}0V^}EsG&%GK(zfA_xG}6%F%Tw=n-}vOsHh($!Aoth<GlZ-V5jBh_AOvjv3d_Uaz{k>6o<MaV1P~pUC|xtK=#a_uDv2PSjm4f?njp(CsE@nXOR&jEnLRodP$+CmS@o<ax$8e66~+Xs^4gEShU*mx<!r<-p+WR}zEQ{OQfeGuuDaqb0W(5SRyg>M<55Y7n~)c1FZyE$X;8V}t-69T@11YAvsOa1T<$TzPI#k=u`MTc-U26QFAs>i0wB7uBhXRr-tsQ3?6W&?o8#<vp$L3>2Rslq^8)ha}uK8QKXIBZHj{<{C$Vu3C_N@0xc;Xi49qO*yB@Y$$rP8j4mW5^5@Z{Z*V8+8XM_nQ>^;(Sx3PX?t_p<?-NWB5|PL&_||+BK{z<yT!(hRBl?)NwWS@-4+9%iEco3#GzO1y0Hhhs-B(YQjmm1j5d|U?|h1<Y1)Hhh-Gfmw9;_}(qPkgTpd!uG0Hi>#5zmf6yx8J9lD4dYYCd?Y@<Z*yzKpBs$L7{f@uTM*={@cMW(H-^3~BYWBt{6r!4K|R$DPo6C3yB{oL#Q_I=Zjp67=`^yNd{<?(G&k8R$z*ZBKM7&*)4^6;nE;mdNjh=>=61$KRvrixJOQ$xIUfm`+ENi<%|#OAf>-aC~H5=N4xXb^Dt3D#?IPVc3Bx-*I22JbODjX<)AH1W6MKE?|1B+k3MgP1I3`+)}HUPHi#{ojL+&ljx#7?X*^*R=`@WNpU{l!x9WYj`7#c^qvPfl`-fzAQpjZw9+2+%*(67xlcoxO81tz?ar*^TNyPrX>A_X_>|)!WB1WO1*K`QocXB%SuWX#BcN}#?7>bP{Z@H3Wlh4Ml?*2Sn)Rf`x$tiB*_aWi)pVUwSzL2j}&0KlNQngQDo{@7~}Lk-QA%H*84ykB{eu^4&B5@!7qDcXE}T%WOGZcI%2hw8pjs$owauI0jGlDkBEBb$k?_j%R8d8^q{dpDf~*fS++HH0gg7?99#_DCI`m?t?Ttm{%^B$fJIE#^@g2fQ0uJCvfUdI)b;ySo(Q0kByyoKLpLEN%XV?*19(l9!g&<UBCdg1SBsXd7}1hk5eT#Vc0id9Rqj-b-BBDHQkKIVjz?`?>ePS$qyZ)ctVemqf)gp;=-0!&LIQAFz&%7GZ+W4~L$R+-O;9|#z$?%u^mBK%WiuC-qgRq4`FLrU=QzuQL00A`<|dkGv6}+S7<*r-9p{OdWw{Q;`?t<C@&+^}SP>qmhTJd@p;YHEwS<eSOnU)476Vzr$lhv9J0*6)=xshzh4L#^3e1!eY%Ai5=M?L+$L&yPVWj5Ka=$!lOd)o1IdI2NZtqJE#Werm<+%?(n1uY4K+-7N@7XryU1C;-3Be1N#DlIK=8-0SEjn=|OXLADjK|=bLbRgsKGj-w>@@v!Oev(g6!qlmJwwk3o<o|IDiCP;H2O|2KBX2U$~x;eDJ(d;b4*AJl*&kKQ+*2>o4tT0ve1H-rf{>e8<BRyk+5<mpz+AP&qPeX>!RxrWE=envv@Jy8oQ5n3i!rFn26skhSdn#cUM%B*%=d$6PDL@3%p<o!PhvXfwWetCyt5Dq~1P0&$c7v1}33{*;xGu?e%{&J<xObxY?bn)-||42{{#9@6NimU`u*X@q^xxFiGubr21UCG9C)JFko#>YzIwY7*jxzQ&e1f*^r>hHP>{w1uiD^^w#NiEo8EPoZi?e6zI|q{7eUnMr5Uw6#CM0H?oG`OUZq{C2$Tk$UlbeoOm2Y#MYM^Z(%N$j#b-h8mj+3S2|94He_q*T_TbjRg=VpirD;CYl~K)F#i8|Ea>iX8{?ke3UR86YodfbOrB7VEWp<w+WC~)c%Qxg4(bW`Si#>#W(Ig0m`rjVQWS!=j}fMf!<gpak7S+}=Q6y;;)9kR2Yo#nJ^G0b9g?=T#SQjkXF?DJ-0c^M>11Hopm4^Y6QpbLn&2;AJbb~o`c|z9^kqC|@GsFnU|m5TFu8h{Bkzp$ThWJR&0C0+Zwg14o3p?L1Wmj-HIU9n>&(#`@-X-gY1qYxKOCE8+&r5L`MAp)U{cbxk{Q_Qy%NO~!azL_@YSFET7Niu!1(V9v0QA}lW|;5jNt7vp*`>R=R{k;XMKJtcjQw<F-B>m*(Ba7blfE?3?fl2g3h>><NrboHSOnP%Us8Wo6ww&X;7KG_}gn)(*$bleWEHrJ2}Yzi;xazO;C%~YI)#Pr}L)z%h!vdpxs~7C4g8OuPSbQ+?R2m<iLH<3I~l&bsjo{;<m`}dr+6^RXa;tIrly6#APZDP~}qMN+1#k0p18%kW0CMh&Yr0<dc;|G~~#chCn<H0ppArSC!;-3JoYe&)$h|Av?~l;fUhsDl$8awJsNU`URySlnlhKZni!A^;c}i9@;rM_&KX%l@#)_U98qCt;6vq`6=t_OB(c>8$>SAW34)e8Z#@Kh@kw^G6BqdvPEc%Po+hQI?k!fF#)7DF(ND88%z%&f5vJ=ocImK6^r>UyI{(=89SZi>}s&&pH@7~DASoR3*;7MX$7xo+j5eFJJ{k^(KapdigZhxSWZ03)e84a+L7KTXg!t)QLK!|Qcn!Alzfb+P*AyF-|9u_=slR2eMw|KdkBOA6S^w!5tl|*yoT2FI)G~ictV$Mr(snMZ*7ASv%5*{>dng;Hs%JyizN2?)wAUX)n2^C-zn04^y`kcLb{-NPx?=}PvzOrpkO?W<PT||90t6eYI6EL!NH;d960=<z#v9)DGRpJMo79~)PDCVi*S05_w0`WEg2_^!D4YK&!75I(zpXOlw;0NF`%YW#}zlYB6We&9Fr7#QTdrr+UZ-JB)OQ_VSs&PiYfoT0uIJy10rFPA348iwI9dv7}Pcn2r)Zxt^-<@|Fc)99rg2brWr6dghXfo){~8{d**^vJsvJ?sHUK4W4~8V`oEd1)z=#c6YZe4C~{FByKTm*1ly_Ld~>P^BpS=vq~i*_fl748<Y8j18XeuSwV}{RgboUK$uZ#tQ)jdxyRSx7*bz!NvBU{rvKn!*Xz_wkLV}fVI;OHhC*ir|B>VX%XPIV+oOEv#Nd$73j06iJNdyhHwC!<_8*VpnLsJ%CyuR-v=>!g+Ttv=KK5L^S3B6JKqwl#O;A@fTsGJ%2vpgK^!35}Qp`szvD5w@B9^a;9c21oEx51dI$uj_P>Z9oICX>GFkvul`fS=w9>7kLrKe#G{w#o|1qy@t>HIi0HoSwryoWqAE$luBf7{RF^{{|EDS=B2$)fN<8R8nZ3Gf}O;7m2|jix>Qt^b2S=Bo*#N%rifHmEr}ytkIXW@k1K5_%r7@j}OYnf~;82q_@n%@d>Y6lB_f@DYD|gF1ENDu@rg#bw`&yq9x^2bE>6fXTZF9xFDirlh3<XRpC+CDQqcLvPo`PI}}T|twjEkORl9OeoC1Zq&Ki?!A%2Lt&A0JC35h}yrq-&18zZ>x4GT|Sb8&3y1P&l9*vw$xC5aDFrLK-?0QD_NlWaF{WW+#FmR-lUQzSU(EECub=g$dd<;M@p=#uG-cu4d4HP~msHi=5%=+#YuJRE2h%8W|3jFa|8k#0kwHOe{wF>eAc6;n*{En(1RaLfMhW2S|tORr@7=DEUGD02SQ_GhuUt*a#SgK5Fp#lX`j1nA8l><$$$yQPgj+6q!f|coxhO=RDh5An26mu+Dw%F?thD;Qg28%?-3q2-3(~l%p3566l1rO)7f>Y2!)sdTttXh!;@ZS&-#8-Ta-k=-gnD{)C)huAEjP-$Sy-6uR!8!oqD{mbVh7!LzE{O`mPfe$i=m4wVGh;qaNO;gARNZENvjHmVPo`{xFN3Qy{$P%NW=;M0>#sA-1^whQ$Vv%z^Ree}xBQyVCCLFQ!b#&cz%UP@ih1_?T>E8rVzOMR=u^zZxL{S56M`GeKk6FAXo1XrAx2-NF)i<TF)l@t^4Y=#H%i=$fX?sba};6{R$?j5EsH+Et<F>|v1E=JT~U=rmj#?~=J6a`J;!k|6KO=)gk}w#cJrPb!bNR$FJB{ci!_bSy@K234Ky4_!FDdtZg_L+$#Uq7OT1)LU^|>VTHw@jK7aY`*ZgdC7P8swWJTnxV-an$<%5uBzy9hbd^{ydr_f`uthl3|T{$=0LaS{Za5sXF2bcTxhpQI*>isSN-p40zsvn=5{3GszU~B-Pn%&8xXgnRsY2A<{2d9RXLTAPDI!Ro`4Y4XpXyW}^6j(kEQWTjumDidRw^f9nNolt{;;T5)LcroBc>?8K9ru$h@&ubh?jbnfcGA@LAz(WINP?YwoB8inS`Z@QP;xMqryCOryEex{c6T?gU>J?mzBk<qIDWA4Jdr`)r#5ingo~g?EjsfFg=D)I&<BBx+0#iW74Kwi6{o0-*)}L=6t5k8oC*m5)d10&OD>OK#zX}Jz`@xic2I@1Q573w>I(w6W*54(K8bd~LWVdA(uNxN87-cmbfx<~b;j%3VDsq6FNyQQv#d-_qy96Klmf?fo$zC1bP;O8^sl2Cz?2y|g_%<2O$h<l9PP<`87Me@N<#-yXv~iKh}8Q1OiX8`nXFg}Y@k)S<aAWbyCiE~ez`Ci%3H7Vtzp^RT|o~?tv`{mc<oZO<D)`EP&|7^Hrb#(FX^Ty$RkPKX-(~+iA5UCuR=4klqe2lzUu<W;ceo^5Ze<0Iv5M^0M*NZ^yz#n!t`hLzgFs+|G&L&*^T5#mi?Ez=Av0eR+CGeQDKgN(ez-Z2el&3m)w89Jxx|IGsD~-9!a%ybpS0I6j>D+84q`JbF)wOT{><wPKqBE^6GmJ0!E_UUzX(5Z#6AqixW`lT3AqAt<f-pY9SKp_HQ*QtgVD}4kKAzK`mi=8&=cK{FM0irt%oW=YY+#8Pz_MeyiVP3cx>B=*e@Y&ha~V-=4q7`@{Vn6ebxOM<J<=GN3I5vIHnk#k@ZaiQWTq@r!%7DDntdJ*Hh(UFZ!tH+946c&oZyWi?h94Gz&Ihud42D3Kz}zDk5h^n@{#eY%I`e*HH6pCitlpZ-x^fuHgA5X~`9sj~4JG@-&hG)?I-eIRj*>G-j-oPnZbvM|2sgb5@jYLW$`3SNCU_B&=e!Hhr%8rUR(#TCvk#XFmVbU0>Dhy{_-L|eUzxH9B~)1Vw;FLagsROpdUK%FJBp@bcr!TcphIxKyjBb5=dczEb=7W`teqq>7;U4l?CLxS>3Qe)qKj#3j=^>WosU40LG3PRDSID_L7WR%n&5ngnXomrlddhhN#wUwquaTW$eJ7vp~Rc&Z`ZSQlm;Y=G()+=R-)S)25u`aj44<hJemx_p4hkz8meeyrQj6eSR<=3CSezAbIjW_A~r{7cQ?QgykKG#3I)l4bgG3V$(+tY4LR`ud;zewhq05yvTooy=noxwH8A{_mmDAw12j?JDw>_?;mB^Gu=lFiIRmQLzB);dV;^?t^~&M?Eb(KgiBTgGcV2ANOPC7|`CK{i!jH|)0QG+UyoU7nm`Ljjq5qi9BJe;w^R#MJZkEY<<Gpqw~fVMGxRPiWw@q9hyijPAIx8tYcAs7~Kg-{%9IOcl&0q;skS-Y~b{Q+AZz8@8N>uf39hIhHgjq)92F9d%O{{$M+l!6h<ARm@o{DTE}522ljrb9L!NiH!@SOJ)?<{k<Cjp53e?nI5Gn!6>G59s(&<&J?7IW9snDY*+TaO&E=wxqtHKGjwza7TPc%t5m~_TjA_fRhyRqqfJ(~n<q$Js~7JnAIxOR*kMTloSLWwI<kE9>><7@fSye`G_bA543Xj!-VHH+bL?&CYx|679Q9U;?0dF%-oe0rxcpCUDrBh#zrsP0JnZTJ2jpj9y14KUWA&JNJVIir?BO2}CGhj|){mJyHi3ur2-VU?Op3zKw|b8;qDr2}5I8dpF-J>_NY{algjbe~I-{-1enI~S^S&^pEjmp*!N6)B4eM9v=FO&*OQdfj+S(gJg}I0esr>LJkFa&U(0%RdF#y_;FB6fG6#BFX?2^M!2Dy&Usp8Y5>Z^k3xCAUI-cxSGIuJWfscl^-2#4g%+LAx}>3L8>Ld1;27lBCOTMS5$UEd0qbnivV!n4Zzffx<A=~Z7h=tyyhv2){BxTeW@Q;j5(O0Vc3R!bUUazz=$lE!Bpl<`X8x4+-SMwr(!<33bWiQ?y{<m_RN)}|nm$FlD>5)aH4OMl5xT}&3c7B?aT9jCU5qi;IH4EdkUW4s;Kkl6yB@Q^u~_AR9Z$LRa!Jp`Rr8#c|Ic+M04RY&-FPdVo|3e$(<FC!!@M2}Ai08@X$4y{xB2tc#u?JAt2Cd`=~vwZMLEx0kn(mg1SNKbc&waQDO180k<RhL3k9;`uz0J0!_48b5LmPjRnSaj}>wGwXV0O(xs@j2qLuPu!#kZ?^#tZZnR)JT#|J6S4b6(FoUV2p~4aw90GKbGt}{cWb$ow@u^FD?BxmGSeANa`2F-%A9Nk`rhQ)Zqq@tR!2i*npSDBUFgFkJWkA+h(Iwl`QKHb>`9x(IMf84gzvrNJgeQAuFg6(OS-B(}iwNP0aB&-51@XNQ?ifldFbin@aS|!}y|v(=H7Q%N$d8B;42pDe@D@sO9Yg3hlL37p*zK?w%5x;g|+9|Es&Bz|TLMlvA+s&1y!mwk%UO;P;i@VdLwgcB>uUbpu4`Y~{<D-d&);QJbclF7w4LW%&R0<($z*c~Dnd)VXUBTi8A4VOS&VqlUBm{|p&2{$XEumDR)3G)rgISTr(I4j+XY0c_TAg9_!WKNckl;#jK#D29EE?u(l4STz<9J?uz>d4|PHTGmBxOG{3-m5)av3{xH|<!{YO=5z%kc-^MvyGJ-0&rnSYI%RqHwIRs1V#Zfe=tsrvr5Foa36DF;FA~!>M*F}CLfM|=Gwg9Tc<i%>O}kod0NqIlSp}umfg0dGmU`?e&<uovEe{#0WIH3(JaN~sejRH~7qwh`onLiI<ssy|uN+=7Lr3K}hF&Fz4~Q+hb2hE(!T~_S#PImC0)_g0<h^miKnegk3uS_aI&N0t1{ql;ur8jST=vsWR~3FYuEi4TXu56S^R$sBZHR;k_DSANOj3b9{rBh6x2r4P!^@(Kqc2KsU>9Fs$*gwPxKTLSmkdQ#nlG{&@<S_~;|U-`B68mIs+Ud&3G=3GAVj~Qz#7XetmCd3gDxX%_8WIdanQkRiE2YDBP6-tDj97}89j$Z*9(vlp-)s2fO2K#KpI+luH%Zz`Hb>%EQt|uw$PL)LVYKUkxcJ8^gmuwT^*2K2_+Yk$<Q&H3&<VHGm{ou2>KLV|EPXXxGStzFPFs&!egdX>@?u3%XPa-CN`j0n>OE#pKg}B5S?wRi8H%+N$~3dNy{_gISXk$A#R%yB^v4H(mso>Kj}wnsDnBRB^~yjw54<S{aDi>?Rw(2+kCH4^&<j<8;%`^Y;6O{ie*-b(Jy|b59hb57x9>oRLe54BHQ{{$Ta?l4UQYl%_{pDZ{W62y>YCAmvBvv!FrG+L`|4eXUkEqd87hTXT7eb5$PQYyhe#PA6VtKlo{9<Tbj`BK*WW}pK#SX1~|&CDm74^hkW!1Y;^Pq523qbr1!#cdCiO=PkGSK6sy)u5P1B71ErunpqN!2`1oT)iJ5-+B|*`@b5@?*Ay2h9G1)AEBt`B~kGco~g>$rt2Iz6FXWzExj)!V=t?GJpo%t|gN!dx-tW}eG2`3Nuc=`UaZ-r5yOI{?*ah$K#m6r9YxZ5Q|G8G+_XyfocL4*<3U%a|?!>*R0N>;~KqU-2&Dh>rAp)3*`ml?`|chh3ONG>n8k>ch_uAx0wMXZHQ73Gaur#wme4+C;PQv8=CAmEbXy%8Nn1BsY>cz~+@iraycY33Dk$KB2#)Z1p)5E;vCV6`gILh^S0>uCALcZbZgmU<b+cgA)QTm;|hW)XGriba%lw{+C>%A!Zsm>Q7HU?)<*)oM`=Ozm;ky!<VBd~%Y<dJ8BVMO`bxLyX{YJ~rVWW6rL@Pb9EA78sNa>0Ne?XuBewGfaGr>fFCG*2IhXob?>F6oN%X%<Oq%_sBEu4U&LNWMCfaAe$4X1ae{xH7X1C(R`jt69<B<6i>0Vj1OgpmGNN;tvc<%?|Cn}7aBZ<8#p@SN>ImBuN@CBO2iqpJ1hAZo;<q1({oasmjMe??);FZtm3urXu`>5U<gJSb~^JY0g`3mx(L0*WEp_wbKo_Hv&%9An?7zq8gQYs+LM_`IN;r&She>MbluRNo9Lxf5+9w;?WS6~NIQLVrnLw9b5H|+dkJpCO|ihn#EsoQgl3|#R;PkYSC9>?kYi|~=`u56_B*x4b}LyhHjmE!vLNp_uX-btsDuZ~C%F0RMyJkDT6p`IViQ-ZWy}j*40suyI!{ByI^-SY*+mi6^2OvhMK&JWG@HyXHloTDxVmRdc^T^TeW4FNkcjNHeb?>E64qz89}T@>;N4#w%8({ZrcZ?>T&e;XjCjz)c+z&8J1&oXNH?op50N|ElreQXcZXtb$*+saIE?vqF-$WfJqp9>@n|;kNMwjHhCE)8;I{eA)`xrgP}NUP&Vz5)vtB><A4Nx6L>UOYVO~!hG4kB623y_e8EcH_5DBAEjU7wVP_Vl8bh@HSI3q8dL0Emxl4Eq&iA#t&n)Vegn%{crKIk^^g%*7sms(~ikJg798Xm27e$AUJO8#F{=8tKEgx*1-tnBnDQO^{SY%*^b-#p0VG%(KCb)g)br>iA~76G4hJaSs%5sBdX9r>cCZ;EPC1x_+7!-aWm{v47(!&Rhe=QtRzSN1IVxPgw}_{I5-X*tOy)=&3F{XBbFoF;>I5m031Iy}-dxc9~=c4QlWgMg}Bj9jnGn(cb!(+~;Fxo@91e|22HYQ!;Gtsqmq@z;ENZrK~!L0}JHk`QN!(!Vh|8iV7N^V}c|r;oHk|F$)Vi`R93akS2)=p$mWepZ*|xG`F!UZ3B!%O<0j2$I9&W!F-{eCH4)k`cu_fWeIY_UzSd`54@mN8|bHvX?v~I1b5Ns+~J%P+iZ}fC4JC&?y2)moS28hCO>W(VccCJCUjlPx*bT_N2S+RBFiVk6L-UO(5=~{xaM^$At0*<j(1Aqv{`LgO6#N0Bz&h{hk2GK(gz+%ZQ=c&s$t1?=U3I<f0JAR1@e>O<$%%yP2F9a?pmTDHv@pCJ-o^+DZVtO0JA<fuF4B%)3r5X{mi(Vl48h4v9W7jTIQ|55{LeEW3!RF-0mvcHQS<iZn5(%ew9-yhVhdA^ECs1)O~R%1?I%eaWL~E_nFP-d5|&Ea=l^NE-=FO(JY$LX##h_%Y!%6KTKJ=kK~FEB$UppH_|9HQ6XJFK0qZQ8%Vdtb=*C-xF9L|F$}GP0rHoj866~POX?;aNnU9xcCyJA+7<e`$Kg~P>xUhoX@^AY%|JXr_~sg(RD&q=cCTP@|Ai{y!fWI<=i>s`oR?yf6uaw=ldQO4V&kGeT`UNvs<@q>o-cpQ4v8$&6AOiv!cESV7>1y#NJ|mpx5HD0dtig*S@`czJ1s*J`1raeq^wg4#l4`3g8N7cml1jcWe0UfPBYmMD6vz1T!N_KYp_#A${@Rmj&8AFb@WYjU(qhYeB;uh{%oV0-(MOglW|IxQ^lD<_nj`JyLW85<^nhJsdzT?gh^2AWgUiXj2)FAqaF$ori_3$M*<yaj;VhBeH@AeFtGm;tHS8^wQ~@Ac71+fzIkDV0~jkn#|a0LN3xPN-#xZM|fG18iGBD1k`J{UfdLGW`G~bx={FWAW!68YZZfM*m&3P=2lcnV0~=w>s(@%Krf|5LJyT%Ik-(E@Y?ZQacJ?c-jxOytK_=U!WXAv(+pK2BOrI@=sD|n+J-tbV@$*%EE+3}^GaATvSR|&8Xi@;msZCc>Sno}xOg(eDkW0z68HEXnM9nFuc75Czn$s+iDGP(^4IHcJ}~~ASk~uKc9-!s$HVhBAvD&q@b8rd$}=GOJTIr_b{KyGNUJSRMS0D7In+3cVS4oG)A*j&KV;9i&38|Ux7qQ-Q4>^gKj%her@(7opYF#B(HKF%19}etBst7Y#WhkIT9hy6u2a=Gh52d8ncW110ZBShCT5J8fEvTO47VZu*S~-H+t2^=moIPE)Hr6SOr+QXpj)<{C*K0+oJVFhaiCI(J0zXJWr@kk1XT63FG9k3XQi8ls87rF33m+lDK)!mf^dqExvp){Ni|<>EK3qzHhH+Kwxlu3JY1kjApQmH1(Whp@cdt=|EaY)D93nN3jO{~@6!YU->zi34uy=Y!|U;jh8Xy#Ge#m<m=;-e6`|dYVAmM8jgKHWNUF;q>F2ijlkiErz|=FMz)v7m_c;lNoPYUqFtQ?C_=u9hIAy@TZF>Oi^eBAIG43$Sky$QG7|{9fK>%%V^$f-5F?qG_()<Z#)Fp4rYW=P5b4>6`cUoUm%JuqmC^ZIGAm#M9_3%S+QnyzlT4x3J{QY6SSKO~(2{x2)s+rqdcU#$)gewmzXs_S-uz9gWO?vf*#T>-@Zw((kZJ+b``PB7Odq*}0X3Y4H+b_e9vNs`tityvVuc?lz(N!_(^x?n|>osz$?0W`mx2X8Iow6r`5q8Xa%K}ym?Uxml*Rzwq)VY_VZWX*c7Dc$x1{i-wK9$#u993p3Tu9LX1uS1;#zQGs(T7h2|56Odsn&IEnK|tnA{11GRkm6u6(p+-OoTM$FZCCiezVqcs->K36NieG0>TSBSmbdQ_|w~EEGN>-F=%?uO`RFyv;*R?4?x3h(l&SLLzV`(_Cx+n@4F`5kJZGdpr4&#-E7m`mf!6k)&y4)rOT32rQBGkmA(zY=da<+gNgJ&3IZ{AejVu}4Zo-`rI?!QGJVXJDfg)u%Lm{@ACGo@P8J#4I+6MM<=3CSei?pwxzeAXR;sV(zkT^TNfku>`Nq(%@~k{Rrj<+7Z@}hvn{Cdg#KsJ7C+-h0#jLyRf9Ka!iUCmt%=IZYyqy+;ACM_Gst$j&DF>ndW+pJsnNRQrVfxd}^tvSZ`p2FN+){F3_=pmyc5LOe8Jsi!Kj6&iy@AAf?|m1n%S+oyU;lJ&&ZAYo_~t*)bAJ1{`}=Pn#U6L$XupGk*RME^c;OX_1tU7@NPu3^^|w8?MBab;`!B!#^nD_~To!&Ww;%uOzt87?c&O)%wf3KnDypM^<M#cx8UNz?i?2f|U_$y`ue7mmzw-6piV9Zttqz|eAMkpeiRZ%#nD2io%FL48#t>ij!P|K+`xV}f+F^-o=ZlZv$}fKXwBje5x1)x1Uut%aO9^}%6$aEEinTDp*kNw1RqGK6%aY9X5QKGK`ncMxi5-7Q2vm_by!s$>{yAx&=K_QZsibr1yqAFw)4H_U{l;lN2Gh*mH(;Qwe|ul^Mr+<h$5{2ngfzV4#2b8GGT(ZmWvpo84m2PYA2Oljg?6n3>j?!NGWyN#HleH=WfvcCSx=eO@CbS+BJbz%h6z+Uq8q#P^NG3~M)?E%A+AhC!58%dUSD|v(7X~~qx(8d(&#?I>Z=2E%+RVRkf`^OC-n<Ihaj6ClZ)~kH6F139_pOc`IwIxX06ZD8}CJ_xlWCC+eF+OBW=dmdBjsa%jNAq`6>I1Mbc;fltW2x`~Q?|0~f`eRJj<QqSx4X^|D0U(1VTTquBS!OW%^Bqj9!B!DSJ#IlW$=e|I)JtQ!y}&W+Yut|XnGoXy#gkq)*)>tnqmecdiH%YeD%CtucdOOq<&0qpm{BpLK(1m19S%NuoZJXpb0q{#Px3lFZ@_NK;Qs&@Lzgr32cQbh2900q}VYwOy8IZhdfknQmsAre7oa@;{qv_*^Wg(buYf^zR2f4KntPrs|{7Bcxgw09|@kp})UXX)yY=~`IILVeI*y$i0>RLU80Bl>QSnJ@fopta1gs-x1_EZ_-$K^^(l$F13E{c&*#dNymx1R*0|p!yQ@J{zKjtw8ALe-)Sc0};`&iiqX|%evJzdwvm*gO+~6*a_{kDkgRmL9i(7{c}tHiu`>0-GIK?qR2IQ?SrVz_@Yi2S8-M1u<r2(AWpNfT^MhDaG2GKu8_E?(VJ7<(9E1?ADo0K0Z+pub<ElWotS)l2XpfJ6?cygU}unJX|Z!aJ4Pa0Uai}zN>m^^r5KWY)T*0%91{QxAgcsC$lbo{hsuV?rPOmmmGWy``Lp|m%N`sL=W&X!?DO1#=O}#e6a=OmKW<|7$@f$}C}9fl*oU(?5IR>U?|%J#OJl^2!1U{Z205gj{Qeb6M)!c(H>Fr;6y6ZkW%x*3&}|kqoT}adUx@wSz>4(L6qDx){Ifyds2>^(mdOrSnQ@|qBJ}~$_FvrJ%Z@2W*CEg&>^zuI$<mY0sA41Hxp;anoF7MgyG?4$I6r&6>guLr(t5{9nBqQ>`&CxSRVePaah95>yIcgl$c3TXP0+Ghq5c^+%0qMt+z_8^(Cmumnd9)a>e`~c?n7nKTtmA`6yGif4&Hu|7`*0BZ$@6({;3`<xy69MJkV1gV}VeE*mbZoA}(uDk9%{B5Wu4Y1HD<T<#iA4NotrY&kZVa`_^sCv|nHXbn8O>c8L6}I#sbspOGLcA%7YAjQT-!Ppdlv;WG>+3sCzZ3Aas#c0$FG!OjMAi=#kSEy%tP%{yagN#CMPHK)mJD7v>AidH2OY9f65(Ks=*HPneS$DvV24|?jA?agJE$DN;vi~|LSJ~BNN@duIJ4I4K~xoJfwsrpNGTMT?Ax&hS@hh8;xn=eEEyRMz(Qjmm1j5d|U?|d3h)3OK05X)q?^!{SvTCBB|pY@iGF2_==v*JxL{teloi^wrc&^%`wC4%Q=?{8D}9GnZL4Mb<V9o!dLwzkSwN6U=)tMg7-+RLrBVx1;7?#YjHulL*cO+R{`9}3ZzH+7f$mz{cS>$bhd@9%_>vuv&oe|jChEO#3b@qk!h*H>w(2(>;n#G4D;sxL31@hlVDuTA%(Q^`TXNU{_S0uDdHdM(c7y;M(kCGp$fJyxd?NH&os{#M+_SRtOod6#!ECQH?Rpn<s85b$RIcjx2tp%nmQGI97itFS=U_PBxS&^xk*H`18<*=7+ab&2N7B2@KeuxrAdp{TW}=lhE**L4EEv|gJRUfwn(={GFPG%gV?+?XZx##u}C{^%|%DOoUnqgOF*rZt2bUY}JkM9mq|FhOF)+w%AK!1E+YUN~9o_DV`SC}a6Z0j3YqLb@Z0O#KSuIDL;(DI=`qffh*tD~;@XKTxg?Ve<))V{P41ERs2PWl-7VlS<)+Ux)df$;01@As>hw(jABJXeu8|R+MI`Dtyr8>;FL5lQ1YaHg9i=jigeKG*EU2>L;%0n^5(2)6_<&(FENdUAS=-=PH}9o~xa&=|w6!3G#0lBcN<6nr9i-ly<2w;<atk`vPg&2MA(6GIlfzW&wg)Cc`Leu~+oIl{SL#7_H*icFp#WOkAzFF&KkJK%g_RAgw+nbFo!EL>slWh(3%I1VC8^T<TTDgn68Lb7rN_sLbpiPTe)fb}vT_h`AP!$IXFdg!|#+)kwIwMQw-yn}xD%+w6ddqOfYpdiIcX!9w=5o$Z6a=`=dg4`h;PrTtOQqfHK!eX~Dnbx-w%hPwl81?&&$s?%$^=lw(<VM~mf{83sAlnzk<1=`a?`@*_g3YR^yG8EHOrnD}WKzTWAGY0@8W<^nuY|}bGQo{u$OHmI6$4$Vhk~06DpfszCUMzdW9cz&6_9n)l<MPZDggP@h7U@C6I8?6}(R5{h-CTmK+fCKhZDD|R6~6)cgCETqgrllCnl1D~aiq53#Xqqc>yt+AWJR0zV}LPJ;IT>@au|OTuhN4WhusNuLMW3aHX4-r)cHQf>WmEGaOvCKm9%t67j(|-KPDVqTFnCz4_1r6vo+Y$%lnv4RGZ~rZ<R8&6I+MULrK!i*){o2k!+@#E$S`KUaKUbK6+*RD&xt<!SZu8b4Fqti4oA@mCKMS{efF0m6nK*F2ka9qr%aj#`Op3jqncX`*q@-^yxkzTW(O0$v;?wCTC#oK#0zUGm*%9`Ya)d+x?erLk;;mdkhLGTA=yWDL9USX$uE$29iN2?D6ej1*KQGXgjI?4Gvu<QsY;vFi2kKVDK(CZ?)MGrVTUW1uwKD_9)DNaj4qcqP)cMnm5b86PSF=B)R^6MRU1*UeRwid@Fdmv4*((1N5`88+w_%S)Joo^TUT1-z#@H1hl~UgAf=>)u4?BA#9)f85TT+L-`9PS38p=Fdp`_!?QXZH^~s^5Rpt9$7vX5baEO*YQ|`Cw5tj|_}JTuHi_)paXq1{jD-VVuY>%{m#xGS-{YjE6g6gv79FNLS)I5Rp^<oAkByY5iFRC&0rwG3Jn0w*qvf%gy^AIgmjxa3{s3<Q&}I<YwgbpbJz7HdjEU6a%LaW;#OD|`%i5Ql>qhQB4@e-!JiBP|9kqWM=4d*Z&-f9uN;%ufc(TVTl%zWK+>0|j1GJ3h)YT4PlF%utW4-8S7%t_fmLBRVzC$(9V~o+j(LGY}lzvw?kJTM0We=cA^>w|<Kt*)|)tN{YAtiW(=$&KyDJw!GE#^qa?R)^-N&Cqn!HJ->4>VMV%mPp@naNWmMH4iAAclz|sfwb==I?wm3AJe1gcGN^Hs7FH8*uYcJ~3vaY<u|YFKk_&+Br4$xmR~5*gI+$tMy9RAiSY`mvseD;%tM+C3-IT#kO;2vWW<s9#ru`gMg%(drj?$JDa*33(%~}t(|V)7${)uM()x9#x*Ll$z^9|sfWlG55*02PNN1({xtFX0wX4eW020UMr&@MXF~*&JD8nUjD2XQ&#d9TkC*wfepCjL-X~~1PSObtJ4U=~Q_mkNsuSY?tQjorxlxya%NvOw0wI*7X$N?2OVcM<l5<uHqaeXG1N@Vt+i6;X!du&5#O!WTyL$6-rcJC7!fSOLxky~c5W+&HXjhQ_b%)~d`0~4E=s;A0@i2t+L-C74AgG%F9=cTLM4T@)O9O`=r!$)}4|IB_8%{tl?f>RB(lk^tUfJyrnf=S~$Cj*<%+@x9`$P|pw2!dPk{W7q*7LZWxPb!DnA*os#9mZ>Ce-O|fs-T`6FUsB=SrCJ9}{qJTsE|HWt4Ku7K7Qd%iz0lK!{myTT(ziHPT+8cGS<$nP$L@I!MHTX>Wojv7GzMGW7&DvX(VC<4D`@)sx9@CTsb617V^a^inDKJ;rVumnv~{D$d@VY66J@=KMGSqTHQCcUD(1_>OUmfJC5?)=sP0_=RksdrQ=-Q3X3fi3~;*0j8!<nb)&%@5WEqx!GgR_x|$_&N3(aD{>Nn9Of7{0-T*!CtEu3ILIAtH*iB!b>))RzDsYZDSL$4-@W8B8zonsQMEt%o&&L4A_(AW&k;emq;5xG0@~fay#JXsQCg7jnAxU<0LSz(=g$-y*aHx!o`e2wVr8$G<gu~R`}7i|heiso%3Fb{5y_-Q-*aiYtdKZ8hetSvcTJGLl@~CAQ_#8&6Z5^QS9Yo`q}FQEcs%Y=qzv7j*7id;OBwt}zAxb2a(g<qu7mJZy202$$r!GT#XvKQnRe-(6cGVgv7Sk9nVp&5W+l<!$Z?2GKvo<RMrL>GSc?4kbw`&yQ=}XB2DL!3Ghp8L5qsYI;8J{51&_i`VN0lxO>#@KF)ZD-68UQ`xy+FteoUDbq&Ki?QIhT-Q+@TvM5ynX`7jsl2i&gjT)9gx0$6%8Qo6fnmY<EBO}GQ01u&k)2<&=Bj+_5E)CgzK2L_Hr=@m7~9NIG9XPvdH&pZa8mr&m{I`1V3oCXSS6Xe}^bvrq5V29Ah$O5gUim#ugp=mNzivfXLE6_8@Jq2FBI?@Y;IF|b|w5M5PC7?sW@b(jsQDtPYTltdZODr>|!f&!ckV1hJqXb7&a-iuo*-EOxkrFU0Sefo@xB!ML)OWQu6*YTRG6Q0;>^{IEk?}&0$xpZm%%3JmaZB)U7QLpKmv55YOk~xH48VVwhSl`nq>}6}(pu>LPMA%Ud2f^Tfi18}DL}zG0OE_c4hcg^dpcdUmV-QFFIDIOtKTydJE|B_V}Bu?Puyk=lL2~fPf@nPm%-K9wn*5srhfkGU*Gtuzi};nP_q>5W_l@mTCkrZ$$>SJlEiI*VLphD*4gi4_QUSPRJl^<=?mV_DBrPK{*(~hVE$2aK1K^<3gTn*6^&_m&x>&>l9bOD4pcFP=H%l1UOq<<lduv?G`B4J1h=|y%e1u|z2fRM%yU`51!o@5vDI@tE@q<9PSha9z-c${#UWf|s~c)GRawV$!EN&f&hFBH%5e_EBx-K;oc6{gF7Y52OkRQH_ZB#{oX?+s`D=Z)It$rscCsRJ*0G4T+44b1vtNI86Fwe6kDnd%SS+iKaxnASsL6b3TL;{Y;N!vNe*4GI|NQa~>TPoWU`p0KHu*<1{k<3)K-dy>@+cZl1Ao+JNK%7SQ%j+<VtJj!ag0eE57T}v3M`)|DT+*-%4^LTx77$glhSTm+Hxsi@l-qkreLASLm8TR%^@ElIN)~DbhQ2yQ-hs+oB8inS`Z@QP;xMqryCQ3U0Y)zhuyG{3KU@&jnu<8%?mhw5c+A}e`*6K_la`(dyQIj<`W7Dmot9-pjyv6%c6PlPS#d&iprR6lX6DP7E@a?*o}>?x#aQ)W=s@VQclh;ah?y-MpbMaQ(q9kHM`KQ^+~h?7J}AAkT%u8&uH-krHk(SOGV-CI$`nX$S;ZW!n3SQ?MD4)4j=)?b)E2IWONZ~!t}4B8NieoIfa>0<xL3z_G&gP&3177P=*eq&{!SyBU0=4Gclc&X0l=_uu<Ebgjvx#w?@{y{BmJQRJUH&TZ4D7uebh#rq*A`SiE*A+VPPP5fsm!kxe#e&r`YS3GzsicUn`sYhsZ`^Q+LzY&sRkneVy)a(dZuV~FjE03GEcYII9{yA(fF#PIe1TB&P(vhUJyqj6IF=-;sX-h+UVX!n;TIrUpji`e1>l)4rc6jy7sUZGlugu4A(O$uu(A)UiWR#(|Y5WNknX=i>)w3CNTkHP1F&9ed4t3kijZ!!hYUuA)wJjXsFKl*)p{vz)W_j^#7WM~|Pq&CWcwiL(`pga}x{xl?d55;djwtBcI@(5Wy)Qf;N>~(TG*04&Q+i6#s=l$pR?SSuvG%5CbWe>nkN`y%CgfWzTx(6HZ_K5i$aqj%|kMauqjJJnqj(LjXi@Q$zsBn+8an6}OkhsNk{8(AeKv6PT7~gcl1QHW9$%0V@uRa|69W$L^Mj!+YY?8p@3g?&NolQYH9J43Hf=FqitzJc38FIpDP!6#dx=Ma3^vEZm&Jx+Ed9~|l9_g_3d5%;@$l~E~vt4-LkR8<>H0u(CiWw4=SCSh0_H&e)u&S4<ZtBVgXoFBRD$d}z1Q{juM}!xhWM|eGAuFKGzxz&YrKwSzg+b9y*|KC+8=79*`y6dJN4He;N|_>cD9AXxwD;aP!$i=>E)@~84go2A`{aLq8Gros%dbCu{bB)a8*kF}Prs+q+uwX8e6D|ZtC>=~W6sfowx`{gtm?(xev!;I0csWxI@?tCJA-SqTl^a&!i)7apkuS=5Bm|RK#7IjkYqFSkfoFQj<pVwd%d6Wurti?ZL|$F_LlJ)k3r@WbqQ#FX^>47*bS#`I?a}-YL_Rc*ib+w-zb{V+FwWe4l(t7J&SdKEhs0BR~S*m!xI`fttiO`J)=8rtj4-kE2`7?)c5%SCsPIU3F(|FfoElW+d<Ob6ZGD&<ve`tl?2SOq)8!7N)hd-o3ii++o23Dkuj=b&RR(!BtbNYBFLVrOD9TfTp(RCqrmR(-3ajPW*y1&C`}1QF{SemNU3tBAXOYwhi_)PviEJmXynZOlRuxKqeHOJh5=cn8eZHAXQ!&#ybKs^vbx<oLF!t)cu)CYCR4@^OA6rBL@m&f<)dd0@m&G*Y|5d5Z9Qg)6rb>Ji1C|aZ$n?(XGG(uw^C%^v%T{U2KK|{e{xeHOFj4%4vOSqPyat4KLgXng?|{U$JFBy5=&(d|9~igpO?3O%;d2NJgi5kmNsHi6n?(ddyElP@;rvXnQ4eQT3ST94s0a6vSid5ZB_OQ`ahWWg(+>(Y1#<}R`Y0Bzd|=}Hl<u5eH+o%-ViFxMO;Ybhc|hIt?PyEYgdl}(2jhWh>WDrr$u0w9ELK;b$m`0pC(mb6->t^U`g?wawFD(*l|j2>q0>|Bxlx^{Mk>>gAx)VW*oi<L<-+xK!WW0R=A{lFH#nsRo)N8XuwUc`no|!ibIT@8^6LeP0pKYB$-rtMF+83(h!p?${?0BKI@>2R|>!V{U$cTyp|dFp`uC@KR+dB4|B9O1(7_KeYcT#V76HLOOEPdve>n_5gF(>wM`s-(-~&S|7;%P?XZT-7Vw0J%*nKGDJ3{Y-#70e=(O6fY3{^xp75_a!q0okIlobuJ{*4;Az>kUd`bYA`V)3&o!UnLnl*1%;S@Dt&g_`wgHLL~jUkrqL2*QSx<jm0UJ4yJTSTq86r%EA4Kf6f1>s`|205`rDiOq@bAPOra6<<`=Yo&V5s!UsX;guPYcgVGL(8N_l5E<^QZcIlVdVj1RAiJJK{@@gWZ&s;GsW)A<$ro<>9?tjpLax3zaaizB9N4vKx3c|H-Ka%*;2&@yfhx6Ld<=v&a2)w8>OmbS$C*2mu83#2}g7gkn2J+GSvxLL5+ykaxR-LbbD%Ij<@N)=pIE{{8yb^H8k5)qGuk)7bTo_X;@h1n7Sk3#wJLSpFl<}Zy!)-udTXh%>j1zl-LZ%G?@8c-5mvf{@J9Qf|YMpGm5oknYsbLuk;QZUmvww?eMM}AVOy=U(WRI0tJrRG~INWFK#Kr|F<vaj5f-Hy4s@7U5nVl?l}*`8etzboaO&#$dK_5`@*ZN9-gLII;+N_k(qM%DAWjGvxXZ~C};h#C{Yl{S{*<!>|=Ca)O5$Hv4H4dM;gpCEMC&GE_z#9a=NX2JQ87;@=z&%YgRI+D;UA+HZ|Wp!qIq!YEsZC%e$`)LADh$zLG*eDsC^uSlCK<+(~|sn6@$62Tl;m_9UNSkF&vJpFM2a)p7&qPD02kD76mM0Qa%fV^@J@AQWtQ$WSHQ8L8%pyN31aSZlhd<>Kr7s#7WtA>V!F@RAuiD#tPODnWceY}uW&X<Zi%01_sK$Cni-)bAtjjS~h^0LWP=6ExIuvl2JR$SQ$#@$}@fpLV*c@Vjv>mRLvAZ3CaDjWlUPBuubR@@`_13iRo}KbO8;UHKkf7G)fLQE~&j`1(p_wX?>J!pXj5D6-Ogk=>9VTIn2502vaI^PX3|bUH|wH)R7M`UM5nSY}}zcg+}d8DX>ExI>DA4rWVK8(JA5$pu%*Xlu&oIV`$ffQ$%zqLKiVD>Dbu(9&}qS5(etl$T>kjEJ*^rbH3yJ7J7ude@=<@sjH5fb>czxtL6bj?r8|?oghYwAez>r|9}e^?SlyVZC~}EM5>EGo@mu0bgCN+f_2L0ma(1`ELAlv)qN~Y*S5~*~LqOUk^xHo(a!cNb3o4+l(mDNI#eMS#<qLKUzZ_)KMtuu=k`box|_Pnht5#6Sv*wdyT3e5g6QX>^Nj=8%S0xvr3G9@hg2ezg@kE$AqL>mWdVF*2hAo@keZM+-PoA+0S?bw}tABV;#JNYjO<MgCrqp!kju=j(W`_6_7gXbv2Dh?@-`1O1$~NDz~M~z{c3pgmwoaE=2x>tKKodQEpYKf$}`$qeoz)qfdAU-5n#n7mmwoW(;}CgMOx1wPu3A;}0At1?>UFtn$FeA0tZ4^vf>^ivFFm^5hPAs>O-PW(g!Ia*uk{MGz>QqfInGk8?fywmo+|RHJKE*Q@KyhY?H4PSR$rn$$};dBDfZ_m_Pui~?QqB4Li>e6_B$tXIX|E*X-k=%_>+hxZ90jIjRV)vX(LwG36VI<^vBN3T<HC=dx{k=VG*P!7DC7W+kVdAW@gH&1d6?YSyqEo`bNZ`3;FNz#89ko%G1zbpX(mlW@f=qMUU#N5LJRP|Tf4xCIgub4aTb_Su|HoJz%SY`vORf!goxAR{|%QwC|WS+Iu%P_t(wu9gz_*OTIsFPPLqO7~6qo!9DJ+j8sfNTakkpiw(i*jIUkGtmOZ^`46lRVa2K;bCrS`i*%1dsEv3I7;#b`5?af!(pdpkzqzvU5b+74e*5;&W8z{++QVUd-pL=cuI+EGlAV&l|f(o^fxG1Y{xu^H>MjoH!+r6KkkZS+I}h^HiER5M-rzilt?IC_Ai-4^wE>X$OAKd(pkn;4$35(HU2QI-Yv%cz97F&Zym4$;a^I(FLBKlj6J#SeSC>hcsmsuYE@oPA&sOFv76YnMVnbEDP5~=p`o005qQiuQ{AumKoUeaSPIb3#HYb%tXQg?*_%Hy@#OdhW6Y<FQt<B=yYy3)zU@U>6<gHJ<y+n8u;5wa2sxl1vVyb?EWD%6OFYx6=b@CY+!{PLlaGxnF+JssWrA+$%3(YboQ48dB1tp8=*ucJWxKt&0jY<b%xTy+s71}xLPe^Ug%=L%kb2B8Y0#q?<mhMil~+^CdVnV@z|!>WPY&`Ri?nzJ!8ttP^a$;eei)qWUuYJZdaDDKD+&B=nVt!{^C%EG+{D*DlFkr6~JJ`gC53{w%gosdF(^FS?zj=+~KB-soS|b6mv^{T};Md%&&`Kni=U)7*>x*vyn$4LyR%x@rneu&2P3o+|!4uesXdie7m0Y`nmroI?^J_K;RAYdg6$Y=YBQV>PF94V?>8Y7>#P|Sek}{)wQS76;;9+dEpGg>T{MHqq|OALe$Z;uW-@))>HREw}CIT=<B%DGD~^1KHSjoXtnce-ds`g|C%y?OdBNh4iaT$r%#D`rif&ddAs=LK_;hxamKC-<={MBEitqR_@v{J(-MzJ1lRA#7d?GbRFf)jl3^Jx%xm-KkOUg8B2_!b!Fav0XUWG6bo|CI&UZ}9NiMN|x;N_Q*~{WI8MKRlA}iP7k)FZ5H%74|+xQy<ROMpidS%vZ*DIffNMO!=`^5RH<N8%2j?robnd*(d=G$}2-p~#LdjOM!I7^iNjmgm%9Iu?`24OgTq!s$NtwCJ8uKSClbtXk05sUS+x-7?y(IWNw{H|R#8NEc193C&bmI~%OhbWPZDBb}KX6(0TuWrl7;I=#(&tI3l<Qc(nNaj-Q+(Cotdaec(P@#oR5kR_x5kxcW*|Ul6v@_X>RBd?5?_0Ge-F2r@LuP-}%F}HEaToQM;RZS;ls6!EPG=ic|2P|bOw$Bt8_(|d1V9FoUFTg!4Ap+#;v#v6A!#NTg*c{~K!<AjG9B8@<h+oBHbhOqXnQe%K+)7z0^n70WpoStWIbozb#h5d?duX_kxz9<^oeP#z+itcJ_BOeMO2L`QW>)AJ{MD@i9ub~bwA-PA_NV|SA{F!<l|R<x+~~Q9!+z>!*}+!T3=>CpDsh%NN8#jVIvcoG<m^~39p$*`?WrQ*F9P3cQg95YSgaDMu~Yj6H<!0F>PWU%)9-b!20;N)uC&0mTqTsvTt!}#q@&v4!yv|mmm#s4Pf0Ls#Ah;eB$SP_N8H)Q4Tw;#-NO@6RJ8Nb@r97)N|s+H?1w_&LP(iuBiBXmTf%W_poT#Jpb!!#PXWmx@}v(Q7Vp#2s&z>jC7n8^*sRVeRm=D7W)Ie7LN^>s|30B?d9|B!-nx$h)wY$gSB)h{*+MwS2)8HXnnm~!)FKNJ6<Ddum2^O8BzN2n;i-1i~qhX(C&eGFgR=+Iqz8u8ty<uZd4Zl^<^MTqt3^53?DaNxHRsOq9c$PlEUuc0CI6Ja83tl!Zkpf%6JSxplj+pENnf#N1%&?omv=?6+GxW2vZVQ_=KjHPTvF(WDp8;RzCsj8xzuG##R$@kzP@PDH=P%%aYU(>_H@;Uc2?;rdTrr{7BY?!jA)aBKKOW7(BzqyM8yfqEZ6uV|!oc60-z)DJ>FusMN~AZ6bl!j^~O)i+}a5G`LtL*OeB&I2D^_s1g|gxjRSCS;x~h)S($;A{JrMSYe!3!itd{6QI`csM5W(I^Iw>%k9L)lOa|qk%E`F$M?u2;-q{HEm!&NO!rR|W2=<EUVrm}@#n;{K9{n)jJG)+p0^31v6h8@uQX7e0m<iiIW@P#_!B@{ZFwrnYu3x5#!(E@qfej4_q6^Yd&X_PdrG{`jvtPipo;rBH!3>?Ui12NKURpw2m&6^djKHGVQwm}k<!qjd^vZWs>UhIPfO11CMXO@(up!LW6T897|vz54e7uB{mb8e{-3{mdAp{@F+*h{#TEeFvh_Uq7C7fTGP8*Tl}g+p=>#rIOjahKs;7Ms63#m--84jfTCPvHW4KSL*<BNaQ-sWQZG%p#`D$ZXlJK(0!(Fu{jala50!;$(FJLd2l$V0%|2q9ot<^y}#>-OZ_iuWiCJ6X;CDU~%WMmy)k6$#zz(1Wa62Zc>$f~Od?QR6S#<*>K1i?X4T?R=%x6Pk~PvQlpo)HCp0;#&sNjT*E%b$ah72(21lnllx1NLp(18Ap5;cJd@hgpuya$&-N&W8^IXoIU~C_azLt96&=PcWk{d0STNZ*`wzf>*lJ`l3><*QZ0NF}MOLr^l^_ABvN@y&BOvE3oJ95Bt61e*H?Yp@dV-+~&I5%DyCAc}PKf{mzHYizRB(t3NE}Al`p#_~>c-oX^jvuAkaFvN<qg#(&&?8Ge+#2?<n$AOC$#bySV6iczNz2ZmU$kz-}wGhn+##mDWGJsFI!W7b<1uwrPxtf0J}o&2TFy&QF`;N7t(!i_e-_&f5cyk_L6GF#z7iUufP`4Tf8O2LXgd?NUlVn9x{u4~K8Y2Of`pen4g)jFvlS#4k<q$z)?ztHrXwU$#Y<y@OMRIC&bUf97RkF&s^-Y#P~kzS5L({pa>%n+v?5RZKT8g7%exl13iG{ChV@^5<IHR*n=CO!rI><sH>o94FsZvU_*xRNMcmYgc(#zL+1Z2&%h4QC!qqz6(Eh`ICYNFQnVMTIHF)LfV8W427WPsLb104Mr*wCi)S$k^72%-1i!{`B?B@XO1U{`|C3eLer}%il?=AnMOIhJKZ2<@qtKT%vvhHox0!b3P?DW_UYse}E}w-DUqfzot?Qh$>*NPqE?cv=ID&Ou12Y_@hlZ2>mxRfpN}!f;R}$pKhktCCS%6_FUkWk_*E}lt8s(E2quiocaF&XHM@8B-VTHyI@^j+D`iVr*m^2t@_0`|9PJC+sEA>zI_yX+>xXG4hmks;yB`kS11;Y=%^zBdPUdY_Sh16|LO0){QA@PiTrX|_`TeI{ICB$pa0>Zo;TLoe?F?HjslL`_uppxi|a4G4yAwz>36--#=iZ^*MBQ2SlPEae2RR)>vblc4=Z54|EVZ5OLiMWeAx$Y=e_J#cspu`C9<6_K7uR1`1R9@pKRWa8q$5K**PvH@NHBWP<trW!U$uBxwTfUM<gsuGS@>8)_v*YYO^MG{3Rh!Mc(l0gUtEoq=B9b5GtgS&ZYBS20l#d(rWh`r}-F6Gkf2FfwKPXea#!Kc^4gH)fW@e@QxF2@OjC6>y4JNqKP}ufK+_QgpwE9wGyl+6m-bwH@n+}vTl@Je86QrWmdx@=%I+bpT`>}Q0a(n?9$IC>T($65A=t)G8F}1)DL)l<q1IZN_>s(>oiHD`v|MA4$v_}tD-=n-bbF)FZ>*WY<f&C%5&6s!1{Zrb5`eLK4zG;K2LAF7p3MpHQH?xac_*Y8Dr-WPxUO9xBuj)>@yZgpZQY`CB5zcQ?d<Q6n9ePVt9&PW8>A!5^X~dHkOZK-zP79ONx%h+5QBVMa1UxdVT)g+3c`xK$ti;T5GwIbbfL+XG2Ch*bc3a^^Wv)yT~j9=9Zs)S<@{|s*DG)-vg6m(3=r>!_6&k)Wz{&1yhkC-vcf@xMtg%8iT3Y=`Ry{23txI!3P2qTnnwOYXjyuWgtSf$8Us41fj`s2RYFeExs3)5F-f6y?6ZO0`x!quC80i<oD3trHDov_{*H7t3#%1VJQpsL4WlwxK2|kXUL7{yFF&U@Uwx|GRLZpN@KHtC;SC<<Xa!NW~cSX#U<$3tR)kKjC_IWOVImlh#Iy6p`-s*T;>l%M8_&3nhz}NR@?0PMLZ5#`Uztvw9l%T*ii(*qOkYRE%__*^X+#7`eutF*W|SiqBi4;I$>PJRf)s8#~*+=&Bk_Ny!F9hRx7$f;-*G#PIW^wbDn*05~c(^4U^O{YY%i{^6?$a$?I3#JvxA$L6)V(&H?QhiEw$fZmTL$f#{TCNb*suZtihR05E{867V2*`>r1<8zPrd&k0q^uW{wi?i((9a6FvHDZaALa|fQI@WE3Mm~#BMiP<OLQ}v*PDZpbN&f-AmT%El8_4h4}5jz6YuLm0Bkb3g_S11|X17_cpVxduZLsXaHBXL2uS=4Z<dIx+V_Jac}(o<7Ro-6Rr27RM`XfRkNJ78tTi5iO32SnR{aeps6rW{>|K##EVU_vEJPd=lHjfm&s>Ai4%9P#ZosWIdH?DeXvn~q8A9VcOm`$X<nStVDYxZlQEYNGCP5%eM#hHf`O%W8%CXWS?c(J634e6m5aE1qYL!`G^7^SI_?<?@+VAeb}gp|}3EBr0<{;z4PZjuGhi*8|k+f4pzUuav)&YAcNq$@rxp-tfP5JUYy4`>t`-M;g}G2H1@5%$Pm^U!Y<2Z2%!j{MMQJ?O^%&|I}@&RJ+ee8-dE$_>a+F#qnqs4@w8hnqbG#fQJ}84R;vw_T9MT9nf4mj&FEm?Y&UGybuu=F6)-=8`mDUz&0AJTivx|SHbv`@gYh+T6EU1l{$7wzrSSAW{nRhVr{l(H_8|>58maQC}-S|)e~G#QTWU>TIEj#!}B|fVFBtb%D-e|&$4P_IZFXPV`ChGuGfnpOSe<s8S#@)Nv9y>xb>955USNNJVsb$H<GeIH{x+%>@}h!T5vIxn01Q+DudC9nnE2q@7BFxLyJ72y*iU-ap_qWQTkUmHXKFd9p|+$0#@f$It_u~ePNV=IW}}(ncLsHF_^lW;A1p+xQS6(N}qi;baCD?3*#8|+K?$Gkp21$<rTCx*QRchgbnZwqgCZtFbH@TcKP}JTZEaU>ad>D|5aaJgo~Ns{C-``vpKa&+gPSY$&7xqzfT7^6{;@&W@6aK`Y^ilVR*(#8b|;B3RKSG$-{R!8)Jr8Z5HY?O)rBiQ@S?*-x4hp<K$6g7EL2j5wgKxU?14yh4Nxh_7gpOPA==bLvQ}L&7W;@?e16**8=kMuwf~6al87a*A%VD%PeV@Fi7m?Yq6lsXbf|J`JG3~xUC}kSRW$~4iYZ{?Fs5Ypxczq1I(RworhZeWRebV2{_g98JC&bUGb@8qqJHmcIv#e%94+$KKd|K&Ny@i%SxCuk0LG85#+I!Z9WyEP|OV*M<44C<=4el*ZDxObe&eag0oDYgs7Hc4<r_tSYi`y@c_h#pgOP~^Xt;|qNsYUMX&%^G0g9%JrH-=>>|V%1$pC+`+oewoZn$G<ooYW!7W;8$nKX_j!7D6tz_6HQf6bqMy<Dk8wrN8{_?Z4-PbpN)eIaobIV=Gz5op|`krXN{oMQ#3~H5wY<FG5UyBs@dwk6CA_8$+h0D_N&OR%(Zgo~(?H9w-Y!AvgcaLUcRW;jANea9@^vz%^GqzQbDuKgNQp=o!g?cz{Lan?bux?kd5UU;MPm+$Snj<Ttz%`2YN7~qPG;$Wt30~DoD1pImW<R{dN>s9TPdep5C!&=O7foFADjV!a*8kg4KWW^UCq*gxZ49P)?$0UIJ@3i7xNW7Y5Y_-U6l*;q*{U|@=mbeD4Fr8$!}!Li-{vGgWEYewDUv~2(8g_0?qovW3toS9gtG2j>1MCaX6Xq~Y5+D@SieZ&BGR2=LM#AJVUfyw7af~nfaWpiq6^ZC7W$;P&2Dg|BgCfCK6qVp8J1<$eX<?;-E570jQk5tCW?29`C+7{*_pYVU<u}o*tBdV*3E`NR!T)v2)>3P8M2Jop_kJfnqvDcLM~bJ;1wk}RmFVRW&NK`8+RuQ+=INun04d2X5Qn@y0)Co=|LrsMT6Oz<ZnlzeIxHm(v5Zbh>ljxBjy^A9PD(J0jD%!3KbKNF#rW+z!)E2It{#8f}8Bu-OAJ-#A1&A!OwWGh(wM`iJVV8!zOF^y#(DSNCGodgRWyp>50c-xSqc3AVy%0ivNpdBjY<T;+984iI?6jE>>#<vD+Iqi~mZaccw{E)&^-Qyz-LNv&-UE73Xk@3C)?o+&g5HSFgg88ZI9g_`R{H3#J}ZQ*J|YXPn9SfT6JfPG)4|#0@WqKUFYx^j&DE=wEc4P&#7q=wR({yxFT>qDTL&VfGjpHmLgX=LA{Uc-r$fEgn8_)CMJLK4$Qj=nq&!jt4ic-sQ|YD-GY&L$jtSM2=R?H(M|u+KH^#M!KVAC8H`C1_zAZkf+Ia=n)@jfP>(+Gl3p#s^tBlZZA<{2L&!aD$x#mh+~p2jnas{Si?4Z!tw8dm~14R%6JT@YOy|s5x{WtA^?L%U^Wu|AID9R!ZF$+M8)x1q2rERI*59<2p-49JpM04_iA_^vOR@k?NO&mz3TTDu{Q0@NcO~HgmzYt|2Kj$?`wViliAJ$PP=>EMt}M8r6izMcMbdhZDBSuRJ^ZLFSZR}-=^@NUzEnqac9)0jFlf<`obRQl~m12#i;z24Tn%k8T(H0r6-Zo;YW<U9w7SzdUaF`v1tuJ*c(W^4iABqQ*;d1DR<EZmZ-ly2vkty%#kU3ZC#&3=K-RL6b6`MOSUUM(@<GDPIfyfH7u`M9!Q=tvMsH6fepgD0r*4iG`H>Le|A;z<U!>1^aogF(j3gXLwKXW%xSa=%)GN+xWAp9c9&3%n5kw_PKbRQS(V`rWrnzlTp;1*RavyE&zhZBtqf5vQkM|`7HI)_2aX9?J>&AGE}JCH39jcU<$s_MI*g^%?^iW3%Xhb05aD|E_!&$xqvLFBNyA}xC+(jjJM234^-NL@Y;Hob5u}YW_T}1P{sIBVF_pqcr7*RaWMyoT^j@>-<eV5$2>@WJJ05~hiH`Mvb10pzK?DT!sL)%y({C}3QVlL^3#lxP_H|txQI)43z?{JVAY(I3NWN~!>BkCn`fS*0tXT1<VbLSAAg1IE&*;L+ZS@c*!<PffZLBi&V^El{Ypo=OKE8C@J;(a2%^@6<?Zwk>-(WJw%x9CC42%O>ti+CerrrE0uX|RS+sD|G()(%7{vnR``2sWZ)h08{T0l60!$0kayJ<0SRey<UD9K=1R|$yr7#u}1{8=WwkJeDd>pk3(P%Erc=N>(<EU~^e0%kU9SlKG$h`*VWbR-&3DtC6g&8*zhT3GS`|M{1{26f4{mS<<xfv{T-Edz8KM;S^tDTqw#Bfb7iK87)!bkboKj5Rvr;1aB}#h#6qy{bS(PGw)j*rgG-HWpftc7|6H6PWL)41^+$cCLvw$0IK7KmRz@fk#onHdO~ynSWDSYz&++Rh`C@G7-%!4$M#%-0WWT7Bm<7y?pFMqt#oLd3FZLi<FZk?*x!#5^%JV&1*|FlP<LFB4mc!cVJ<<@lp?%7<h&IRoktb6v~X2!<LJ-qf$lF4t;^0ee1ApP1!3{v65QZ*E}n@isO2~r1u-DlgYBrHBPTY)zq`wpPQsJt~#GrXbj{HoJQfREQyTFsWL>F5X+@W8gPAXZ>MpeVQzuTu?*CG*kk;9zh69<N6$lC-nbE2#ae`q!6GCT527@EM{K%!D-Uf33;Sb~6*^T#IkveDp?nY7Rv<tOa9(DfVfJUr1E_Ps3>ps)iDL^aX8;W|qFs=*QIF2&d@E*^)sDN(o#{e!%>yf?LsgG`{sHw^nCzl<21mmGpi_rZ<-pfm;9}I=0v*>-f_4`h4gwWOkRzce7;O4EV^dz<1;oR1>4vp<8n<_w?ipXw46ikj(sZD@tSEE)WPR=jG9V1<32CLeez&MgKNgFVNq~$ig96ex6k_>5DU{OU0~UlXIRM^^ZIWHv>r(=L*>a#XL|)-SrHhZSO(b=C5_$5`>8xRP0b2fH)=2hQc(U17(MBp=m1I)A1xRV2fvxtm6dZ*B#zjbtdLtVkw)lLJT!K9EvZGNzy#MqvwM>&X^iDn=5s@wJD9Y=HffSP|q;vbyvZiNCGut&$1+p$q5vL0Qt&$r3wDo*<y)piI1+mh)@}2RMHm8PPf1X|6rd-}ELz~HZq7+D(nniLheT=1r#r=n8;}9@-3`*95HVsL<hKk=oDtvDkR`N+b?LjynM-i+tEwPYs$O@uV48(j%aHx|5<Q82_!lvRTKZx_hTpNNIl>`rdnLtJ#c#*6p;E+D{;U$TCm&o}0EM)rf)+3nxPxui?bPSdYh($PxEjC4~qKB7MU36lb1C3PbKktIfT<nHDtP8R2Qn}JZ>(HpFOZ}dmN2}Ok8K}82O<^Mm1V%IQ?C)rB+sODwaEq*6X4*xRI&%hCu#^`Qxm+V^JqtZiU4Lv=hqXMcohz935)%kBa<rs^R9vywufPXd@}FNOQ#PX7z>VR8QuBR3>!K_Nj~IW+jT4OpF`xdzJ-Gbgd)G*!2Vg-j9?O;C{IaRiM>UvIbzl}yZ`GjZ->B??<EEB?t+0HnMqac^+TGGV-4<R9XyVa+G^8MEivxyIs5XSQ1p;D>gNykzi*S5=`!@+6Q?*zDbrjG6nbxNPe!HJ~AT$D-IPq9*N?!H0lyGoH{%Hy0ynVJ)ooB8I0rpSy>w|i?kS!+VItY!8;utLfEpOI*PsHvOZq2AltFfsCJ#ovL2%&xU<b}rVC~j-3r(p4qW!B=?-76LQGDcUbC#+${sX%AU{Fdcm(906TTX4NDm0q7-A}f{(u~2LWg?(H+9S`caMBfK8a~_nm7xVH^#95SeMsR`kXFGGwpbH-W0|mE&0i9u4ewIW{`DUC!$yw~JYEB0q(XHxqu3%{s2rtazF2*^?R<+fMM3-|f{VU)fcj*Reqq3lh+PMi^HV0R^2a?au=ulNHPJpQ%AW;mXPi*CnevqyFOi!0N&={Q*@<6^fHXju$<dFnvD@#ZlAUMVV><)01Y<TR5cc4<XrFcVjB&Ey~&h1<M{ekMAq!+bmGink(wx5<$#JRD+@3@PCF~7&YicQnVw9r6Vi*G3qWb_dsd8bLpJ*d|3Dh_NcL19o+`98n2sGZ}DAdFH-q~uz?n$ix9zB;N6(<IQlPnBU<KE}ea^PoOtkZnI(Z)QZ!s?dJ<ZxP(n(4}Wz!3&j44VfkebAX%*##t*j?xJdkD^57d@eF8Hxy1z*l#ulrXh?uZMJ$uCd3*`jc#*I*U0F^R*;aORYgCNn08Z82T5W`S%5rY-sWEBslIU=$sI}x%%4{(bqHuOAho#Ns2#_;Dn)3_E<g~ujSW-pj8NsG0hE5<P$!ftD#|*C)>hGISo2`hptD&w5$jx*}d`%JbaZ<Df7Ve9lG6`&)5*8orDx=voIC~w_4hJ~;WRo`BE+<{8)OgXSKJjT(Rvbkak=T%3=aO24mJ*_gTimEj>S;G}5=k9(MyLOGgJ^UbPY?iBVji}Rz{uV>4Sgw3xaG>6l2M$8-6(@U`;r__reX>T8FhPjxxH*yIk+0<EMcR#$o+4j=Q9p1objfTdx6#18tQoogQ2Pk{-GLU0AIqY63ywnE02(lZvQ%DRlQ=C9J`~M1*?aon~jr5gCKQ!f7uSqJW#<i?P|vqm+8eJeN_mUV3Ss<u3-(G_oMK&Pjgzk6@eDT+te#dt#A!I*1n6pdS@0IcapRBiB8nQgz**B>}$A{D!xXoE1bbqG2qBG#lnC@0g>}sD5o@7@w<6$a4l9Ut`DAoW9ETP!t^!3%xS3cFULMRLKBy~z%N?!%Co*949C14L|Dh)Hpi1dIy+@RLJ?K(av5@=Er|vSL;85oNOWm<l+<HGA}Rx>VV*iBmvVd}zhs3vQwFz=dX-?Ekgb;IZk80bb7E#<@e0f&T*^Nz9<$L3@j)3zM=_gJ2*mtq?~&?)Sb;q6fnk3z=!lFJiiqC&)EfVYzp!6o{iAKy4r`nvrcB4#tXAwP6<SIU2%On%h2Bj@W|Avj6F8XkR};+wu^i9iSX5vsfQ2G`_?-ild#Z&$DF!AZZ@LN)v&9$o3QOGW1%TZoSXwR@XWk*>ghnhvRqz!jtC2#nUlT0oTdUNXBwS3XdWv~u0QW~%(TR1}phlj6f2EtXobB1-mw;;Wtp@0}B^WDBZi3G*;kg)OoK(cZGBQzcEn6E9?=%TiN-iMjvVS&;;gph-P^^mjfTFLd=H2^8izxxQJB6#MqiuRe^+~(Er_8m+6{>DgSs6EG%%PZk)Oak-@mLXN@q{yPt9O!$6iFGNngT&vb4PoR_jDdS-yvjY?;zA6pXu=8D~OB^B=m7l_*Yk#T>*m_JgU1GkpJ;e2m@+VCdY9Q2os!kXuUa>iY-h7`0WfoOtDs&-6WMW5FS#X_^z#29vfLcdjR8wffK)YY{nm<b}O3~_MAMyr4Dt(4eR$2Z(miLdQnWA4Bb72CQr@YNDuFn;rm$a@D$lJ{T<>Wrq&C~x=v|<!&Q1#8gU?fCRkuk2xS3>;>-?Uv%<PPss71LaiRP!iV`@DR+NLhJ(Q+ZhSV<O#sbu9mCt`Ra&qkO;<(TDDff4DKDy+UVv##;41TkNT*{mv%1|?=%A8taI;&Y7a23R8sot_E2HeQmY8K5t?B=67ZlDX_F&7EsZmnj=>X5dz6(+?Y>XSj++8R`#QU|OlV(M2Ksz#AgkeKmRx1_X2^9QqN5Cw;`dDbyZl=l>7Z-Yk*9rp0J*1+c3%bM6UXB<0jf)Y|^k;4`Hpl*_4P_=xpO9ydRx@}59P#krPIQYz6OpIYrpiN&vPyQWI_((8Eu6xeu;KCd=y<-pDrrjPCcAqdgs4`aQar#nlT+lv)F}b`vWO~7yDSRE(#5*^UK#4R6Qa{*a&?0K$FpSd|Q*%qaBJ$^8^KfBaPM>ChV6UTx)o!_~azwo^l{NO*Tgk4eqJ7Wc!dw(1&i(eIPkk1wsQ^Ih^Ou%+<0rkiwKOu<@&SipX%n4zJdNuelejBLkn<j*W7Fv&jcMPsTg2J{Ma30A`qgPk96B=!#yp3mo51tWiA-L;ud3rqkmS&APS*K_>g5iNsUUZN=5Em{LYg;o4o5GZ8^J~An;i?13zci1Z#Kn~%Uh;6wQ<46y6(C}PmA`?!94dA+%2Hto<8dLN6?AvDeE3h#h~eCyUubDpA74lzftm~HrCjY8%j!Re)ZC81m)G29@AVlm?2Jy!Z$2y-amMU4fjMcTWZ<}#4QBA8=|%b7J)Vxgj_rt^rend?RJh&B@Bmu{`?XgD5Q<X><_}A2i@iqhYHO@B0ahWL8Mo<7YT{*Y~&$e(2z~p|ACDIo=sXWNHCf7Y6dwK`WIc^4b28t0u;=oN%P{JZe*|$ZGI9LF7X8TU-OH{sNZgOk$R1VhU+X_qF~Lr;UkUdI?d@|m6GDGn^ttCd5O+?g|p1Dw|rS!R&r(SdS>7KlC4_)kE&Ic_EU(hcy>HrJ^fzx_6iRhQ=|tQg=6@Lv1Z2LqqAoOHYah!NL^#!EbEfjcznVKcfjuWAPiY*&`P5zSkVEFI{S&9h^sO~`dFCMMMA^%yw_cfZhLv{LOf$pnEOt(R{2JhGzX5sIST=;W1%C{(uva44caeg5;U092pEARJKOw>4<lkceh?9(C-2HssvQJ-4`K)tA{sk)pg3*%`$VK?El}&Ls9Q7XMiG`BX4q8Y8;x3p8m1W9NtS7#cfD|Vh1-vxjrxYit)YDscGr$lXRWIRbHaz7lAW*dd3{YYYU({pB0^_J$4l7#($FlS?xA!!w_t;|Z7z{xgxYhtbBymCJtaY^_)paA;7Kw?_7sq8$hbPa=Y|~43<At`<iI^xMC{^db^w@@zU>(HciVm%4r1{<thhKNio((Lby$2Sx?|%JdwnEwDT3A4aTRQ<6~F|@gXR~IF9Zja#raotV4v^7XftAJ^vb32RPx^IWvSA1btJ3*FEe>(N!kwYaK;G^!rWKdtCG=JnKqA*urio}pGH{pq}wI@jtIBw-IVTNtD<h|*h8kYEzEHxHEMIC-;o5zMt1?aN6}Q<(iuIJO&-RFxwVW>4z1$7!igT0^pG+s4f1CfPZICh0LDNt1~U1@Kd{z=lVV50Gs~Yxz7F!{ratDec!h&nz~v#@`g`uT!VM<ZnW)%C4(94mBkC6T-IyR;rvWSirj;th9D-pL%fil;dG{x^dL>iKRzdX2Sx}!X?y8YLqdzr#1OTByIFSe!iM8j~b6jSWCkZLnLI*M#r8?EdsbwNhYc15osP|pz5n<iw+kub09<sDo$v)8V@ZqI<yol~k4=>=9ZGA`bHBuwaU}sjV11uz0<F;rH0dl1_6N0rMGAtwWlmg;$i_n>GTNTyznrtsNw#QCYJ0-=Q4s^Adez2m&>bma(hJiS9;8K74(LgO>yOx1$PEQP0e5eW{Fii3MVM_8ylaixWoG-EDf!cJjG<9Q;(u85q7B!q}8rcYzFt)^`a)&!>n-{JtpZ8cnbAg<E8^Axme0{6*fS=!g6zyWMTM>9+n4c7giKmm;eiF*MXUd0!{t&S_G9AdbS;?#eSjPx)GN8JJm$-OE<&6AmnCJ#+3rX4@lN&a`VxkKJGyxN;Q>Ek9>y`0#ASn1lC5SH5Cvll!x5=0>jXAIFmY9@>sG_?_rN;1>>EW;vb5q=Xgf?!kzvnt|eKKxZas85fW6{~>qAh2?b_gb;f{o{S1zc361~L|d(=7L>3Jbm=UdU*R1ytbXymF!dT-$)-Y^pdrn~x;c0&Al*B-RFHZL&%XAI>V{Lz>>eqJ47qn7w}Hn5(w9-BWb4N&!kA1U#2ptX@o$5c)*K2!~;yjwu}-;tKKEg2orGA+>IspfdG$L+g`aFY;O4F4nEhxNG7KB*GnayP-OaFVg00=b%RtQ3hmidBX*_cVMeqm1#d0KR+4qNL`+gI~e?;)Q53mt3K6HXk)-13eD^tRWux-&nv+3T>Sj_;liK32!rWKYhndJX1NQJ_)UULe2W&Lnc;m4{PD-^ambik1{ky1Vq>)4(mOH)3mDYeu~V@WN)%R*$$}<EDLZJCAk>B?nnLqw+Bm|L?yw2zj0v#o^3BY3<O-G=q-7Q#t!ElL(HoiF|3(tOi`EWPJ7GmB`qZ5ohF)>pH+j4sNS3~X1c;A;_-UKqUF@hnNS7Bk=wNHXvvW;y1x6NC2?OnNa@Od$7I^N-=$3-jT_-n9`GBao$foCb8mqg=VzMOf;x@9?upaB80D{IN(PF5rJrBQhOsbz~*MS&$bAc`JlKX=hI@=P|Z%>~n#ailF?A5Zqv`$yD?<S(+iQO88{5`;yvTrhEic|Zr$io1fJv$)aE&rz?<eow~+9Scq8OmlLf}RO+Y_9?z*C<hqeH&YR1<hf6g<k*oYv4zy#7LW727Z@@dY*<8d5PPd|N2+RkvI`m&e#9G!$kl1=a--V{g<yYrL1)l{LUY8I`ZEKW!C+(V(OxOW&+(zHRIB#TN~gnBw25`g{T*3O-E1-Xii-kj%q9!h&-KSMQV`uF98!k-IKgZ-Av|zu7~j$f?U(=4PMB7e-FBr{z&joHMel+92UabZkszzft|#M^bNBzp`|-68fJv7i?P+f-43@JMVpy~Vx$(iN+EiCkS3V)d}Y*oSlWfe&z<Vj3SA6TC){hTVlfOGZ{Vp&@X&KR>0Dw~>jx!fL9zDQ;R065ot5CVvbd6zj+O2{cY#!>pr}2kX(ovv>BFO^zv)Z84Rr|T_C9K#rob?5%PkSIh=C924LquJFD-)wI}GOL+Bs<_?!4z*;tae;hOkJv3R>d`h!sx&Lbxjwx$cNS@#;f|-@MlV+!%0!=m~g~UnhjdS}~vX`T6rWG0)4XxgExzK7D#=%cyYXk6aElL}Hj;eEKxLr}YonGj8+UlOlgCSIF_hQ4?lA6F8!r0`J$XE3#}00zHM-_i!k>D*ID$jg*FNzKbPAWWY}Up<>0SCFTqpjXNMoAHam#=q;-^lP+2q`~TO!fBD<b|MQnGS957%W6Ky6x-ZUX#J5E~g2>EP_;}q62W?Kkdj32@Qk4lP<<Nf5tV4(q6!G%^rBp$yMPA)PK{!R|K1E9ztvRcWCDt%l4oD~6UA6B##54~VXcCBjLA|lZqF94uPp#EK`J&5O;`eV_(=`XYr>jk?Lm?yU$W@6nXH-z;sE+^@@V6L>s|anZ7=yTNd<4OEL4$1ii~H<4_#|Fn>M3^PCy?^SoKHf|zx+8E!woKc#6n=~rQ5!)51^eMg|E4+HJet2FZE$FF?<j}8>}!xOLR<Lt-CaT0tyg{4&d9eT7Rqi91Q`uo!1w&{JTCKN{zu4NNu~_dibF@soSfOv*E^9`Mu(P{YtQ*z*F*@Jb9c=;s4<!VNyfZ)$4aY6s9rYAFDqs<{;jGYxwAC`<&0ur?5bF8_GMfIgnn)f82f<ew4il2~>n1|9wq$L{hF&<EI~LuIqT_hORT)<l(rTvL^tRj{HU9Pdh$$z>1+gi@ZOWkxbCx!(^!{R4jOREQ)ZWjZ5V)nK9US&4}>|cp+eOKKFa>?Ymzv9>C2yD>+uEd&Ihzdokc$K08Dx&^F)&?QEghIw`1CZ@BEsU)o39L1$d$a;nu$rHHwsvt$R0JkA1tdb^C}M0z;}P0zWNBtx8bKs@#VXxPApyYwMT16<1r|E3SRddF(wQ_zphux_?#Zp-iX4{L&l5Th3Id<)_42HV6f(dTslK7S2o9?a(wQV@t!<?BcvY4|lfUNAM+W%`&cQ(9Z29Ry=8@ZQ*{%^q;ZwoYWee);vMuV02=Uas`#r)9AE>-leA{!UT_QGdQl!Iybfo*&c7C2A#L^SjM9=Tl;1hPM;<2bf}JDgD3mJI=2lPLIdBymPnJnd^WEen6(&s5<=7rW}O+o0-5kXFkEB(a@i3rq?CO*FW|wkd}S=!$*`rb<av!JoxYB%;~*>#CPg_7p%)m+eu&lbZ*Y0RloS=KhJZ%{NMiv9B2|_"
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


_D1HIRE_ON = True       # v75 day-1 hire rescue (dormant unless thin cash)
_D1HIRE_IDX = 20        # schedule index of last day-0 seed buy (live step 21)
_D1HIRE_IDXS = (19, 20)  # v76: idx 19 carries BUY_SEED WHEAT 1 pre-hires too
_D1HIRE_SEED = 10       # nominal wheat-seed price (partial-fill unit)
_D1HIRE_RESERVE = 2     # day-1 EOD cash needed for all 3 hires ($1 lands 1)


def _d1hire_guard(action, farm, idx):
    """v75: skip the last day-0 wheat-seed buy when the projected day-1 EOD
    cash cannot fund the day-1 hires. The engine partial-fills seed buys, so
    projected EOD = money - largest affordable multiple of seed price.
    Identity (returns action untouched) unless idx matches AND the market is
    exactly the scheduled seed buy AND projected EOD < reserve. Mirror-safe:
    pure function of own state."""
    if not _D1HIRE_ON or int(idx) not in _D1HIRE_IDXS:
        return action
    mkt = action.get("market") or []
    if len(mkt) != 1 or not isinstance(mkt[0], list) or len(mkt[0]) < 3:
        return action
    if mkt[0][0] != "BUY_SEED" or mkt[0][1] != "WHEAT":
        return action
    try:
        qty = max(1, int(mkt[0][2]))
    except (TypeError, ValueError):
        return action
    if qty > 2:
        return action
    try:
        money = float((farm or {}).get("money", 0) or 0)
    except (TypeError, ValueError):
        return action
    afford = min(qty, int(money // _D1HIRE_SEED))
    spend = afford * _D1HIRE_SEED
    if money - spend >= _D1HIRE_RESERVE:
        return action
    if money < _D1HIRE_RESERVE and spend == 0:
        return action  # nothing affordable; skipping changes nothing
    action["market"] = []
    return action


_V76_FEEDSKIP_ON = False   # v76: CUT after ablation (see below). Code kept
# for future experiments. ABLATION 2026-09-19 (16g v76-feedonly vs v75):
# feed skip fired on seeds 0,2,4,5,6,7 and lost ALL 12 non-tie games
# (-$13..-$853, seat-symmetric) while hire-gen alone tied 16/16 $0.
# Hypothesis: endogenous prices (v68b lesson) -- our milk-supply cut props
# up milk for the still-feeding opponent. v67's +$907 does not transfer
# to the plan-0 economy. DO NOT re-enable without overturning evidence.
_V76_FEEDSKIP_START = 384  # d16: 11-cow wheat burn starts compounding
_V76_FEEDSKIP_END = 712    # terminal phase handles the rest


def _v76_skip_neg_ev_cow_feed(action, obs, farm, exec_turn):
    """v76: skip negative-EV cow feeding on deep-glut boards (escape-proof).

    1 wheat/day/cow -> ~1.1 milk/day. When milk is crashed ($1) and wheat is
    at ceiling ($40-50), each feeding burns ~$45 of wheat for ~$1 of milk.
    Skipping every other day halves that burn. The consecutive_unfed < 1
    guard guarantees animals are never unfed twice running (2 = escape).
    Sheep are never gated (wool is premium on exactly these boards).
    Identity unless in-window AND glut prices AND op is FEED on a COW tile
    with unfed < 1. Mirror-safe: pure function of own state + shared px."""
    if not _V76_FEEDSKIP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if not (_V76_FEEDSKIP_START <= t < _V76_FEEDSKIP_END):
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        milk_px = float(prices.get("MILK", 999) if isinstance(prices, dict) else 999)
        wheat_px = float(prices.get("WHEAT", 0) if isinstance(prices, dict) else 0)
    except (TypeError, ValueError, AttributeError):
        return action
    is_mid_glut = (t < 672 and milk_px <= 6.0 and wheat_px >= 35.0)
    is_late_neg_ev = (t >= 672 and milk_px <= 30.0 and wheat_px >= 25.0)
    if not (is_mid_glut or is_late_neg_ev):
        return action

    def gate(op, pos):
        if not isinstance(op, list) or not op or op[0] != "FEED":
            return op
        tile = _tile_at(farm, pos)
        if not isinstance(tile, dict) or tile.get("animal") != "COW":
            return op
        try:
            unfed = int(tile.get("consecutive_unfed", 0) or 0)
        except (TypeError, ValueError):
            unfed = 0
        if unfed >= 1:
            return op
        return ["PASS"]

    try:
        f_pos = _get(farm, "farmer", None) or [4, 4]
        action["farmer"] = gate(list(action.get("farmer") or ["PASS"]), f_pos)
        hands_act = [list(h or ["PASS"]) for h in (action.get("hands") or [])]
        hands_pos = list(_get(farm, "hands", []) or [])
        for i, h_act in enumerate(hands_act):
            if i < len(hands_pos):
                hands_act[i] = gate(h_act, hands_pos[i])
        action["hands"] = hands_act
    except Exception:
        pass
    return action


_V77_WOOLDUMP_ON = True    # v77 surplus outlet (wool + strawberry)
_V77_WOOL_MIN_PX = 100.0   # wool premium only; $1-wool boards stay dormant
_V77_STRAW_MIN_PX = 120.0  # strawberry premium (uncontested sink; v70b lesson)
_V77_WOOL_MIN_QTY = 6      # shed thresholds (_X-proven)
_V77_SHED_PRESSURE = 75    # total shed threshold (_X-proven)
_V77_WOOL_RESERVE = 2      # keep for schedule program
_V77_WOOL_CAP = 8          # small bursts to limit price impact
_V77_WOOL_FROM = 240       # d10+: herd built, avoid early cash disruption


_V78_PRICE_ROUTER_ON = True  # v78 price-adaptive tape routing at step 144
_V78_WOOL_SUPER_PX = 200.0   # route to Tape 12 (4C/14S)
_V78_MILK_SUPER_MAX = 40.0
_V78_WOOL_HIGH_PX = 160.0    # route to Tape 9 (6C/11S)
_V78_MILK_HIGH_MAX = 75.0

_V78_STAGED_LIQUIDATE_ON = True
_V78_LIQUIDATE_STEPS = (672, 695, 696, 707, 712)
_V78_FRAGILE_ITEMS = ("STRAWBERRY", "TOMATO", "WOOL", "MILK", "MELON")


def _v78_staged_liquidate(action, shed, obs, exec_turn):
    """v78: Clone-gated staged liquidation of high-value goods on steps 672, 695, 696, 707, 712.
    
    Son Pham (Ep 111273237) proved +$29k EV over v77 with identical 8C/6S/3G herd by
    front-running Tomato, Strawberry, Milk and Wool ahead of the universal step 715 market flood.
    Clone-gated to preserve 100% exact $0 mirror tie equity."""
    if not _V78_STAGED_LIQUIDATE_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t not in _V78_LIQUIDATE_STEPS:
        return action
    
    try:
        seat = int(_get(obs, "player", 0) or 0)
        farms = list(_get(obs, "farms", []) or [])
        my_farm = farms[seat] if seat < len(farms) else {}
        opp_farm = farms[1 - seat] if (1 - seat) < len(farms) else {}
        is_clone = (
            abs(float(opp_farm.get("money", 0) or 0) - float(my_farm.get("money", 0) or 0)) < 1.0
            and len(opp_farm.get("hands", []) or []) == len(my_farm.get("hands", []) or [])
        )
        if is_clone:
            return action
    except Exception:
        pass

    try:
        shed_d = shed or {}
        mkt = list(action.get("market") or [])
        slots_left = 10 - len(mkt)
        if slots_left <= 0:
            return action
        
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        
        for item in _V78_FRAGILE_ITEMS:
            if slots_left <= 0:
                break
            stock = max(0, int(_get(shed_d, item, 0) or 0))
            px = float(prices.get(item, 0) if isinstance(prices, dict) else 0)
            if stock >= 2 and px >= 10.0:
                qty = min(stock, 8) if t < 712 else stock
                existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL" and o[1] == item), None)
                if existing is not None:
                    existing[2] = max(int(existing[2]), qty)
                else:
                    mkt.append(["SELL", item, int(qty)])
                    slots_left -= 1
        action["market"] = mkt
    except Exception:
        pass
    return action


def _v77_wool_dump(action, shed, obs, exec_turn):
    """v77: dump surplus wool/strawberry under shed pressure into premium prices.

    Schedule sell program holds 8-23 WOOL into the $1 crash on sustained-wool
    boards (live -$8-25k) and holds 6-17 STRAW into $1 troughs (seed5 +$980
    locally). Small surplus bursts front-run the crash. MILK deliberately
    excluded: milk dumps ablated -$634 on seed1 (endogenous price trap).
    Identity unless in-window AND premium price AND pressure AND free slot.
    Mirror-safe: pure function of own shed + shared prices."""
    if not _V77_WOOLDUMP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V77_WOOL_FROM:
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
        wool_px = float(prices.get("WOOL", 0) if isinstance(prices, dict) else 0)
        straw_px = float(prices.get("STRAWBERRY", 0) if isinstance(prices, dict) else 0)
    except (TypeError, ValueError, AttributeError):
        return action
    try:
        shed_d = shed or {}
        wool = max(0, int(_get(shed_d, "WOOL", 0) or 0))
        straw = max(0, int(_get(shed_d, "STRAWBERRY", 0) or 0))
        total = sum(max(0, int(v or 0)) for v in dict(shed_d or {}).values()
                    if isinstance(v, (int, float)))
    except (TypeError, ValueError, AttributeError):
        return action
    if total < _V77_SHED_PRESSURE:
        return action
    try:
        mkt = action.get("market") or []
    except AttributeError:
        return action
    if wool >= _V77_WOOL_MIN_QTY and wool_px >= _V77_WOOL_MIN_PX and len(mkt) < 10:
        qty = min(wool - _V77_WOOL_RESERVE, _V77_WOOL_CAP)
        if qty > 0:
            mkt = list(mkt) + [["SELL", "WOOL", int(qty)]]
    if straw >= _V77_WOOL_MIN_QTY and straw_px >= _V77_STRAW_MIN_PX and len(mkt) < 10:
        qty = min(straw - _V77_WOOL_RESERVE, _V77_WOOL_CAP)
        if qty > 0:
            mkt = list(mkt) + [["SELL", "STRAWBERRY", int(qty)]]
    action["market"] = mkt
    return action


_V79_SUPPRESS_ON = False
_V79_SUPPRESS_FROM = 240
_V79_SUPPRESS_TO = 648
_V79_FLOORS = {"STRAWBERRY": 30.0, "MILK": 30.0, "MELON": 50.0, "WOOL": 30.0,
               "CARROT": 10.0, "TOMATO": 15.0}
_V79_PREMIUM = {"STRAWBERRY": 100.0, "MILK": 120.0, "MELON": 200.0,
                "WOOL": 150.0, "CARROT": 25.0, "TOMATO": 40.0,
                "WHEAT": 30.0, "EGG": 50.0, "FERTILIZER": 80.0}
_V79_BURST = 8

_V79_SAFE_DUMP_ON = True
_V79_SAFE_FROM = 240
_V79_SAFE_TO = 712
_V79_SAFE_ITEMS = ("WHEAT", "EGG", "FERTILIZER")
_V79_SAFE_PRESSURE = 80
_V79_SAFE_RESERVE = 5
_V79_SAFE_CAP = 10

_V79_FRONTRUN_ON = True
_V79_FRONTRUN_STEPS = (648, 672, 680, 690, 695, 696, 700, 707, 712)
_V79_FRONTRUN_ITEMS = ("STRAWBERRY", "MELON", "MILK", "WOOL", "CARROT", "TOMATO",
                       "WHEAT", "EGG", "FERTILIZER")


def _v79_suppress(action, obs, exec_turn):
    """v79: drop tape fragile SELLs priced at floor (mid-game self-harm)."""
    if not _V79_SUPPRESS_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V79_SUPPRESS_FROM or t >= _V79_SUPPRESS_TO:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if not any(len(o) >= 3 and o[0] == "SELL" and o[1] in _V79_FLOORS for o in mkt):
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
    except (TypeError, AttributeError):
        return action
    kept = []
    dropped = False
    for o in mkt:
        if len(o) >= 3 and o[0] == "SELL" and o[1] in _V79_FLOORS:
            try:
                px = float(prices.get(o[1], 999) if isinstance(prices, dict) else 999)
            except (TypeError, ValueError):
                px = 999.0
            if px <= float(_V79_FLOORS[o[1]]):
                dropped = True
                continue
        kept.append(o)
    if dropped:
        action["market"] = kept
    return action


def _v79_safe_dump(action, shed, obs, exec_turn):
    """v79: dump safe-sink surplus (wheat/egg/fert) under shed pressure."""
    if not _V79_SAFE_DUMP_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V79_SAFE_FROM or t > _V79_SAFE_TO:
        return action
    try:
        shed_d = dict(shed or {})
        total = sum(max(0, int(v or 0)) for v in shed_d.values()
                    if isinstance(v, (int, float)))
    except (TypeError, ValueError, AttributeError):
        return action
    if total < _V79_SAFE_PRESSURE:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    have = {o[1] for o in mkt if len(o) >= 2 and o[0] == "SELL"}
    added = []
    for item in _V79_SAFE_ITEMS:
        if len(mkt) + len(added) >= 10:
            break
        if item in have:
            continue
        try:
            stock = max(0, int(shed_d.get(item, 0) or 0))
        except (TypeError, ValueError):
            continue
        qty = min(stock - _V79_SAFE_RESERVE, _V79_SAFE_CAP)
        if qty > 0:
            added.append(["SELL", item, int(qty)])
    if added:
        sells = [o for o in mkt if o and o[0] == "SELL"] + added
        others = [o for o in mkt if not (o and o[0] == "SELL")]
        action["market"] = (sells + others)[:10]
    return action


def _v79_frontrun(action, shed, obs, exec_turn):
    """v79: price-aware pre-terminal front-run (Son Pham +$29k lesson).

    At PREMIUM prices behave like v78 (small qty-8 burst: no self-harm vs
    restrained opponents). Once the flood is underway (price below premium),
    dump FULL stock to exit before the $1 floor (race flooders). Step 712
    always dumps full (last chance: $1 beats $0 leftover). NO clone gate
    (0 ties in 239 live games). SELL-first reorder for full-shed buys."""
    if not _V79_FRONTRUN_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t not in _V79_FRONTRUN_STEPS:
        return action
    try:
        shed_d = dict(shed or {})
    except (TypeError, AttributeError):
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        prices = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
    except (TypeError, AttributeError):
        prices = {}
    for item in _V79_FRONTRUN_ITEMS:
        if len(mkt) >= 10:
            break
        try:
            stock = max(0, int(shed_d.get(item, 0) or 0))
        except (TypeError, ValueError):
            continue
        if stock < 2:
            continue
        try:
            px = float(prices.get(item, 0) if isinstance(prices, dict) else 0)
        except (TypeError, ValueError):
            px = 0.0
        if t >= 712:
            qty = int(stock)
        elif item in _V79_SAFE_ITEMS:
            qty = int(stock)
        elif px <= float(_V79_FLOORS.get(item, 0)):
            continue
        elif px >= float(_V79_PREMIUM.get(item, 0)):
            qty = min(int(stock), _V79_BURST)
        else:
            qty = int(stock)
        existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL"
                         and o[1] == item), None)
        if existing is not None:
            try:
                existing[2] = max(int(existing[2]), int(qty))
            except (TypeError, ValueError):
                pass
        else:
            mkt.append(["SELL", item, int(qty)])
    sells = [o for o in mkt if o and o[0] == "SELL"]
    others = [o for o in mkt if not (o and o[0] == "SELL")]
    action["market"] = (sells + others)[:10]
    return action


_V80_COWSUB_ON = False  # ABLATED 2026-09-24: 3-2 on firing boards (+$19.7k /
  # -$17.7k) -- 2-milk first-2 shops do NOT predict wool fate (later shops /
  # behavior decide; seed13 lost -$12.6k to 4th-shop YARN). Breakeven gamble
  # with +/-$12k variance. Code kept dormant (cf _V76_FEEDSKIP_ON precedent).
_V80_MILK_SHOPS = ("PIZZA_SHOP", "ICE_CREAM_SHOP", "SMOOTHIE_SHOP")
_V80_COWSUB_BUYS = {196: 2, 217: 1, 226: 1}
_V80_COWSUB_PICKUPS = {197: 4, 198: 5, 222: 2, 252: 0}
_V80_COWSUB_PLACES = {201: 5, 213: 4, 229: 2, 258: 0}

_V80_WOOLPRED_ON = True
_V80_WOOLPRED_FROM = 240
_V80_WOOLPRED_TO = 700
_V80_WOOLPRED_DIFF = 2


def _v80_cowsub_shops(shops):
    """True iff first-2 shops drain milk hard (>=2 of pizza/ice/smoothie)."""
    try:
        n = sum(1 for s in list(shops or [])[:2] if s in _V80_MILK_SHOPS)
    except (TypeError, AttributeError):
        return False
    return n >= 2


def _v80_cowsub(action, st):
    """v80: flip d8/d9 sheep buys+pickups+places to cows (12C/2S/3G).

    Labor-neutral: identical tiles, unit paths, op counts, headcount.
    Dormant unless latched at tape lock; graceful under weed-repair shifts."""
    if not _V80_COWSUB_ON:
        return action
    try:
        if not st.get("_cowsub"):
            return action
        t = int(st.get("exec_turn", -1))
    except (TypeError, ValueError, AttributeError):
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if t in _V80_COWSUB_BUYS:
        want = _V80_COWSUB_BUYS[t]
        for o in mkt:
            if (len(o) >= 3 and o[0] == "BUY_ANIMAL" and o[1] == "SHEEP"
                    and int(o[2]) == want):
                o[1] = "COW"
                break
        action["market"] = mkt
        return action
    hands = action.get("hands") or []
    if t in _V80_COWSUB_PICKUPS:
        i = _V80_COWSUB_PICKUPS[t]
        if 0 <= i < len(hands):
            h = hands[i]
            if (len(h) >= 2 and h[0] == "PICKUP" and h[1] == "SHEEP"):
                h[1] = "COW"
        return action
    if t in _V80_COWSUB_PLACES:
        i = _V80_COWSUB_PLACES[t]
        if 0 <= i < len(hands):
            h = hands[i]
            if (len(h) == 2 and h[0] == "PLACE" and h[1] == "SHEEP"):
                h[1] = "COW"
        return action
    return action


def _count_sheep(farm):
    n = 0
    try:
        tiles = farm.get("tiles", []) or []
    except AttributeError:
        return 0
    for row in tiles:
        for tile in row or []:
            if isinstance(tile, dict) and tile.get("animal") == "SHEEP":
                n += 1
    return n


def _v80_woolpred(action, shed, obs, exec_turn, tape_idx):
    """v80: predatory wool dump when opp out-sheeps us by >=2 (plan0 only).

    Crash destroys their volume income more than ours (shared price).
    Free slots only (never drops tape orders); dormant in mirror (diff 0)."""
    if not _V80_WOOLPRED_ON:
        return action
    try:
        t = int(exec_turn)
    except (TypeError, ValueError):
        return action
    if t < _V80_WOOLPRED_FROM or t > _V80_WOOLPRED_TO:
        return action
    if tape_idx != 0:
        return action
    try:
        mkt = list(action.get("market") or [])
    except AttributeError:
        return action
    if len(mkt) >= 10:
        return action
    try:
        seat = int(_get(obs, "player", 0) or 0)
        farms = list(_get(obs, "farms", []) or [])
        my = _count_sheep(farms[seat] if seat < len(farms) else {})
        opp = _count_sheep(farms[1 - seat] if (1 - seat) < len(farms) else {})
    except (TypeError, AttributeError, IndexError):
        return action
    if opp - my < _V80_WOOLPRED_DIFF:
        return action
    try:
        stock = max(0, int((shed or {}).get("WOOL", 0) or 0))
    except (TypeError, ValueError, AttributeError):
        return action
    if stock < 3:
        return action
    existing = next((o for o in mkt if len(o) >= 3 and o[0] == "SELL"
                     and o[1] == "WOOL"), None)
    if existing is not None:
        try:
            existing[2] = max(int(existing[2]), int(stock))
        except (TypeError, ValueError):
            pass
    else:
        mkt.append(["SELL", "WOOL", int(stock)])
    sells = [o for o in mkt if o and o[0] == "SELL"]
    others = [o for o in mkt if not (o and o[0] == "SELL")]
    action["market"] = (sells + others)[:10]
    return action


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
            shop_choice = int(_SHOP_PLANS.get(_shops, 0) or 0)
            if shop_choice != 0:
                st["_tape_idx"] = shop_choice
            elif _V78_PRICE_ROUTER_ON:
                try:
                    px_dict = (_get(_get(obs, "market", {}) or {}, "prices", {}) or {})
                    wool_px = float(px_dict.get("WOOL", 0) if isinstance(px_dict, dict) else 0)
                    milk_px = float(px_dict.get("MILK", 0) if isinstance(px_dict, dict) else 0)
                except (TypeError, ValueError, AttributeError):
                    wool_px, milk_px = 0.0, 0.0
                if wool_px >= _V78_WOOL_SUPER_PX and milk_px <= _V78_MILK_SUPER_MAX:
                    st["_tape_idx"] = 12  # 4C / 14S ultra-sheep
                elif wool_px >= _V78_WOOL_HIGH_PX and milk_px <= _V78_MILK_HIGH_MAX:
                    st["_tape_idx"] = 9   # 6C / 11S sheep-heavy
                else:
                    st["_tape_idx"] = 0
            else:
                st["_tape_idx"] = 0
            st["_tape"] = _TAPES.get(st["_tape_idx"], _ACTIONS)
            st["tape_locked"] = True
            if _V80_COWSUB_ON and st["_tape_idx"] == 0 and _v80_cowsub_shops(_shops):
                st["_cowsub"] = True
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

        if _D1HIRE_ON:
            action = _d1hire_guard(action, farm, idx)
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
        if _V77_WOOLDUMP_ON:
            action = _v77_wool_dump(action, shed_now2, obs, st["exec_turn"])
        if _V78_STAGED_LIQUIDATE_ON:
            action = _v78_staged_liquidate(action, shed_now2, obs, st["exec_turn"])
        if _V79_SUPPRESS_ON:
            action = _v79_suppress(action, obs, st["exec_turn"])
        if _V79_SAFE_DUMP_ON:
            action = _v79_safe_dump(action, shed_now2, obs, st["exec_turn"])
        if _V79_FRONTRUN_ON:
            action = _v79_frontrun(action, shed_now2, obs, st["exec_turn"])
        if _V80_COWSUB_ON:
            action = _v80_cowsub(action, st)
        if _V80_WOOLPRED_ON:
            action = _v80_woolpred(action, shed_now2, obs, st["exec_turn"],
                                   st.get("_tape_idx", 0))
        if _V76_FEEDSKIP_ON:
            action = _v76_skip_neg_ev_cow_feed(action, obs, farm, st["exec_turn"])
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

