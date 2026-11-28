import json

d = json.load(open(r"C:\Users\ckesh\AppData\Roaming\StarUML\__backup.mdj"))

def inspect(obj, depth=0):
    indent = "  " * depth
    if isinstance(obj, dict):
        t = obj.get("_type", "")
        n = obj.get("name", "")
        if "Diagram" in t:
            views = obj.get("ownedViews", [])
            print(f"{indent}DIAGRAM: {t} -> {n}, views={len(views)}")
            for v in views[:5]:
                print(f"{indent}   view: {v.get('_type')} left={v.get('left')} top={v.get('top')} model={v.get('model')}")
        for k, v in obj.items():
            if k in ["ownedElements", "regions", "participants"]:
                inspect(v, depth+1)
    elif isinstance(obj, list):
        for item in obj:
            inspect(item, depth)

inspect(d)
