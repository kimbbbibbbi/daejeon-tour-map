# index.src.html에 Leaflet CSS와 데이터를 넣어 한 파일로 합친다.
# dist/index.html: Claude 공유 링크용(문서 머리는 게시할 때 붙음)
# index.html: GitHub Pages용 완전한 HTML 문서
import os, json, re, unicodedata
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(here, f), encoding="utf-8").read()

# photos/<테마>/<id>.jpg · <id>-2.png 처럼 실제로 있는 사진만 {"photos/heritage/h01": "photos/heritage/h01.jpg"} 로 모은다
def photos():
    found = {}
    root = os.path.join(here, "photos")
    for theme in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        d = os.path.join(root, theme)
        if not os.path.isdir(d): continue
        for f in sorted(os.listdir(d)):
            f = unicodedata.normalize("NFC", f)
            m = re.fullmatch(r"([a-z]\d+(?:-\d+)?)\.(jpe?g|png|webp)", f, re.I)
            if m: found.setdefault(f"photos/{theme}/{m.group(1)}", f"photos/{theme}/{f}")
    return found
body = (rd("index.src.html")
        .replace("/*LEAFLET_CSS*/", rd("leaflet.css"))
        .replace("/*CLUSTER_CSS*/", rd("mc_MarkerCluster.css"))
        .replace("/*MAPLIBRE_CSS*/", rd("maplibre-gl.css"))
        .replace("/*DATA*/", rd("data.js"))
        .replace("/*DISTRICTS*/", rd("districts.json"))
        .replace("/*RIVERS*/", rd("rivers.json"))
        .replace("/*PHOTOS*/", json.dumps(photos(), ensure_ascii=False)))
os.makedirs(os.path.join(here, "dist"), exist_ok=True)
open(os.path.join(here, "dist", "index.html"), "w", encoding="utf-8").write(body)
page = ('<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<title>대전관광여지도 | 대전 관광명소 지도 · 여행 코스</title>\n'
        '<meta name="description" content="대전관광여지도는 문화유산 · 건축 · 자연 · 과학 · 야경 명소를 지도에서 찾고, 권역별 · 테마별 여행 코스를 확인하는 대전 관광 지도입니다.">\n'
        '<meta name="keywords" content="대전관광여지도, 대전 관광, 대전 여행, 대전 관광지도, 대전 여행 코스, 대전 문화유산">\n'
        '<meta name="google-site-verification" content="HjJ8MB4ds7kwlKv0p20ZgKTM-zU8rSWFuuobhrJ_YCQ">\n'
        '<meta name="naver-site-verification" content="e214276aafb942ac0c0209e86a03321817405f56">\n'
        '<link rel="canonical" href="https://kimbbbibbbi.github.io/daejeon-tour-map/">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:locale" content="ko_KR">\n'
        '<meta property="og:site_name" content="대전관광여지도">\n'
        '<meta property="og:title" content="대전관광여지도">\n'
        '<meta property="og:description" content="대전의 문화유산 · 건축 · 자연 · 과학 · 야경 명소와 여행 코스를 지도에서 한눈에.">\n'
        '<meta property="og:url" content="https://kimbbbibbbi.github.io/daejeon-tour-map/">\n'
        '<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
        '</head>\n<body>\n' + body + '\n</body>\n</html>\n')
open(os.path.join(here, "index.html"), "w", encoding="utf-8").write(page)
print("dist/index.html, index.html", len(page.encode()), "bytes")
