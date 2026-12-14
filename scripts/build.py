import json, os, sys
OUT=sys.argv[1]; os.makedirs(OUT+'/reports',exist_ok=True)
days_raw="H|12-09|36|12|4|3|0|31.01;A|12-09|50|7|5|2|0|65.14;H|12-08|40|11|7|3|0|50.89;A|12-08|80|11|4|3|1|63.63;H|12-07|39|11|4|4|0|28.62;A|12-07|68|10|6|5|1|59.52;H|12-04|40|2|0|0|0|0.0;A|12-04|80|14|5|3|0|65.74;H|12-03|31|4|1|1|0|7.95;A|12-03|101|17|5|2|0|55.19;H|12-02|27|9|7|5|0|46.13;A|12-02|23|8|6|4|1|61.96;H|11-24|10|0|0|0|0|0.0;A|11-24|14|0|0|0|0|0.0;H|11-23|57|2|1|1|0|7.95;A|11-23|213|14|3|3|1|29.54;H|11-20|42|3|1|1|0|7.16;A|11-20|172|17|7|5|0|61.69;H|11-19|64|7|2|2|0|14.32;A|11-19|56|8|5|2|0|60.6;H|11-18|63|7|4|4|1|30.07;A|11-18|74|7|4|4|0|63.13;H|11-17|60|8|4|4|0|34.83;A|11-17|85|10|5|4|0|58.27"
src_raw="A|Premium Referral|99|52|20|16|1|243.22;H|Tier 1|425|36|18|13|0|138.34;H|Tier 3|52|32|13|13|1|95.94;A|Premium Paid Search 6|46|18|6|3|0|75.22;A|Paid Search|45|14|7|5|1|50.21;A|Premium Paid Search 2|25|13|7|4|2|74.52;A|Email|16|9|4|3|0|45.29;A|Internal SEO 2|11|8|6|3|0|83.35;H|Home SearchB|15|5|3|1|0|19.88;A|Native/Display/Social 2|7|4|1|0|0|16.23;H|Tier 2|2|2|1|1|0|4.77;A|Premium Paid Search 5C|3|2|2|2|0|20.39;H|Home Search Premium|10|1|0|0|0|0.0;A|Internal SEO|6|1|1|1|0|14.07;A|Native/Display/Social|675|1|1|0|0|21.91;A|Premium Paid Search 3|8|1|0|0|0|0.0;H|Home Search|5|0|0|0|0|0.0"
psrc_raw="H|Tier 3|c|3;H|Tier 1|c|2;A|Premium Paid Search 5C|c|1;A|Premium Referral|c|9;A|Premium Referral|q|3;A|Internal SEO 2|c|3;A|Internal SEO|c|1;A|Premium Paid Search 2|c|2;A|Premium Paid Search 2|q|1;A|Paid Search|c|2;A|Premium Paid Search 6|c|1;A|Email|c|2;A|Email|q|2"
pday_raw="H|11-18|c|2;H|12-02|c|1;H|12-07|c|1;H|12-08|c|1;A|12-08|q|3;A|11-20|q|1;A|12-04|q|1;A|12-07|q|1;A|11-20|c|3;A|11-23|c|1;A|12-02|c|3;A|12-03|c|2;A|12-07|c|3;A|12-08|c|3;A|11-17|c|2;A|12-04|c|1;A|11-18|c|3"
import datetime as dt
alldays=[(dt.date(2026,11,17)+dt.timedelta(i)) for i in range(28)]
def blank(): return dict(s=0,i=0,k=0,l=0,ca=0,sp=0.0,c=0,q=0,b=0)
D={k:{d.strftime('%m-%d'):blank() for d in alldays} for k in 'AH'}
for r in days_raw.split(';'):
    k,d,s,i,c,l,ca,sp=r.split('|'); D[k][d].update(s=int(s),i=int(i),k=int(c),l=int(l),ca=int(ca),sp=float(sp))
