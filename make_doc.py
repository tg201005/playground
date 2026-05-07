from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

# Default font
style = doc.styles['Normal']
style.font.name = '맑은 고딕'
style._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
style.font.size = Pt(11)

def set_cell_bg(cell, color_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tc_pr.append(shd)

def add_border(paragraph, color="2E5BBA", size="12"):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), size)
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)

# Title
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('역량 있는 팀장님들의 특징')
run.font.name = '맑은 고딕'
run._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
run.font.size = Pt(26)
run.font.bold = True
run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x68)

# Subtitle
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
srun = sub.add_run('— 우리가 닮고 싶은 리더의 11가지 모습 —')
srun.font.name = '맑은 고딕'
srun._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
srun.font.size = Pt(12)
srun.font.italic = True
srun.font.color.rgb = RGBColor(0x55, 0x6B, 0x8A)
add_border(sub, "2E5BBA", "12")

doc.add_paragraph()

items = [
    ("Why를 분명히 전달한다",
     "무엇보다 Why(일의 context, 왜 이 일을 해야 하는지)를 팀에게 잘 전달한다. 팀은 Why에 공감하거나, 나름의 비판적 자세를 가지고 일을 할 수 있게 된다."),
    ("Due · 결과물 · Expectation을 명확히 한다",
     "언제까지(Due), 무엇을(결과물), 어떤 수준으로(Expectation) 해야 하는지를 명확하게 전달한다."),
    ("중간 Check-up을 잘한다",
     "팀이 필요한 타이밍에 스스로 알아서 찾아올 수 있도록 트레이닝 시킨다. 결과적으로 관리 cost는 줄고, 팀의 자발성은 올라간다."),
    ("리더십과의 Alignment를 놓치지 않는다",
     "정식 미팅뿐 아니라, 함께 이동하거나 엘레베이터·식사·커피 같은 짧은 틈을 활용해 alignment를 맞춘다. 의외로 '틈 소통'이 매우 효과적/효율적이다."),
    ("팀이 집중할 시간을 보장한다",
     "계속 물어보면서 확인하지 않는다. 팀장이 정서불안이거나 안절부절 못하면 팀원들은 매우 힘들다."),
    ("1분컷 · 30분 버전 모두 가능하다",
     "언제나 1분 컷으로 요점을 이야기할 준비가 되어 있고, 동시에 30분 버전으로도 소화 가능하다. 엘레베이터에서 사장님과 1분 소통 후 \"지금 30분 시간 되나?\" 해도 바로 가능하다."),
    ("80점을 95점으로 만든다",
     "팀의 80점짜리 output을 짧은 시간 안에 95점으로 끌어올린다(예: 내 1장 서머리가 팀장님 손을 타면 최고의 1장 서머리가 된다). 그 변환 과정을 팀과 함께 보여주며 따라하게 만드는 은사가 있다."),
    ("실수를 기가막히게 발견한다",
     "일을 명확히 파악하고 있으면 '튀는 숫자/정보'가 본능적으로 보이는데, 그 본능을 가지고 있다."),
    ("자기관리가 뛰어나다",
     "엄청 바쁜 사람인데도 꽤 많은 것이 잘 정돈되어 있다."),
    ("골프보다 더 좋아하는 취미가 있다",
     "골프보다 더 좋아하는 취미가 존재하는 분들이 많았다."),
    ("말하기보다 질문·경청을 잘한다",
     "말하기보다 질문하기를, 말하기보다 듣기를 더 잘한다. 회식 시 회사 이야기는 20% 정도 임팩트 있게, 나머지 80%는 내일을 사는 데 도움이 되는 — 업무 외의 — 이야기로 채우는 시간을 잘 만들어 낸다."),
]

# Build table 11 rows x 3 cols (No / Title / Description)
table = doc.add_table(rows=len(items), cols=3)
table.autofit = False
table.allow_autofit = False
widths = [Cm(1.4), Cm(5.4), Cm(10.0)]

colors = ["EAF1FB", "F5F8FD"]

for i, (head, body) in enumerate(items):
    row = table.rows[i]
    for j, w in enumerate(widths):
        row.cells[j].width = w
    bg = colors[i % 2]

    # No
    c0 = row.cells[0]
    set_cell_bg(c0, "1F3A68")
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r0 = p0.add_run(f"{i+1:02d}")
    r0.font.name = '맑은 고딕'
    r0._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
    r0.font.size = Pt(18)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Title
    c1 = row.cells[1]
    set_cell_bg(c1, bg)
    p1 = c1.paragraphs[0]
    r1 = p1.add_run(head)
    r1.font.name = '맑은 고딕'
    r1._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
    r1.font.size = Pt(12)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(0x1F, 0x3A, 0x68)

    # Body
    c2 = row.cells[2]
    set_cell_bg(c2, bg)
    p2 = c2.paragraphs[0]
    r2 = p2.add_run(body)
    r2.font.name = '맑은 고딕'
    r2._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

# Table borders
tbl = table._tbl
tblPr = tbl.tblPr
tblBorders = OxmlElement('w:tblBorders')
for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
    e = OxmlElement(f'w:{b}')
    e.set(qn('w:val'), 'single')
    e.set(qn('w:sz'), '4')
    e.set(qn('w:color'), 'D5DCE8')
    tblBorders.append(e)
tblPr.append(tblBorders)

doc.add_paragraph()
foot = doc.add_paragraph()
foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_border(foot, "2E5BBA", "12")
fr = foot.add_run('“좋은 팀장은, 팀이 좋은 사람이 되도록 만든다.”')
fr.font.name = '맑은 고딕'
fr._element.rPr.rFonts.set(qn('w:eastAsia'), '맑은 고딕')
fr.font.size = Pt(11)
fr.font.italic = True
fr.font.color.rgb = RGBColor(0x55, 0x6B, 0x8A)

out = '/home/user/playground/역량있는_팀장님들의_특징.docx'
doc.save(out)
print("OK", out)
