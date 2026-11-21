import json,re,collections
E=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'publications.json')))
def title(t):
    m=re.search(r'\(\d{4}[a-z]?\)\.\s*(.+)',t); return (m.group(1) if m else t)
T=[
("M","CATA and RATA questions", r"check.all|\bcata\b|cata-|\brata\b|rate.all"),
("M","Other sensory profiling by consumers (free comments, temporal methods, ideal profiles)", r"free.?comment|temporal|\btds\b|tcata|projective|napping|sorting|ideal|sensory (product )?characteri|descriptive|profil"),
("M","Emotion measurement: emotion words, CEQ and emoji", r"emoji|emoticon|emotion|essense|valence|arousal|circumplex"),
("M","Text highlighting, open-ended questions and word association", r"text highlight|open.ended|word association|free.?comment|textual"),
("M","Liking, segmentation and preference mapping", r"segment|cluster|preference mapping|hedonic|drivers of liking|beyond liking|multi-response|acceptance and preference|consumer preferences|sample presentation|order effect"),
("M","Choice experiments, auctions and willingness to pay", r"willingness.to.pay|auction|experimental market|choice experiment|conjoint|discrete choice|purchase intention"),
("M","Best–worst scaling, online research and data quality", r"best.worst|maxdiff|\bbws\b|errvarnorm|online|data quality|speeder|attention check|response consistency|errvarnorm|social media"),
("T","Situational appropriateness and consumption context", r"situation|appropriate|context|item-by-use|\bibu\b|scenario|evoked"),
("T","Meals, eating occasions and everyday food choice", r"meal|eating occasion|kaleidoscope|food provisioning|grocery|in-store|purchas|everyday|daily|retailer|smoothie"),
("T","Food neophobia and individual differences", r"neophob|personality|individual difference|private body|uniqueness|variety seeking|involvement|underrepresented|older|children|cross-cultural|countries"),
("T","Food choice motives, health and wellbeing", r"motive|health|wellbeing|well-being|nutrition|salt|sugar|covid|diet|weight|claim"),
("T","Plant-based foods and alternative proteins", r"plant.based|meat|protein|vegan|vegetarian|flexitarian|cheese|yoghurt|yogurt|milk alternative|\begg|insect|salmon|alternative"),
("T","Sustainable food production and food waste", r"sustainab|organic|biodynamic|vertical farm|food waste|discard|environment|biodiversity|controlled atmosphere|agricultur|genetically|\\bgm\\b|novel|technolog|processing|gm risk"),
("T","Fruit and horticultural products", r"apple|kiwifruit|\bpear|fruit|tomato|avocado|berr|vegetable|cultivar|horticult|produce|grape|citrus|lettuce|honey|m[aā]nuka|salad|herb"),
("T","Wine, beer and other beverages", r"wine|beer|beverage|drink|coffee|\btea\b|juice|sauvignon|alcohol|cider"),
("T","Genetics of odour and taste perception", r"genetic|genotype|odou?r|olfact|threshold|ionone|hexen|receptor|mendelian|psychometric|smell|genome"),
("T","Sensory and consumer science as a field: reviews, books and commentaries", r"review|editorial|commentary|reply|future|pangborn|sensory and consumer science|interview|innovation|book|agenda|non-sensory|approaching 100|opinion|perspective|introduction to section"),
]
res=collections.defaultdict(list); un=[]
for e in E:
    t=title(e['text']).lower(); hit=[n for g,n,rx in T if re.search(rx,t)]
    for h in hit: res[h].append(title(e['text']))
    if not hit: un.append(title(e['text'])[:90])
for g,n,_ in T: print(f"{g} {len(res[n]):3d}  {n}")
print('unclassified',len(un)); [print('  -',u) for u in un]
json.dump({n:res[n] for _,n,_ in T},open('/dev/null','w'),ensure_ascii=False)
