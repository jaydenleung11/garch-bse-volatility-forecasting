import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.oxml.ns import qn
from lxml import etree

prs = Presentation('AP RESEARCH PRESENTATION FINAL.pptx')
NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'

def set_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    txBody = tf._txBody
    for p in txBody.findall(qn('a:p')):
        txBody.remove(p)
    p = etree.SubElement(txBody, '{%s}p' % NS)
    r = etree.SubElement(p, '{%s}r' % NS)
    t = etree.SubElement(r, '{%s}t' % NS)
    t.text = text

conclusion = (
    "To close: volatility clustering is real, statistically significant, and measurable. "
    "It provides genuine but imperfect early-warning capability for slow-burn, endogenous crises. "
    "It does not predict exogenous shocks. My S&P model caught 79 percent of events with about a "
    "10-day average lead. My NIFTY model caught 60 percent with a 12-day lead. "
    "These findings carry practical implications for both investors and policymakers. "
    "GARCH-based volatility signals should be treated as one input in a broader early-warning "
    "framework — not a standalone predictor. Effective systems should combine asymmetric volatility "
    "models with monitoring of alternative data, such as geopolitical developments, public health "
    "indicators, or policy announcements, to account for shocks that historical price data alone "
    "simply cannot see. Thank you, and I'm happy to take questions."
)

# Conclusion is slide index 28
set_notes(prs.slides[28], conclusion)
prs.save('AP RESEARCH PRESENTATION FINAL.pptx')

words = len(conclusion.split())
print(f'Conclusion note: {words} words')
print('Saved.')
