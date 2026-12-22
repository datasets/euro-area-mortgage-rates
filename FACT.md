# Fact sheet (excluded from DataHub sync)
October 2026: euro area 3.71%, Latvia 4.55, Estonia 4.52, Lithuania 4.37, Germany 4.26, Italy 3.72, France 3.23, Spain 3.00, Croatia 2.93, Malta 1.86. Euro area 1.33 (2022-01), 4.03 (2023-11, x3.03 in 22 months); October 2026 is x2.79 January 2022. Germany: 2023 peak 4.22 (2023-11), last at 4.26 or more in 2009-04 (4.26); the only country above its own 2023 maximum, and above its own 2022-24 maximum. Malta: 1.58 (2022-01), maximum since then 2.37 (2023-02), cheapest every month from 2023-03. Finland: cheapest or joint cheapest in 185 of 286 months, low 0.72 (2021-04, the lowest in the dataset), 4.43 (2023-10); last cheapest in 2022-05. Widest gap 4.15 points, 2023-10: Estonia 6.32, Latvia 5.94, Lithuania 5.89, Malta 2.17. Payment on EUR 200,000 over 25 years, equal monthly instalments at a constant rate: 784 at 1.33%, 1,059 at 4.03%, 1,024 at 3.71%.
Checked by hand on 2026-12-23: the ECB press release of 2 December 2026 gives the same 3.71% for October (up 9 basis points). All 5,296 observations carry status A (normal) and F (free to publish) in the full API response. The plain volume-weighted average (series ...A2C.A.R.A...) differs by 0.01 to 0.10 points on average by country; it starts in 2000 but has blanks for Cyprus, Estonia, Greece, Latvia, Luxembourg, Malta, Slovakia and Slovenia.
Share of new home loans floating or fixed for up to a year (ECB dataset RAI, RAI.M.<country>.SVLHPHH.EUR.MIR.Z), November 2025 to October 2026: Finland 94 to 96%, Estonia 98 to 99, Latvia 93 to 96, Lithuania 94 to 97, Germany 11 to 13, France 3 to 5, Slovenia 1 to 2.
"New business" includes renegotiations: https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/bank_interest_rates/mfi_interest_rates/html/index.en.html

```
python3 - <<'E'
import csv
w=list(csv.DictReader(open('data/wide.csv')));C=[k for k in w[0] if k not in('month','euro_area')]
s={k:{r['month']:float(r[k]) for r in w if r[k]} for k in C+['euro_area']};L=w[-1]['month'];u=s['euro_area']
print('latest',L,sorted(((s[k][L],k) for k in s),reverse=True))
print('euro area',{m:u[m] for m in('2022-01','2023-11',L)},'ratio to Jan 2022 %.2f'%(u[L]/u['2022-01']),'2023-11 %.2f'%(u['2023-11']/u['2022-01']),'peak since 2010',max((u[m],m) for m in u if m>'2010'))
g=s['germany'];print('Germany last at or above latest',max(m for m in g if m<L and g[m]>=g[L]),'2023 max',max(g[m] for m in g if m[:4]=='2023'))
print('above own 2023 max',[k for k in C if any(m[:4]=='2023' for m in s[k]) and s[k][L]>max(s[k][m] for m in s[k] if m[:4]=='2023')])
print('above own max of 2022-24',[k for k in C if k!='bulgaria' and s[k][L]>max(s[k][m] for m in s[k] if '2022'<=m<'2025')])
pay=lambda r,n=300,a=200000:a*(r/1200)/(1-(1+r/1200)**-n)
print('payment 200k 25y',[round(pay(u[m])) for m in('2022-01','2023-11',L)])
t=s['malta'];print('Malta Jan 2022',t['2022-01'],'max since',max((t[m],m) for m in t if m>='2022'))
low={r['month']:min((s[k][r['month']],k) for k in C if r['month'] in s[k]) for r in w}
print('Finland cheapest',sum(v[1]=='finland' for v in low.values()),'of',len(w),'; last month Malta not cheapest',max(m for m in low if low[m][1]!='malta'))
print('ties for cheapest',[m for m in low if sum(s[k].get(m)==low[m][0] for k in C)>1 and (low[m][1] in('finland','malta') or m>'2023')])
print('all-time low',min((v,k,m) for k in s for m,v in s[k].items()),'Finland Oct 2023',s['finland']['2023-10'])
sp={m:max(s[k][m] for k in C if m in s[k])-low[m][0] for m in low};m=max(sp,key=sp.get);print('widest gap',m,round(sp[m],2),{k:s[k][m] for k in('estonia','latvia','lithuania','malta')})
print('swing Jan22 to Oct23, points',sorted(((round(s[k]['2023-10']-s[k]['2022-01'],2),k) for k in C if '2022-01' in s[k]),reverse=True)[:6])
print('gaps',{k:sum(1 for r in w if r['month']>=min(s[k]) and not r[k]) for k in s if any(r['month']>=min(s[k]) and not r[k] for r in w)})
```