for r in pday_raw.split(';'):
    k,d,t,n=r.split('|'); D[k][d][t]+=int(n)
S={'A':{},'H':{}}
for r in src_raw.split(';'):
    k,n,s,i,c,l,ca,sp=r.split('|'); S[k][n]=dict(s=int(s),i=int(i),k=int(c),l=int(l),ca=int(ca),sp=float(sp),c=0,q=0,b=0)
for r in psrc_raw.split(';'):
    k,n,t,v=r.split('|'); S[k][n][t]+=int(v)
def tot(rows):
    t=blank()
    for r in rows:
        for f in t: t[f]+=r[f]
    return t
TA=tot(D['A'].values()); TH=tot(D['H'].values())
# sanity vs portal totals
assert TA['l']==37 and TH['l']==28 and TA['c']==21 and TA['q']==6 and TH['c']==5, (TA,TH)
TB={f:TA[f]+TH[f] for f in TA}
BLUE='#0479DF'
def pct(a,b): return f"{a/b*100:.1f}%" if b else "—"
def money(x): return f"${x:,.2f}"
CSS=f"""
:root{{--blue:{BLUE};--bg:#f6f8fb;--card:#fff;--ink:#14202e;--mute:#5b6b7d;--line:#e3e8ef;--soft:#e8f2fd;--blue2:#7fb8ef}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0d1520;--card:#152131;--ink:#e8eef5;--mute:#94a3b5;--line:#24344a;--soft:#17314d;--blue2:#3f6f9c}}}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif;background:var(--bg);color:var(--ink)}}
.wrap{{max-width:1100px;margin:0 auto;padding:32px 24px 56px}}
header{{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;border-bottom:3px solid var(--blue);padding-bottom:16px;margin-bottom:24px}}
.brand{{font-weight:800;letter-spacing:.08em;color:var(--blue);font-size:13px}}h1{{margin:4px 0 0;font-size:28px}}
.meta{{color:var(--mute);font-size:13px;text-align:right}}
a{{color:var(--blue)}} .back{{font-size:13px;text-decoration:none}}
h2{{font-size:18px;margin:32px 0 4px}} .sub{{color:var(--mute);font-size:13px;margin:0 0 12px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}}
.kpi{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}}
.kpi .l{{color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.05em}}.kpi .v{{font-size:26px;font-weight:700;margin-top:2px}}.kpi .n{{color:var(--mute);font-size:12px}}
.kpi.hl{{border-top:3px solid var(--blue)}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}th,td{{padding:8px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}}th:first-child,td:first-child{{text-align:left}}th{{color:var(--mute);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.04em}}
tr.total td{{font-weight:700;border-top:2px solid var(--line)}}
.funnel .row{{display:grid;grid-template-columns:150px 1fr 90px;align-items:center;gap:12px;margin:6px 0}}.funnel .bar{{height:26px;background:var(--blue);border-radius:6px;min-width:3px}}.funnel .lab small{{display:block;color:var(--mute);font-size:11px}}.funnel .num{{text-align:right;font-weight:700}}.funnel .conv{{color:var(--mute);font-size:12px;margin:-2px 0 4px 162px}}
.note{{color:var(--mute);font-size:13px;margin-top:10px}}
.legend{{display:flex;gap:16px;font-size:12px;color:var(--mute);margin-bottom:6px}}.sw{{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:middle}}
ul.recs li{{margin:6px 0}}
footer{{margin-top:40px;color:var(--mute);font-size:12px;border-top:1px solid var(--line);padding-top:12px}}
.grid2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.rc{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px;display:flex;flex-direction:column;gap:8px}}
.tag{{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--blue)}}.rc h3{{margin:0;font-size:18px}}.rc p{{margin:0;color:var(--mute);font-size:14px}}
.chips{{display:flex;gap:6px;flex-wrap:wrap}}.chip{{font-size:12px;background:var(--soft);color:var(--ink);padding:2px 8px;border-radius:999px}}
.btn{{align-self:flex-start;margin-top:6px;background:var(--blue);color:#fff;text-decoration:none;padding:8px 14px;border-radius:8px;font-weight:600;font-size:14px}}
"""
RANGE="Nov 17 – Dec 14, 2026"
def page(title,body,back=True):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Mangold &amp; Associates</title><style>{CSS}</style></head><body><div class="wrap">
<header><div><div class="brand">GOAL</div><h1>{title}</h1>{'<a class="back" href="../index.html">← All reports</a>' if back else ''}</div><div class="meta">Prepared for Mangold &amp; Associates<br>{RANGE}<br>Prepared Dec 14, 2026</div></header>
{body}
<footer>All conversion metrics are calculated based on Leads, not Clicks. Data reported in Pacific Time. Contacted and Quoted reflect dispositions imported Dec 14, 2026.</footer></div></body></html>"""
def kpis(t):
    cpa = money(t['sp']/t['b']) if t['b'] else "—"
    items=[("Leads",str(t['l']),f"plus {t['ca']} inbound calls",False),("Contact Rate",pct(t['c'],t['l']),f"{t['c']} contacted",True),("Quote Rate",pct(t['q'],t['l']),f"{t['q']} quoted · {pct(t['q'],t['c'])} of contacted",True),("Policies",str(t['b']),"reported to date",False),("CPA",cpa,"cost per policy",True),("Spend",money(t['sp']),RANGE,False)]
    return '<div class="kpis">'+''.join(f'<div class="kpi{" hl" if h else ""}"><div class="l">{a}</div><div class="v">{b}</div><div class="n">{c}</div></div>' for a,b,c,h in items)+'</div>'
def funnel(t):
    st=[("Eligible searches","bids placed",t['s']),("Your ad shown","impressions",t['i']),("Clicks","",t['k']),("Leads","",t['l']),("Contacted","",t['c']),("Quoted","",t['q']),("Policies","bound",t['b'])]
    import math
    mx=math.log10(st[0][2]+1)
    out='<div class="card funnel">'
    for n,(a,s,v) in enumerate(st):
        w=max(0.5,math.log10(v+1)/mx*100) if v else 0.5
        if n>0: out+=f'<div class="conv">↓ {pct(v,st[n-1][2])}</div>'
        out+=f'<div class="row"><div class="lab">{a}{f"<small>{s}</small>" if s else ""}</div><div><div class="bar" style="width:{w:.1f}%"></div></div><div class="num">{v:,}</div></div>'
    return out+f'</div><p class="note">Bar length on a log scale. Step rates: ad shown {pct(t["i"],t["s"])} of searches, clicked {pct(t["k"],t["i"])} of the time, {pct(t["l"],t["k"])} of clicks became a lead, {pct(t["c"],t["l"])} of leads contacted, {pct(t["q"],t["c"])} of contacted quoted.</p>'
def daily(keys,title):
    dates=[d.strftime('%m-%d') for d in alldays]
    W,H,P=1000,220,30; bw=(W-2*P)/len(dates)
    def g(d,f): return sum(D[k][d][f] for k in keys)
    ml=max(max(g(d,'l') for d in dates),1); ms=max(max(g(d,'sp') for d in dates),1)
    svg=f'<svg viewBox="0 0 {W} {H+30}" width="100%" role="img" aria-label="{title}">'
    for i,d in enumerate(dates):
        x=P+i*bw; l=g(d,'l'); c=g(d,'c'); sp=g(d,'sp')
        dd=alldays[i]
        if dd.weekday()>=5: svg+=f'<rect x="{x:.1f}" y="0" width="{bw:.1f}" height="{H}" fill="var(--line)" opacity=".45"/>'
        hl=l/ml*(H-20); hc=c/ml*(H-20)
        svg+=f'<rect x="{x+bw*.15:.1f}" y="{H-hl:.1f}" width="{bw*.7:.1f}" height="{hl:.1f}" fill="var(--blue2)"><title>{dd:%b %-d}: {l} leads, {c} contacted, ${sp:,.2f} spend</title></rect>'
        svg+=f'<rect x="{x+bw*.15:.1f}" y="{H-hc:.1f}" width="{bw*.7:.1f}" height="{hc:.1f}" fill="var(--blue)"/>'
        if l: svg+=f'<text x="{x+bw/2:.1f}" y="{H-hl-4:.1f}" font-size="11" text-anchor="middle" fill="var(--ink)">{l}</text>'
        if i%2==0: svg+=f'<text x="{x+bw/2:.1f}" y="{H+16}" font-size="10" text-anchor="middle" fill="var(--mute)">{dd:%b %-d}</text>'
    svg+=f'<line x1="{P}" x2="{W-P}" y1="{H}" y2="{H}" stroke="var(--line)"/></svg>'
    return f'<div class="card"><div class="legend"><span><span class="sw" style="background:var(--blue2)"></span>Leads</span><span><span class="sw" style="background:var(--blue)"></span>Contacted</span><span><span class="sw" style="background:var(--line)"></span>Weekend</span></div>{svg}</div>'
def ctable(rows,label="Campaign"):
    h=f'<tr><th>{label}</th><th>Searches</th><th>Ad shown</th><th>Clicks</th><th>Leads</th><th>Calls</th><th>Contacted</th><th>Contact rate</th><th>Quoted</th><th>Quote rate</th><th>Policies</th><th>Spend</th></tr>'
    b=''
    for n,t,cls in rows:
        b+=f'<tr class="{cls}"><td>{n}</td><td>{t["s"]:,}</td><td>{t["i"]:,}</td><td>{t["k"]}</td><td>{t["l"]}</td><td>{t["ca"]}</td><td>{t["c"]}</td><td>{pct(t["c"],t["l"])}</td><td>{t["q"]}</td><td>{pct(t["q"],t["l"])}</td><td>{t["b"]}</td><td>{money(t["sp"])}</td></tr>'
    return f'<div class="card" style="overflow-x:auto"><table>{h}{b}</table></div>'
def srctable(k):
    rows=sorted([(n,t) for n,t in S[k].items() if t['l']>0 or t['c']>0], key=lambda x:-x[1]['l'])
    other=tot([t for n,t in S[k].items() if not (t['l']>0)]) if False else None
    return ctable([(n,t,'') for n,t in rows]+[("Total",tot([t for _,t in rows]),'total')],"Traffic source")+'<p class="note">Sources with at least one lead. Totals cover these sources only.</p>'
def rate_bars(rows):
    out='<div class="card">'
    for n,a,b in rows:
        v=a/b*100 if b else 0
        out+=f'<div class="funnel"><div class="row"><div class="lab">{n}</div><div><div class="bar" style="width:{max(v,0.5):.1f}%"></div></div><div class="num">{pct(a,b)}</div></div></div>'
    return out+'</div>'

# Blended
blend=f"""<h2>Results summary</h2><p class="sub">Auto and Home combined · {RANGE}</p>{kpis(TB)}
<h2>Conversion funnel</h2><p class="sub">{RANGE}</p>{funnel(TB)}
<h2>Campaign comparison</h2><p class="sub">{RANGE}</p>{ctable([("Auto (IA)",TA,''),("Home (IA)",TH,''),("Total",TB,'total')])}
<div class="grid2" style="margin-top:16px"><div><h2 style="margin-top:0">Contact rate by campaign</h2><p class="sub">Contacted ÷ leads</p>{rate_bars([("Auto",TA['c'],TA['l']),("Home",TH['c'],TH['l']),("Combined",TB['c'],TB['l'])])}</div>
<div><h2 style="margin-top:0">Quote rate by campaign</h2><p class="sub">Quoted ÷ leads</p>{rate_bars([("Auto",TA['q'],TA['l']),("Home",TH['q'],TH['l']),("Combined",TB['q'],TB['l'])])}</div></div>
<h2>Daily leads and contacts</h2><p class="sub">{RANGE}</p>{daily('AH','Daily leads, both campaigns')}
<h2>Recommendations</h2><div class="card"><ul class="recs">
<li>Keep dispositions current in Lead Manager and send an updated export before each review, including any policies bound, so CPA can be reported.</li>
<li>Home leads are contacted at {pct(TH['c'],TH['l'])} vs {pct(TA['c'],TA['l'])} on Auto. Calling Home leads within the first five minutes, with a same-day second attempt, is the main lever on Home results.</li>
<li>Auto quotes ({TA['q']}) are concentrated in a few traffic sources. We will review source-level results and adjust as more outcomes come in.</li>
</ul></div>"""
def camp(k,T,name):
    oth='H' if k=='A' else 'A'
    recs = (f"""<li>{TA['c']} of {TA['l']} Auto leads contacted ({pct(TA['c'],TA['l'])}) and {TA['q']} quoted. Updating quote outcomes to bound or not bound will let us report CPA.</li>
