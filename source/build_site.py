import json, re, html, os, shutil, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://sara-r-jaeger.github.io"
OUT = os.path.abspath(os.path.join(HERE, ".."))
shutil.rmtree(OUT + "/papers", ignore_errors=True); os.makedirs(OUT + "/papers")
pilot = json.load(open(os.path.join(HERE,"paper_summaries.json")))
entries = json.load(open(os.path.join(HERE,"publications.json")))
CV = json.load(open(os.path.join(HERE,"cv.json")))
PREVIEW = os.environ.get("PREVIEW") == "1"   # PREVIEW=1 also shows unconfirmed CV items, highlighted
def shown(items): return [i for i in items if i.get("confirmed") or PREVIEW]
HAS_PHOTO = os.path.exists(os.path.join(OUT, CV["photo"]))
by_doi = {p["doi"].lower(): p for p in pilot if p.get("doi")}
NT = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
by_title = {NT(p.get("title_apa", p["title"])): p for p in pilot if not p.get("doi")}
def find_pp(e):
    if e.get("doi"): return by_doi.get(e["doi"].lower())
    return next((v for k, v in by_title.items() if k and k in NT(e["text"])), None)
OA_LABEL = {"oa": ("Open access", "Free to read on the publisher's website"),
            "green": ("Free copy available", "A free version is available, e.g. in a repository; the publisher's version needs a subscription")}
def badge(code):
    if code not in OA_LABEL: return ""
    t, tip = OA_LABEL[code]
    return f' <span class="oa oa-{code}" title="{E(tip)}">{t}</span>'

TODAY = datetime.date.today().isoformat()
E = html.escape
CHAPTER = {"Book chapter", "Book"}
ME = re.compile(r"Jaeger,\s?S\.\s?R\.|Jaeger,\s?S\.(?=\s?[,&(])|Sara\s?R\.\s?Jaeger")
def bold(escaped): return ME.sub(lambda m: f"<b>{m.group(0)}</b>", escaped)

PERSON = {
    "@type": "Person", "@id": BASE + "/#sara-r-jaeger", "name": "Sara R. Jaeger",
    "givenName": "Sara", "familyName": "Jaeger", "jobTitle": "Professor of Food Consumer Science",
    "affiliation": {"@type": "Organization", "name": "Department of Food Science, Aarhus University",
                    "url": "https://food.au.dk/"},
    "knowsAbout": ["sensory and consumer science", "food consumer behaviour", "check-all-that-apply (CATA) questions",
                   "rate-all-that-apply (RATA)", "emoji and emotion measurement", "food neophobia",
                   "plant-based foods", "best-worst scaling", "situational appropriateness", "consumer research methods"],
    "url": BASE + "/",
    "identifier": [{"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0002-4960-5233"},
                   {"@type": "PropertyValue", "propertyID": "Scopus Author ID", "value": "7005928897"}],
    "sameAs": ["https://orcid.org/0000-0002-4960-5233",
               "https://scholar.google.com/citations?user=ZHHspIgAAAAJ",
               "https://www.scopus.com/authid/detail.uri?authorId=7005928897",
               "https://pure.au.dk/portal/en/persons/sara.jaeger@food.au.dk/",
               "https://www.sciencedirect.com/author/7005928897/sara-r-jaeger",
               "https://www.researchgate.net/profile/Sara-Jaeger",
               "https://www.linkedin.com/in/sara-r-jaeger-57a3554/"],
    "award": "Listed among the world's top 2% scientists, Stanford University–Elsevier science-wide author database of standardised citation indicators, 2020–2026",
}
if HAS_PHOTO: PERSON["image"] = BASE + "/" + CV["photo"]
PERSON["email"] = "mailto:" + CV["email"]
ORCID = "https://orcid.org/0000-0002-4960-5233"
SCHOLAR = "https://scholar.google.com/citations?user=ZHHspIgAAAAJ"
TOP2 = "https://doi.org/10.17632/btchxktzyw.9"

