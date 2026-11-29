import json, os
_here = os.path.dirname(os.path.abspath(__file__))
_data = json.load(open(os.path.join(_here, "content_ch.json")))
CH = [(ch["title"], [(s["head"], s["text"], s["vis"], s["props"]) for s in ch["scenes"]]) for ch in _data]