<li>Premium Referral produced {S['A']['Premium Referral']['l']} leads, {S['A']['Premium Referral']['c']} contacted and {S['A']['Premium Referral']['q']} quoted. We will keep this source fully funded.</li>
<li>We will review the sources with leads but no contacts yet as more outcomes come in.</li>""" if k=='A' else
            f"""<li>{TH['c']} of {TH['l']} Home leads contacted ({pct(TH['c'],TH['l'])}), no quotes recorded yet. Calling Home leads within the first five minutes, with a same-day second attempt, is the main lever.</li>
<li>Tier 1 and Tier 3 produced {S['H']['Tier 1']['l']+S['H']['Tier 3']['l']} of {TH['l']} Home leads. We will review results by tier once more outcomes are recorded.</li>
<li>Please record quotes and binds on Home leads in Lead Manager so they carry into the next import.</li>""")
    return f"""<h2>Results summary</h2><p class="sub">{name} · {RANGE}</p>{kpis(T)}
<h2>Conversion funnel</h2><p class="sub">{RANGE}</p>{funnel(T)}
<h2>Daily leads and contacts</h2><p class="sub">{RANGE}</p>{daily(k,'Daily leads')}
<h2>Results by traffic source</h2><p class="sub">{RANGE}</p>{srctable(k)}
<h2>Recommendations</h2><div class="card"><ul class="recs">{recs}</ul></div>"""
open(OUT+'/reports/campaign-overview.html','w').write(page("Campaign Overview",blend))
open(OUT+'/reports/auto-campaign.html','w').write(page("Auto Campaign (IA)",camp('A',TA,'Auto (IA)')))
open(OUT+'/reports/home-campaign.html','w').write(page("Home Campaign (IA)",camp('H',TH,'Home (IA)')))
cards=[("Blended","Campaign Overview","Auto and Home combined: results, funnel, and campaign comparison.",["Contact rate","Quote rate","Funnel","Daily trend"],"reports/campaign-overview.html"),
("Auto","Auto Campaign (IA)","Auto results, funnel, daily trend, and results by traffic source.",["Contact rate","Quote rate","Sources"],"reports/auto-campaign.html"),
("Home","Home Campaign (IA)","Home results, funnel, daily trend, and results by traffic source.",["Contact rate","Quote rate","Sources"],"reports/home-campaign.html")]
body='<p>Three performance reports: a combined overview and one for each campaign. Reports are updated before each review. Please let me know if there\'s anything specific you\'d like to focus on.</p><div class="cards">'+''.join(f'<div class="rc"><div class="tag">{t}</div><h3>{h}</h3><p>{d}</p><div class="chips">{"".join(f"<span class=chip>{c}</span>" for c in ch)}</div><a class="btn" href="{u}">Open report</a></div>' for t,h,d,ch,u in cards)+'</div>'
open(OUT+'/index.html','w').write(page("Performance Reports",body,back=False))
print(TA,TH,TB)