CSS = """
:root{--ink:#1d2433;--muted:#5b6478;--line:#e3e6ec;--accent:#1f5f8b;--bg:#fbfbf8}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,'Iowan Old Style','Times New Roman',serif}
a{color:var(--accent)}a:hover{text-decoration-thickness:2px}
header.site{border-bottom:1px solid var(--line);background:#fff}
header.site .in,main,footer .in{max-width:780px;margin:0 auto;padding:0 22px}
header.site .in{display:flex;justify-content:space-between;align-items:baseline;gap:16px;flex-wrap:wrap;padding-top:18px;padding-bottom:14px}
.brand{font-weight:bold;text-decoration:none;color:var(--ink);font-size:19px}
nav a{margin-left:18px;font:15px/1.4 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;text-decoration:none}
main{padding-top:34px;padding-bottom:50px}
h1{font-size:30px;line-height:1.25;margin:0 0 12px}h2{font-size:21px;margin:38px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}
h3{font:600 15px/1.4 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin:26px 0 6px}
.meta,.small,figcaption,.kw,footer{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
.meta{color:var(--muted);font-size:15px;margin:0 0 22px}
.summary{font-size:18px}
.kw{display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:8px 0 0;list-style:none}
.kw li{font-size:13px;background:#eef2f6;border-radius:999px;padding:3px 10px}
.btn{display:inline-block;margin-top:18px;padding:9px 16px;border:1px solid var(--accent);border-radius:6px;text-decoration:none;font:15px/1.3 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
.cite{background:#fff;border:1px solid var(--line);border-radius:6px;padding:12px 14px;font-size:15px}
ol.pubs{padding-left:3.2em}ol.pubs li{margin:0 0 10px}
.feat{list-style:none;padding:0}.feat li{margin:0 0 14px}.feat .small{color:var(--muted);font-size:14px}
.profiles,.honour{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px}.honour{background:#fff;border-left:3px solid var(--accent);padding:8px 12px}
details{border-bottom:1px solid var(--line);padding:6px 0}summary{cursor:pointer;font-size:18px;padding:4px 0}.count{color:var(--muted);font-size:15px}details[open] summary{margin-bottom:8px}
.oa{display:inline-block;font:600 12px/1.6 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;border-radius:4px;padding:0 7px;margin-left:6px;vertical-align:1px;white-space:nowrap}.oa-oa{background:#e3f3e6;color:#1d6b32}.oa-green{background:#eef1e0;color:#5a6420}
.note{color:var(--muted);font-size:14px}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:14px;padding:18px 0 30px}
.intro{display:flex;gap:28px;align-items:flex-start}.intro .txt{flex:1;min-width:0}
.portrait{width:190px;height:240px;object-fit:cover;object-position:50% 15%;border-radius:6px;flex:none;border:1px solid var(--line);background:#eef2f6}
.portrait-ph{display:flex;align-items:center;justify-content:center;text-align:center;color:var(--muted);font:14px/1.4 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;padding:12px}
@media(max-width:620px){.intro{flex-direction:column-reverse;gap:14px}.portrait{width:150px;height:180px}}
.cv{list-style:none;padding:0;margin:0}.cv li{display:grid;grid-template-columns:110px 1fr;gap:4px 18px;padding:9px 0;border-bottom:1px solid var(--line)}
.cv .when{font:15px/1.6 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:var(--muted)}.cv .where{display:block;color:var(--muted);font-size:15px}
@media(max-width:520px){.cv li{grid-template-columns:1fr}}
.stats{display:flex;flex-wrap:wrap;gap:12px;padding:0;list-style:none;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
.stats li{background:#fff;border:1px solid var(--line);border-radius:6px;padding:10px 16px;font-size:14px;color:var(--muted)}.stats b{display:block;font-size:24px;color:var(--ink)}
.tbc{background:#fff6d6;outline:1px dashed #d9b43a}
"""

