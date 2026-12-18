
from collections import Counter
DEMO={"scientists":[{"name":"Marie Curie","field":"Physics","country":"Poland","born":1867},{"name":"Rosalind Franklin","field":"Chemistry","country":"United Kingdom","born":1920},{"name":"Katherine Johnson","field":"Mathematics","country":"United States","born":1918},{"name":"Tu Youyou","field":"Medicine","country":"China","born":1930},{"name":"Chien-Shiung Wu","field":"Physics","country":"China","born":1912},{"name":"Maryam Mirzakhani","field":"Mathematics","country":"Iran","born":1977}]}
def _era(y):
    return "before 1800" if y<1800 else "1800s" if y<1900 else "1900-1949" if y<1950 else "1950+"
def analyze(data):
    sci=data.get("scientists")
    if not sci: raise ValueError("scientists[] required")
    items=[]
    for s in sci:
        born=int(s["born"]); items.append({"name":str(s["name"]),"field":str(s.get("field","Other")),"country":str(s.get("country","Unknown")),"born":born,"era":_era(born)})
    items.sort(key=lambda x:x["born"])
    fields=dict(Counter(i["field"] for i in items)); countries=dict(Counter(i["country"] for i in items)); eras=dict(Counter(i["era"] for i in items))
    span=items[-1]["born"]-items[0]["born"]
    score=min(100,round(len(items)*6+len(fields)*7+len(countries)*4))
    metrics=[{"label":"scientists","value":len(items)},{"label":"fields","value":len(fields)},{"label":"countries","value":len(countries)},{"label":"span years","value":span},{"label":"score","value":score}]
    return {"agent":"ara1694","count":len(items),"score":score,"fields":fields,"countries":countries,"eras":eras,"earliest":items[0],"latest":items[-1],"span_years":span,"items":items,"metrics":metrics,"notes":["diversity score rewards entries, fields and countries in your collection"]}

def grafico_svg():
    r=analyze(DEMO); mx=max([abs(m["value"]) for m in r["metrics"]]+[1]); bars=""
    for i,m in enumerate(r["metrics"]):
        w=max(4,abs(m["value"])/mx*420); y=70+i*52
        bars+=f'<text x="30" y="{y+18}" fill="#dbeafe" font-size="15">{m["label"]}</text><rect x="230" y="{y}" width="{w:.1f}" height="26" rx="8" fill="#4ade80"/><text x="{240+w:.1f}" y="{y+18}" fill="#fff" font-size="15">{m["value"]}</text>'
    h=90+len(r["metrics"])*52
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="760" height="{h}" rx="24" fill="#0b1220"/><text x="30" y="42" fill="#fff" font-size="24" font-family="sans-serif">Women in Science Atlas — demo</text>{bars}</svg>\n'
