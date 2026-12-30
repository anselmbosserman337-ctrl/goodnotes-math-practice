from pathlib import Path
import fitz
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
old = ROOT.parent / "sites-src" / "dist" / "工科数学分析_离线版.pdf"
supp = ROOT / "_site" / "offline-supplement.pdf"
out = ROOT / "_site" / "工科数学分析_离线版.pdf"
font = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
pdfmetrics.registerFont(TTFont("DejaVu", font))
c = canvas.Canvas(str(supp), pagesize=A4)
w, h = A4
c.setFont("DejaVu", 15)
c.drawString(42, h-52, "Goodnotes 数学题库 · 2026-12-30 更新补充")
c.setFont("DejaVu", 10)
c.drawString(42, h-72, "原 PDF 保留至上一版；以下页补入第481页修订与第482–486页核对结果。")
c.drawString(42, h-90, "空白页485–486保留原页截图但不收录为题目。")
c.showPage()
entries = [
    ("第635题 · 第481页 · 经典指数极限", "lim[x→∞] x^(1+x) / ((1+x)^x · x) = (1+1/x)^(-x) → e^(-1)."),
    ("第636题 · 第482–483页 · 闭区间极值与二阶导数判别", "原页题干部分字迹不清，补录可辨识的 Taylor 展开、均值定理与端点导数界估计；原图见对应页。"),
    ("第637题 · 第484页 · 含积分与指数的二阶极限", "分母 (e^x−1)sin x ~ x²；原页给出连续两次求导过程，未写最终数值，保持待核对。"),
]
for title, body in entries:
    c.setFont("DejaVu", 13); c.drawString(42, h-56, title)
    c.setFont("DejaVu", 10)
    y = h-86
    c.drawString(48, y, body)
    c.showPage()
for page in range(481, 487):
    c.setFont("DejaVu", 12); c.drawString(42, h-48, f"Goodnotes 原笔记第 {page} 页")
    img = ROOT.parent / "goodnotes-20261230" / f"page-{page:03d}.png"
    if img.exists(): c.drawImage(str(img), 42, 65, width=w-84, height=h-135, preserveAspectRatio=True, anchor='c')
    c.showPage()
c.save()
base = fitz.open(str(old)); extra = fitz.open(str(supp)); base.insert_pdf(extra); base.save(str(out), garbage=4, deflate=True)
print(f"wrote {out} pages={len(base)}")
