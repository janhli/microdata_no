# Anslag 2036/2046 fra H6: antall 2026 (A2/A10) x andel bosatt etter 10 år (C2)
navn=['Ikke innv.','Norden','Vest-Europa mv.','Øst-Europa','Asia','Afrika','Latin-Am./uoppg.']
A2={0:[258323,302772,302192,272971,258434,230256,203773,114298,83472],
1:[6733,6144,5830,4848,3667,2958,2843,1689,1275],
2:[12315,10609,8792,6601,4474,3546,3032,1846,1224],
3:[40529,28769,20012,14975,8783,4736,2207,1153,816],
4:[26128,21632,17548,12927,8550,4954,2759,1238,797],
5:[10620,7933,5876,3772,2016,1105,635,305,235],
6:[3579,2531,2075,1735,1156,689,396,195,106]}
A10={1:[1512,1385,1270,1001,646,509,522,326,261],
2:[2047,1770,1319,1027,715,552,537,336,243],
3:[6709,4494,3028,2132,1190,609,321,161,135],
4:[5080,4023,3352,2479,1693,1062,579,267,156],
5:[1660,1141,777,465,239,148,67,41,35],
6:[607,386,297,265,152,91,67,19,11]}
R={0:[96.88,95.25,92.22,87.78,80.05,67.78,47.50,24.02,5.88],
1:[83.53,82.07,76.48,74.09,74.30,67.97,49.26,28.41,8.54],
2:[82.53,81.20,78.69,77.95,77.50,67.81,50.43,28.15,11.05],
3:[79.57,77.89,70.24,72.99,73.08,61.27,45.71,26.34,18.96],
4:[94.28,93.00,90.42,85.09,78.29,64.30,49.64,37.47,34.75],
5:[90.96,89.69,85.71,81.75,77.02,67.99,60.00,39.66,31.58],
6:[91.29,89.09,85.30,80.75,74.79,72.94,55.37,43.48,27.91]}
def r(l,g,egen):
    # g = 0..8. For 77+ (g>=6) brukes ikke-innvandrernes andel i hovedanslaget
    if g>8: g=8
    if not egen and g>=6: return R[0][g]/100
    return R[l][g]/100
def anslag(N,l,egen):
    # 2036: gruppe g -> g+2 ; 67+ i 2036 = grupper g>=2 (57+ i 2026); 77+ = g>=4 (67+ i 2026)
    n36_67=sum(N[g]*r(l,g,egen) for g in range(2,9))
    n36_77=sum(N[g]*r(l,g,egen) for g in range(4,9))
    n46_67=sum(N[g]*r(l,g,egen)*r(l,g+2,egen) for g in range(0,9))
    n46_77=sum(N[g]*r(l,g,egen)*r(l,g+2,egen) for g in range(2,9))
    return n36_67,n36_77,n46_67,n46_77
def vis(tittel,data,ikke=None):
    print(tittel)
    print(f"{'':18}{'67+ 2026':>9}{'77+ 2026':>9}{'67+ 2036':>9}{'77+ 2036':>9}{'67+ 2046':>9}{'77+ 2046':>9}{'(egen 67+ 2036)':>16}")
    tot=[0]*6
    for l,N in data.items():
        a=anslag(N,l,False); e=anslag(N,l,True)
        n26=sum(N[4:]); n26_77=sum(N[6:])
        rad=[n26,n26_77,*a]
        if l>0: tot=[t+x for t,x in zip(tot,rad)]
        print(f"{navn[l]:18}"+"".join(f"{x:9.0f}" for x in rad)+f"{e[0]:16.0f}")
    print(f"{'Alle innvandrere':18}"+"".join(f"{x:9.0f}" for x in tot))
    if ikke is not None:
        i=[sum(ikke[4:]),sum(ikke[6:]),*anslag(ikke,0,False)]
        print("Andel innvandrere:", " ".join(f"{100*t/(t+x):.1f}%" for t,x in zip(tot,i)))
    print()
vis("HELE LANDET",{l:A2[l] for l in range(0,7)})
vis("Bare innvandrere + andel, hele landet",{l:A2[l] for l in range(1,7)},ikke=A2[0])
vis("AKERSHUS (uten Gran)",A10)