def page(title, desc, path, body, jsonld, extra_head=""):
    url = BASE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<link rel="stylesheet" href="{'../' if path.startswith('/papers/') else ''}style.css">
{extra_head}<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<header class="site"><div class="in"><a class="brand" href="{'../' if path.startswith('/papers/') else ''}index.html">Sara R. Jaeger</a>
<nav><a href="{'../' if path.startswith('/papers/') else ''}index.html">About</a><a href="{'../' if path.startswith('/papers/') else ''}cv.html">CV</a><a href="{'../' if path.startswith('/papers/') else ''}publications.html">Publications</a></nav></div></header>
<main>
{body}
</main>
<footer><div class="in">Sara R. Jaeger · Professor of Food Consumer Science, Department of Food Science, Aarhus University, Denmark.<br><a href="{ORCID}">ORCID</a> · <a href="{SCHOLAR}">Google Scholar</a> · <a href="https://www.scopus.com/authid/detail.uri?authorId=7005928897">Scopus</a> · <a href="https://pure.au.dk/portal/en/persons/sara.jaeger@food.au.dk/">Aarhus University</a><br>Paper summaries on this site were drafted with AI assistance from the published abstracts; the published articles are linked via their DOIs.</div></footer>
</body>
</html>
"""

def apa_authors(names):
    def short(n):
        parts = n.split(); last = parts[-1]
        ini = " ".join(p[0] + "." for p in parts[:-1])
        return f"{last}, {ini}"
    s = [short(n) for n in names]
    return s[0] if len(s) == 1 else ", ".join(s[:-1]) + ", & " + s[-1]

# ---- paper pages
for p in pilot:
    path = f"/papers/{p['slug']}.html"
    fp, _, lp = p["pages"].partition("-")
    heads = [f'<meta name="citation_title" content="{E(p["title"])}">']
    heads += [f'<meta name="citation_author" content="{E(a)}">' for a in p["authors"]]
    heads += [f'<meta name="citation_publication_date" content="{E(p["date"])}">',
              (f'<meta name="citation_inbook_title" content="{E(p["journal"])}">' if p.get("doctype") in CHAPTER else f'<meta name="citation_journal_title" content="{E(p["journal"])}">')]
    if p.get("volume"): heads.append(f'<meta name="citation_volume" content="{E(p["volume"])}">')
    if p.get("issue"): heads.append(f'<meta name="citation_issue" content="{E(p["issue"])}">')
    heads.append(f'<meta name="citation_firstpage" content="{E(fp)}">')
    if lp: heads.append(f'<meta name="citation_lastpage" content="{E(lp)}">')
    if p.get("doi"): heads += [f'<meta name="citation_doi" content="{E(p["doi"])}">', f'<meta name="dc.identifier" content="doi:{E(p["doi"])}">']
    heads.append(f'<meta name="citation_keywords" content="{E("; ".join(p["keywords"]))}">')
    authors_ld = [PERSON if a == "Sara R. Jaeger" else {"@type": "Person", "name": a} for a in p["authors"]]
    ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "@id": BASE + path,
          "headline": p["title"][:110], "name": p["title"], "author": authors_ld,
          "datePublished": p["date"].replace("/", "-"), "description": p["summary"],
          "keywords": p["keywords"], "url": BASE + path,
          "isPartOf": ({"@type": "Book", "name": p["journal"]} if p.get("doctype") in CHAPTER else
                       {"@type": "PublicationVolume", "volumeNumber": p["volume"], "isPartOf": {"@type": "Periodical", "name": p["journal"]}} if p.get("volume") else
                       {"@type": "Periodical", "name": p["journal"]}),
          "pagination": p["pages"], "inLanguage": "en", "isAccessibleForFree": p.get("oa") == "oa"}
    vol = f"<i>{E(p['volume'])}</i>" + (f"({E(p['issue'])})" if p.get("issue") else "") if p.get("volume") else ""
    pg = E(p["pages"].replace("-", "–")) if "-" in p["pages"] else ("Article " + E(p["pages"]) if p["pages"] else "")
    au = bold(E(p.get("authors_apa") or apa_authors(p["authors"])))
    ta = E(p.get("title_apa", p["title"])); ta = ta if ta[-1:] in "?!" else ta + "."
    if p.get("doi"):
        ld["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]}; ld["sameAs"] = "https://doi.org/" + p["doi"]
    doi_a = f'<a href="https://doi.org/{E(p["doi"])}">https://doi.org/{E(p["doi"])}</a>' if p.get("doi") else ""
    if p.get("doctype") == "Book":
        cite = f"{au} (Eds.). ({p['year']}). <i>{ta[:-1] if ta.endswith('.') else ta}</i>. {doi_a}"
    elif p.get("doctype") in CHAPTER:
        cite = f"{au} ({p['year']}). {ta} In <i>{E(p['journal'])}</i>" + (f" (pp. {pg})" if pg else "") + f". {doi_a}"
    else:
        cite = f"{au} ({p['year']}). {ta} <i>{E(p['journal'])}</i>" + "".join(f", {v}" for v in (vol, pg) if v) + f". {doi_a}"
    disclose = ("Summary drafted with AI assistance from the published abstract and checked by Sara R. Jaeger."
                if p.get("reviewed") else
                "Draft summary generated with AI assistance from the published abstract; not yet checked by the author.")
    doi_meta = f' · DOI <a href="https://doi.org/{E(p["doi"])}">{E(p["doi"])}</a>' if p.get("doi") else ""
    btn = f'<a class="btn" href="https://doi.org/{E(p["doi"])}">Read the published article →</a>' if p.get("doi") else ""
    cite = cite.rstrip(". ") + "." if not p.get("doi") else cite
    kws = "".join(f"<li>{E(k)}</li>" for k in p["keywords"])
    body = f"""<article>
