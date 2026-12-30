import sys
from pathlib import Path
try:
    import pymupdf as fitz
except ImportError:
    import fitz

def validate(path, count):
    doc=fitz.open(path)
    assert len(doc)==count, (path,len(doc),count)
    errors=[]
    for i,page in enumerate(doc,1):
        assert abs(page.rect.width-960)<1 and abs(page.rect.height-540)<1,(path,i,page.rect)
        words=page.get_text("words")
        if len(words)<8: errors.append((i,"too little text",len(words)))
        for x0,y0,x1,y1,*rest in words:
            if x0<15 or y0<15 or x1>945 or y1>532:
                errors.append((i,"outside safe page area",rest[0],(x0,y0,x1,y1)))
        # Word-box intersections across distinct text blocks flag accidental collisions.
        for n,w in enumerate(words):
            for v in words[n+1:]:
                if w[5]==v[5]: continue
                inter=fitz.Rect(w[:4]) & fitz.Rect(v[:4])
                if inter.get_area()>min(fitz.Rect(w[:4]).get_area(),fitz.Rect(v[:4]).get_area())*.35:
                    errors.append((i,"overlapping words",w[4],v[4]))
    assert not errors,(path,errors[:60])
    log=Path(path).with_suffix('.log')
    if log.exists():
        assert 'Overfull \\hbox' not in log.read_text(errors='replace'), f"{log}: horizontal overfull box"
    print(f"{path}: {count} pages, 960x540bp, safe text bounds and word collision checks pass")
for path,count in zip(sys.argv[1::2],sys.argv[2::2]):
    validate(path,int(count))
