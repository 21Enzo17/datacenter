"""Arma datacenter.html: toma template.html y le inyecta el contenido del portfolio
(resumes/general/general.json, que sale del CV Maestro). Solo español."""
import json
from pathlib import Path

HERE = Path(__file__).parent
SRC = Path("/home/emeneghini/Documentos/Skills/career-assistant/resumes/general/general.json")
d = json.loads(SRC.read_text())


def make(lang):
    def es(v):
        return v.get(lang, v.get("es")) if isinstance(v, dict) else v
    def name(t):
        parts = t.split("|")
        return parts[1] if lang == "en" and len(parts) > 1 else parts[0]
    return {
        "headline": es(d["headline"]),
        "profile": es(d["profile"]),
        "exp": {e["master"]: {"company": es(e["company"]), "title": es(e["title"]), "period": es(e["period"]), "location": es(e["location"]),
                              "bullets": [es(b) for b in e["bullets"]], "tech": [name(es(t)) for t in e["tech"]]} for e in d["experience"]},
        "projects": [{"name": es(p["name"]), "description": es(p["description"]), "tech": [name(es(t)) for t in p["technologies"]],
                      "github": p.get("githubUrl") or "", "demo": p.get("demoUrl") or "", "download": p.get("downloadUrl") or "", "category": p.get("category", "")} for p in d["projects"]],
        "education": [{"degree": es(x["degree"]), "institution": es(x["institution"]), "period": es(x.get("cv_period") or x["period"]),
                       "gpa": es(x.get("gpa", "")), "description": es(x.get("description", ""))} for x in d["education"]],
        "courses": [{"degree": es(x["degree"]), "institution": es(x["institution"]), "period": es(x.get("period", "")),
                     "description": es(x.get("description", "")), "url": x.get("certificateUrl", "")} for x in d["courses"]],
        "skills": [{"title": es(cat["title"]), "items": [name(es(i[0])) for i in cat["items"]]} for cat in d["portfolio_skills"].values()],
    }

data = {"es": make("es"), "en": make("en")}

blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
import base64
isp = "data:image/jpeg;base64," + base64.b64encode((HERE / "isp-tv.jpg").read_bytes()).decode()
page = (HERE / "template.html").read_text().replace("/*DATA*/", blob).replace("/*ISPIMG*/", isp).replace("/*MEIMG*/", "data:image/webp;base64," + base64.b64encode((HERE / "me.webp").read_bytes()).decode())
(HERE / "datacenter.html").write_text(page)
print("ok", len(page) // 1024, "KB ·", sum(len(c["items"]) for c in data["es"]["skills"]), "herramientas ·", len(data["es"]["projects"]), "proyectos · ES/EN")

# versión para el sitio propio (datacenter.enzo-meneghini.com): documento completo con metadatos
head = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Enzo Meneghini, especialista en redes e infraestructura IT. Portfolio en 3D: un recorrido por un datacenter con su experiencia, proyectos y formación.">
<link rel="canonical" href="https://datacenter.enzo-meneghini.com/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://datacenter.enzo-meneghini.com/">
<meta property="og:title" content="Datacenter de Enzo Meneghini">
<meta property="og:description" content="Recorrido 3D por un datacenter con la experiencia, los proyectos y la formación de Enzo Meneghini.">
<meta property="og:image" content="https://www.enzo-meneghini.com/assets/og-image.png">
<meta name="theme-color" content="#050a14">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
"""
(HERE / "deploy").mkdir(exist_ok=True)
(HERE / "deploy" / "index.html").write_text(head + page.replace("<canvas id=", "</head>\n<body>\n<canvas id=", 1) + "\n</body>\n</html>\n")
print("deploy/index.html listo")