<h1>{E(p['title'])}</h1>
<p class="meta">{bold(E(', '.join(p['authors'])))}<br><i>{E(p['journal'])}</i> · {E(p['year'])}{doi_meta}{badge(p.get('oa',''))}</p>
<h3>Summary</h3>
<p class="summary">{E(p['summary'])}</p>
<p class="note">{disclose}</p>
<h3>Keywords</h3>
<ul class="kw">{kws}</ul>
{btn}
<h3>How to cite (APA 7th edition)</h3>
<p class="cite">{cite}</p>
</article>"""
    open(OUT + path, "w").write(page(f"{p['title']} – Sara R. Jaeger", p["summary"][:300], path, body, ld, "\n".join(heads) + "\n"))

# ---- publications list
groups = []
for e in entries:
    g = "Journal articles" if re.fullmatch(r"\d{4}(-\d{4})?", e["sec"]) else e["sec"]
    sub = e["sec"] if g == "Journal articles" else None
    if not groups or groups[-1][0] != g: groups.append((g, []))
    groups[-1][1].append((sub, e))
pub_html = ['<h1>Publications</h1><p class="meta">Peer-reviewed journal articles, books and book chapters. Each title links to the published version via its DOI; papers with a summary page are marked “Summary”.</p>']
for g, items in groups:
    pub_html.append(f"<h2>{E(g)}</h2>")
    cur = object(); n = 0; open_ol = False
    for sub, e in items:
        if sub != cur:
            if open_ol: pub_html.append("</ol>")
            if sub: pub_html.append(f"<h3>{E(sub)}</h3>")
            pub_html.append(f'<ol class="pubs" start="{n+1}">'); open_ol = True; cur = sub
        n += 1
        t = bold(E(e["text"]))
        if e["doi"]:
            t += f' <a href="https://doi.org/{E(e["doi"])}">https://doi.org/{E(e["doi"])}</a>'
            t += badge(e.get("oa", ""))
        pp = find_pp(e)
        if pp: t += f' · <a href="papers/{pp["slug"]}.html"><b>Summary</b></a>'
        pub_html.append(f"<li>{t}</li>")
    pub_html.append("</ol>")
ld_list = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Publications of Sara R. Jaeger",
           "url": BASE + "/publications.html", "about": {"@id": PERSON["@id"]},
           "hasPart": [{"@type": "ScholarlyArticle", "name": re.sub(r"^.*?\(\d{4}[a-z]?\)\.\s*", "", e["text"])[:200],
                        "sameAs": "https://doi.org/" + e["doi"]} for e in entries if e["doi"]]}
open(OUT + "/publications.html", "w").write(page("Publications – Sara R. Jaeger",
    "Complete list of peer-reviewed publications by Sara R. Jaeger in sensory and consumer science, with DOI links.",
    "/publications.html", "\n".join(pub_html), ld_list))

# ---- home
import importlib.util
spec=importlib.util.spec_from_file_location("th",os.path.join(HERE,"themes.py"))
TH=[l for l in open(os.path.join(HERE,"themes.py")).read().split("T=[",1)[1].split("]\nres=")[0].strip().splitlines() if l.strip().startswith("(")]
THEMES=[eval(l.rstrip(",")) for l in TH]
def title_of(t):
    m=re.search(r"\(\d{4}[a-z]?\)\.\s*(.+)",t); return m.group(1) if m else t
def auth_year(t):
    m=re.search(r"^(.*?\(\d{4}[a-z]?\))",t); return m.group(1) if m else ""
def tbc(i): return "" if i.get("confirmed") else ' class="tbc" title="Draft – not yet confirmed"'
BIO = "\n".join(f"<p{tbc(b)}>{E(b['text'])}</p>" for b in shown(CV["bio"]))
if not any(b["confirmed"] for b in CV["bio"][1:]) and not PREVIEW:
    BIO += "\n<p>Before joining Aarhus University in 2024, she worked for many years at The New Zealand Institute for Plant and Food Research.</p>"
PHOTO = (f'<img class="portrait" src="{E(CV["photo"])}" alt="{E(CV["photo_alt"])}">' if HAS_PHOTO else
         '<div class="portrait portrait-ph">Photo to come</div>' if PREVIEW else "")
home = [f"""<h1>Sara R. Jaeger</h1>
<p class="meta">Professor of Food Consumer Science · Department of Food Science, Aarhus University, Denmark</p>
<div class="intro"><div class="txt">{BIO}
<p class="profiles"><a href="cv.html"><b>CV</b></a> · Contact: <a href="mailto:{E(CV['email'])}">{E(CV['email'])}</a></p></div>{PHOTO}</div>
<p class="profiles"><b>Researcher identifiers and profiles:</b> <a href="{ORCID}">ORCID 0000-0002-4960-5233</a> · <a href="https://www.scopus.com/authid/detail.uri?authorId=7005928897">Scopus Author ID 7005928897</a> · <a href="https://www.sciencedirect.com/author/7005928897/sara-r-jaeger">Elsevier ScienceDirect author page</a> · <a href="{SCHOLAR}">Google Scholar</a> · <a href="https://pure.au.dk/portal/en/persons/sara.jaeger@food.au.dk/">Aarhus University (Pure)</a> · <a href="https://www.researchgate.net/profile/Sara-Jaeger">ResearchGate</a> · <a href="https://www.linkedin.com/in/sara-r-jaeger-57a3554/">LinkedIn</a></p>
<p class="honour">Listed among the <a href="{TOP2}">world's top 2% scientists</a> in the Stanford University–Elsevier science-wide author database of standardised citation indicators, in every edition from the first in 2020 to the 2026 update.</p>
<p><a href="publications.html"><b>Full list of publications, listed by year</b></a> (journal articles, books and book chapters, with DOI links). Below, the same publications are grouped by topic. Papers marked <b>Summary</b> have their own page with a short AI-assisted summary and keywords. <span class="oa oa-oa">Open access</span> means free to read on the publisher's website; <span class="oa oa-green">Free copy available</span> means a free version exists elsewhere, for example in a university repository.</p>"""]
for grp,label in (("T","Consumers and foods"),("M","Research methods")):
    home.append(f"<h2>{label}</h2>")
    for g,name,rx in THEMES:
        if g!=grp: continue
        items=[e for e in entries if re.search(rx,title_of(e["text"]).lower())]
        home.append(f"<details><summary>{E(name)} <span class='count'>({len(items)})</span></summary><ul class='feat'>")
        for e in items:
            pp=find_pp(e)
            href=f"papers/{pp['slug']}.html" if pp else (f"https://doi.org/{e['doi']}" if e["doi"] else None)
            t=E(title_of(e["text"]))
            link=f"<a href='{E(href)}'>{t}</a>" if href else t
            tag=" · <b>Summary</b>" if pp else ""
            home.append(f"<li>{link}{badge(e.get('oa',''))}<br><span class='small'>{bold(E(auth_year(e['text'])))}{tag}</span></li>")
        home.append("</ul></details>")
