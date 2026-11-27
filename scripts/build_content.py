"""Generate slide images, data/slides.json and chapter pages from the lecture PPTX + PDF render."""
import json, re, subprocess, sys, os
from pptx import Presentation
from PIL import Image, ImageDraw

PPTX, PDF = sys.argv[1], sys.argv[2]
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AUTHOR = "Zeyam Hussain"

def clean(t):
    t = re.sub(r"Dr\.?\s+B\w+\s+J\w+", AUTHOR, t)   # original lecturer name -> author
    t = re.sub(r"\b\w+\.\w+@nu\.edu\S*", "", t)          # old footer e-mail
    t = t.replace("Liner Regression", "Linear Regression")
    return re.sub(r"[ \t​\x0b]+", " ", t).strip()

prs = Presentation(PPTX)
slides = []
def walk(shapes, acc):
    for sh in shapes:
        if sh.shape_type == 6: walk(sh.shapes, acc); continue
        if getattr(sh, "has_table", False) and sh.has_table:
            acc.append(("table", [[clean(c.text) for c in r.cells] for r in sh.table.rows]))
        elif sh.has_text_frame and sh.text_frame.text.strip():
            ph = sh.is_placeholder and sh.placeholder_format.type is not None
            acc.append(("text", [clean(p.text) for p in sh.text_frame.paragraphs if p.text.strip()]))
for i, s in enumerate(prs.slides, 1):
    acc = []; walk(s.shapes, acc)
    title = ""
    for sh in s.shapes:
        if sh.is_placeholder and sh.has_text_frame and "Linear Regression" in sh.text_frame.text or \
           (sh.is_placeholder and sh.has_text_frame and re.search(r"Gradient|Regression|Summary|Optimization|Neural|Stochastic|Batch|Mini|Cost|One hot|problem", sh.text_frame.text.split("\n")[0])):
            if len(sh.text_frame.text.split("\n")[0]) < 90:
                title = clean(sh.text_frame.text.split("\n")[0]); break
    slides.append({"n": i, "title": title, "blocks": [{"type": t, "content": c} for t, c in acc]})

# images
subprocess.run(["pdftoppm", "-r", "110", "-png", PDF, "/tmp/lrpage"], check=True)
for s in slides:
    n = s["n"]
    src = f"/tmp/lrpage-{n:03d}.png"
    im = Image.open(src).convert("RGB")
    w, h = im.size
    ImageDraw.Draw(im).rectangle([0, h - 55, 200, h], fill=(0, 0, 0))   # remove old author e-mail from footer
    if n > 1: im.save(f"{OUT}/static/slides/{n:03d}.webp", quality=82, method=6)
    s["image"] = f"slides/{n:03d}.webp"
    s["w"], s["h"] = w, h

chapters = [
 ("introduction", "Introduction to Linear Regression", "What linear regression is, and how it models a continuous target.", 2, 4),
 ("simple-example", "Simple Linear Regression: Study Hours vs GPA", "Slope, intercept and the least-squares line, worked by hand on five students.", 5, 14),
 ("residuals", "Residuals and the Error", "How far does the line 'lie'? Residuals, SSE and what the plots tell us.", 15, 25),
 ("r-squared", "Coefficient of Determination (R²)", "How much of the variation in GPA is explained by study hours.", 26, 29),
 ("multiple-regression", "Multiple Linear Regression", "More features, the general equation, the normal equation and its cost.", 30, 41),
 ("worked-example", "Worked Example: 10 Records, 3 Features", "Solving the normal equation step by step and visualising the fit.", 42, 61),
 ("gradient-descent", "Gradient Descent", "Walking down the error hill: cost function, gradient and learning rate.", 62, 72),
 ("sgd", "Stochastic Gradient Descent", "One record at a time: scaling, epochs, convergence and early stopping.", 73, 88),
 ("batch-gd", "Batch Gradient Descent", "Averaging the gradient over the full dataset and the effect of the learning rate.", 89, 100),
 ("mini-batch", "Mini-batch GD, Optimizers and Beyond", "Mini-batches, summary, Adagrad/RMSProp/Adam and a neural-network regression preview.", 101, 110),
]
json.dump({"author": AUTHOR, "slides": slides}, open(f"{OUT}/data/slides.json", "w"), indent=1, ensure_ascii=False)
for idx, (slug, title, desc, a, b) in enumerate(chapters, 1):
    body = "\n".join("{{< slide %d >}}\n" % n for n in range(a, b + 1))
    fm = f'---\ntitle: "{title}"\ndescription: "{desc}"\nweight: {idx}\nfirst: {a}\nlast: {b}\nauthor: "{AUTHOR}"\n---\n\n'
    open(f"{OUT}/content/chapters/{slug}.md", "w").write(fm + body)
print("ok", len(slides))
