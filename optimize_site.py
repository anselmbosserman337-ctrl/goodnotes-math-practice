"""Optimize the published site while preserving the standalone offline HTML."""
import base64
import hashlib
import json
from pathlib import Path
import re
import sys
from renderer.design.layout import apply_design


def split_question_bodies(html, root):
    """Keep searchable cards in the index and render nearby formulas on demand."""
    articles = list(re.finditer(r'<article\b[^>]*>.*?</article>', html, re.S))
    if not articles:
        raise ValueError('No question cards found')
    out = root / 'assets' / 'questions'
    out.mkdir(parents=True, exist_ok=True)
    pieces = []
    cursor = 0
    # The first questions work immediately, including on a slow connection.
    for start in range(2, len(articles), 8):
        pack = {}
        cards = []
        for article in articles[start:start + 8]:
            card = article.group()
            key = re.search(r'\bid="(q-[\w-]+)"', card).group(1)
            body_start = card.index('<div class="prompt">')
            body_end = card.index('<div class="review-buttons"', body_start)
            pack[key] = card[body_start:body_end]
            cards.append((article, card[:body_start], card[body_end:]))
        script = 'document.currentScript.questions=' + json.dumps(pack, ensure_ascii=False) + ';'
        filename = hashlib.sha256(script.encode()).hexdigest()[:20] + '.js'
        (out / filename).write_text(script, encoding='utf-8')
        slot = (f'<div class="question-body" data-pack="assets/questions/{filename}">'
                '<button type="button" class="load-question">加载题目</button></div>')
        for article, head, buttons in cards:
            pieces.extend((html[cursor:article.start()], head, slot, buttons))
            cursor = article.end()
    pieces.append(html[cursor:])
    loader = (Path(__file__).parent / 'renderer/design/questions.js').read_text(encoding='utf-8')
    return ''.join(pieces).replace('</body>', '<script>' + loader + '</script></body>', 1)


def optimize(root):
    root = Path(root)
    index = root / 'index.html'
    html = index.read_text(encoding='utf-8')
    before = len(html.encode('utf-8'))
    html = apply_design(html, root)
    css_match = re.search(r'<style>(.*?)</style>', html, re.S)
    if not css_match:
        raise RuntimeError('Expected inline stylesheet')
    css = css_match.group(1)
    fonts = {}

    def external_font(match):
        data_url = match.group(1).strip('"\'')
        if not data_url.startswith('data:') or ';base64,' not in data_url:
            return match.group(0)
        mime, encoded = data_url.split(',', 1)
        if not any(t in mime for t in ('font', 'woff')):
            return match.group(0)
        binary = base64.b64decode(encoded, validate=True)
        extension = 'woff2' if 'woff2' in mime else 'woff'
        filename = hashlib.sha256(binary).hexdigest()[:20] + '.' + extension
        fonts[filename] = binary
        return f'url("assets/fonts/{filename}")'

    css = re.sub(r'url\((data:[^)]+)\)', external_font, css)
    css = css.replace('@font-face{', '@font-face{font-display:swap;')
    css += '''
@supports (content-visibility:auto){
 .question{content-visibility:auto;contain-intrinsic-size:auto 420px}
}
@media print{.question{content-visibility:visible;contain-intrinsic-size:none}}
'''
    html = html[:css_match.start(1)] + css + html[css_match.end(1):]
    root.joinpath('assets/fonts').mkdir(parents=True, exist_ok=True)
    for name, binary in fonts.items():
        root.joinpath('assets/fonts', name).write_bytes(binary)
    (root / 'full.html').write_text(html, encoding='utf-8')
    html = split_question_bodies(html, root)
    html = html.replace('<body>', '<body><noscript><a href="full.html">打开完整题库</a></noscript>', 1)
    index.write_text(html, encoding='utf-8')
    print(f'Homepage: {before} -> {len(html.encode("utf-8"))} bytes; {len(fonts)} cacheable local fonts')


if __name__ == '__main__':
    optimize(sys.argv[1] if len(sys.argv) > 1 else '_site')