ld_home = {"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE + "/", "mainEntity": PERSON}
open(OUT + "/index.html", "w").write(page("Sara R. Jaeger – Sensory and consumer science research",
    "Research by Sara R. Jaeger, Professor of Food Consumer Science at Aarhus University: consumer research methods (CATA, RATA, emoji, emotions), food neophobia, plant-based and sustainable foods.",
    "/", "\n".join(home), ld_home))

# ---- CV
n_j = sum(1 for e in entries if re.fullmatch(r"\d{4}(-\d{4})?", e["sec"]))
n_c = sum(1 for e in entries if e["sec"].startswith("Book chapters")); n_b = sum(1 for e in entries if e["sec"] == "Books")
years = [int(m) for e in entries for m in re.findall(r"\((\d{4})[a-z]?\)", e["text"])[:1]]
cv = [f"""<h1>Curriculum vitae</h1>
<p class="meta">Sara R. Jaeger · Professor of Food Consumer Science · Department of Food Science, Aarhus University, Denmark · <a href="mailto:{E(CV['email'])}">{E(CV['email'])}</a></p>"""]
for sec in CV["sections"]:
    items = shown(sec["items"])
    if not items: continue
    cv.append(f"<h2>{E(sec['title'])}</h2><ul class='cv'>")
    for i in items:
        what = f"<a href='{E(i['link'])}'>{E(i['what'])}</a>" if i.get("link") else E(i["what"])
        where = f"<span class='where'>{E(i['where'])}</span>" if i.get("where") else ""
        cv.append(f"<li{tbc(i)}><span class='when'>{E(i['when'])}</span><span>{what}{where}</span></li>")
    cv.append("</ul>")
cv.append(f"""<h2>Publications at a glance</h2>
<ul class="stats"><li><b>{n_j}</b>journal articles</li><li><b>{n_c}</b>book chapters and refereed proceedings</li><li><b>{n_b}</b>edited book</li><li><b>{min(years)}–{max(years)}</b>years published</li></ul>
<p><a href="publications.html">Full publication list</a> · <a href="{ORCID}">ORCID</a> · <a href="{SCHOLAR}">Google Scholar</a> · <a href="https://www.scopus.com/authid/detail.uri?authorId=7005928897">Scopus</a></p>""")
ld_cv = {"@context": "https://schema.org", "@type": "ProfilePage", "url": BASE + "/cv.html", "mainEntity": PERSON}
open(OUT + "/cv.html", "w").write(page("CV – Sara R. Jaeger",
    "Curriculum vitae of Sara R. Jaeger, Professor of Food Consumer Science at Aarhus University: positions, education, editorial work and recognition.",
    "/cv.html", "\n".join(cv), ld_cv))

open(OUT + "/style.css", "w").write(CSS)
urls = ["/", "/cv.html", "/publications.html"] + [f"/papers/{p['slug']}.html" for p in pilot]
open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
llms = [f"# Sara R. Jaeger – publications\n\n> Sensory and consumer science research by Sara R. Jaeger, Professor of Food Consumer Science, Department of Food Science, Aarhus University. Each paper page gives a short summary, keywords and the DOI of the published article.\n\n- [Full publication list]({BASE}/publications.html)\n\n## Papers with summaries\n"]
llms += [f"- [{p['title']}]({BASE}/papers/{p['slug']}.html): {p['journal']} ({p['year']})" + (f", doi:{p['doi']}" if p.get("doi") else "") + "\n" for p in pilot]
open(OUT + "/llms.txt", "w").write("".join(llms))
open(OUT + "/.nojekyll", "w").write("")
print("built", len(os.listdir(OUT + "/papers")), "paper pages;", len(entries), "list entries")
