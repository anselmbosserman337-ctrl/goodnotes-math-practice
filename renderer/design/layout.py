"""Lay out the existing workbook while retaining its question keys and review script."""
import re
import shutil
from pathlib import Path


def apply_design(html, root):
    assets = Path(__file__).parent
    out = root / 'assets' / 'workbook'
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(assets / 'surface.webp', out / 'surface.webp')
    start = html.index('<header>')
    end = html.index('<span class="sr-only" id="review-feedback"')
    old_header = html[start:end]
    def part(pattern):
        return re.search(pattern, old_header, re.S).group(1)
    toolbar = part(r'(<div class="toolbar">.*?</div>)')
    toc = part(r'(<nav class="toc".*?</nav>)')
    additions = part(r'(<a [^>]*id="new-jump".*?</a>)')
    source = re.search(r'<footer>.*?<a href="([^"]+)"', html, re.S).group(1)
    meta = part(r'<p class="meta">(.*?)</p>')
    date, pages, exercises, proofs = re.search(r'([\d-]+).*?全部 (\d+) 页.*?（(\d+) 组例题练习 · (\d+) 组证明',meta).groups()
    review = part(r'(<p class="review-link">.*?</p>)')
    if '<a ' not in review:
        review = ''
    chapters = toc.count('<a ')
    header = f'''
    <a class="skip" href="#practice">跳到练习区</a>
    <div class="mast"><div class="wrap mast-inner">
      <a class="brand" href="#top"><i aria-hidden="true">∫</i>手写题库</a>
      <nav aria-label="笔记来源"><a class="original" href="{source}" rel="noopener" target="_blank">原笔记 ↗</a></nav>
    </div></div>
    <header class="cover"><div class="wrap cover-inner">
      <div class="cover-text"><p class="edition">GOODNOTES <span>/</span> 数学笔记</p>
      <h1>工科数学分析</h1><p class="description">例题与定理证明</p>
      <div class="cover-actions"><a class="primary" href="#practice">开始复习 <b aria-hidden="true">↓</b></a>{additions}</div></div>
      <figure class="surface"><img src="assets/workbook/surface.webp" width="945" height="450" alt="正弦与余弦乘积形成的曲面，橙线表示曲面的前缘截线。"><span aria-hidden="true">z = sin x · cos y</span></figure>
      <div class="facts"><span><strong>{exercises}</strong> 组例题</span><span><strong>{proofs}</strong> 组证明</span><span><strong>{pages}</strong> 页笔记</span><time datetime="{date}">整理于 {date.replace('-','.')}</time></div>
    </div></header>
    <div class="wrap workspace" id="practice">
      <aside class="directory"><details id="chapter-menu"><summary>章节目录 <small>{chapters}</small></summary>{toc}</details></aside>
      <div class="reading"><div class="desk-title"><h2>练习区</h2></div>{toolbar}
    '''
    html = html[:start] + header + html[end:]
    html = html.replace('<footer>', '</div></div><footer class="wrap">' + review, 1)
    html = html.replace('搜索题干、公式名称、题号或笔记页码', '搜索题目、公式或题号')
    for notice in (
        "证明按原笔记思路整理并补齐步骤；可展开原页核对。",
        "证明按原笔记思路整理，补齐了省略步骤；原手写证明见下方笔记截图。",
    ):
        html = html.replace(f'<aside class="note">{notice}</aside>', "")
        html = html.replace(f' {notice}">', '">')
    # Older workbook archives still contain the original print listener.
    html = html.replace("document.getElementById('print').addEventListener('click',()=>window.print());", "")
    body_js = (assets / 'layout.js').read_text(encoding='utf-8')
    html = html.replace('</body>', '<script>' + body_js + '</script></body>', 1)
    css = (assets / 'layout.css').read_text(encoding='utf-8')
    return html.replace('</style>', '\n' + css + '\n</style>', 1)
