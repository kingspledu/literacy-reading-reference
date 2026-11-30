from pathlib import Path
import json, html
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parent
FONT = Path('C:/Windows/Fonts/malgun.ttf')
BOLD = Path('C:/Windows/Fonts/malgunbd.ttf')
pdfmetrics.registerFont(TTFont('KR', str(FONT)))
pdfmetrics.registerFont(TTFont('KRB', str(BOLD)))
MM = 72/25.4
W,H = 203.8*MM,289.7*MM
LEFT, RIGHT = 16*MM, W-16*MM
CW = RIGHT-LEFT
BLUE='#19647A'; PALE='#EAF5F7'; ORANGE='#D77B3D'; INK='#263A42'; GRAY='#667A82'

def field(**kw):
    return kw

schema = {
 'status':'blank_schema_not_generated_content',
 'layout':{'width_mm':203.8,'height_mm':289.7,'main_pages':6,'workbook_pages':4,'optional_translation_pages':2},
 'unit':{'id':'U01','title':'','topic':'','level':'','audio_url':None},
 'source':{'version':'1','paragraphs':[{'id':'P01','sentences':[{'id':'S001','text':''}]}]},
 'analysis':{'main_idea_ko':'','structure_type':'comparison|chronology|process|experiment|classification|problem_solution',
             'paragraph_ideas':[{'paragraph_id':'P01','idea_ko':'','evidence_sentence_ids':[]}],
             'references':[{'sentence_id':'','surface':'','referent_or_ellipsis':'','evidence_sentence_ids':[]}]},
 'vocabulary':[{'id':'V01','lemma':'','source_form':'','pos':'','meaning_ko':'','intro':True,'evidence_sentence_ids':[]}],
 'chunk_reading':[{'id':'C01','source_sentence_ids':[], 'chunks_en':[], 'scaffold_ko':[],
                   'blanks':[{'id':'','answer':'','printed_prefix':'','printed_suffix':''}], 'reference_tasks':[], 'grammar_note':None}],
 'paragraph_review':[{'paragraph_id':'P01','display_text':'','summary_ko_complete':'','blanks':[], 'insertion_markers':[]}],
 'reading_questions':[{'id':'Q01','skill':'main_idea|detail|inference|application|vocabulary','format':'mc3|tf2',
                       'stem_ko':'','choices':[],'answer':None,'evidence_sentence_ids':[],
                       'reason_ko':'','distractor_reasons':[],'difficulty':'','target':''}],
 'main_summary':{'complete_text':'','evidence_sentence_ids':[],
                 'blanks':[{'id':'MS1','answer_to_write':'','completed_surface':'','printed_prefix':'','printed_suffix':''}]},
 'workbook':{
   'word_match':{'vocabulary_ids':[],'meaning_order':[]},
   'new_context':[{'id':'N01','sentence_complete':'','sentence_blank':'','translation_ko':'','answer':'','target_vocabulary_id':''}],
   'grammar':[{'id':'G01','source_sentence_ids':[],'sentence_with_choice':'','choices':[],'answer':'','reason_ko':''}],
   'ordering':[{'id':'O01','source_sentence_ids':[],'meaning_ko':'','shuffled_chunks':[],'answer_sentence':'','accepted_variants':[]}],
   'organizer':{'type':'','nodes':[{'id':'','title_ko':'','complete_text':'','blanks':[],'evidence_sentence_ids':[]}],'edges':[]},
   'summary':{'complete_text':'','word_bank':[],'blanks':[],'evidence_sentence_ids':[]},
   'personal_response':{'prompt_ko':'','rubric':['본문과의 관련성','이유 또는 구체적 예'],'sample_answer':None}},
 'validation':{'expected_counts':{'vocabulary':15,'intro_vocabulary':10,'chunk_reading':10,'reading_questions':4,
  'main_summary_blanks':6,'word_match':5,'new_context':4,'grammar':4,'ordering':4,'organizer_blanks':6,'workbook_summary_blanks':6},
  'count_policy':'defaults; document justified exceptions','evidence_checked':False,'answers_checked':False,'layout_checked':False}
}
(ROOT/'활동데이터_스키마.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2),encoding='utf-8')

# All measurements below are design values, not recovered publisher measurements.
pages=[]
def page(section,title,subtitle):
    p={'section':section,'title':title,'subtitle':subtitle,'items':[]}; pages.append(p); return p
def box(p,y,h,title,body='',lines=0,cols=None):
    p['items'].append({'y':y,'h':h,'title':title,'body':body,'lines':lines,'cols':cols})

p=page('MAIN 1 / 6','[영어 제목]','Unit [01] · [주제 분야] · [이름 / 날짜]')
box(p,52,88,'주제 이미지','[사진 또는 삽화 자리 · 지문 주제를 예측할 수 있는 이미지]')
box(p,147,75,'먼저 익힐 어휘','[영어 표현 · 문맥에 맞는 한국어 뜻]',cols=['번호','영어 표현','품사 / 뜻'],lines=10)
box(p,229,34,'배경지식','[주제를 이해하는 데 필요한 짧은 안내 2–4문장]\n[음원이 있을 때만 검증된 URL 또는 QR 연결]')

p=page('MAIN 2 / 6','1회독 · 전체 읽기','원문 문장과 문단 구분을 유지합니다.')
box(p,52,193,'[영어 제목]','[완성 원문 전체를 넣는 자리]\n\n[첫 문단]\n\n[둘째 문단]\n\n[셋째 문단]\n\n[맺음 문단]')
box(p,251,17,'읽기 기록','한 문장씩 따라 읽기 □    천천히 전체 읽기 □    음원과 함께 읽기 □')

for k in range(2):
 p=page(f'MAIN {k+3} / 6','2회독 · 의미 덩어리 읽기','영어 순서대로 뜻을 완성하고, 지시어가 가리키는 내용을 찾으세요.')
 for j in range(5):
  n=k*5+j+1
  box(p,52+j*42,37,f'{n:02d}  [영어 의미 덩어리 / 의미 덩어리 / 의미 덩어리]',
      '[한국어 해석 발판] / __________ / __________\n[필요할 때: 지시어 → 가리키는 내용 / 핵심 구문 안내]',lines=1)

p=page('MAIN 5 / 6','3회독 · 문단 중심 내용','원문을 다시 읽고 한국어 중심 내용을 완성하세요.')
for j in range(3):
 box(p,52+j*62,56,f'문단 {j+1} · [문단 원문 재제시]',
     '[영어 원문 · 삽입 위치 / 밑줄 / 연결어 빈칸은 다음 쪽 문항과 연동]\n\n중심 내용: [핵심 개념] __________  [핵심 관계] __________',lines=1)
box(p,242,26,'짧은 맺음 / 추가 문단','[마지막 감탄문이나 짧은 결론은 억지로 요지 빈칸을 만들지 않음]')

p=page('MAIN 6 / 6','3회독 · 이해와 요약','본문 근거를 찾아 답하세요. 객관식은 기본 3지선다입니다.')
for j,label in enumerate(['중심 내용 / 글쓴이 목적','내용 이해 · 3지선다 또는 T/F 2개','추론 또는 적용','어휘 관계 또는 추가 적용']):
 box(p,50+j*38,34,f'{j+1}. {label}', '[질문]\n① [선택지]     ② [선택지]     ③ [선택지]')
box(p,207,61,'글 전체 요약 · 영어 6빈칸',
    '[요약 연결 문장] ① __________ ② __________\n[핵심 원인 / 과정] ③ __________ ④ __________\n[핵심 결과 / 결론] ⑤ __________ ⑥ __________')

p=page('WORKBOOK 1 / 4','Words I · 의미와 철자','뜻을 쓰고, 말하면서 영어 철자를 세 번 쓰세요.')
box(p,52,211,'확장 어휘 15개','[뜻을 보여 주는 학습용 / 뜻을 가리는 평가용을 구분]',cols=['영어 표현 / 뜻','뜻 쓰기','철자 1','철자 2','철자 3'],lines=15)

p=page('WORKBOOK 2 / 4','Words II · 어휘 적용','같은 어휘를 다른 문맥에서도 이해하는지 확인합니다.')
box(p,52,83,'A. 영어와 뜻을 연결하고 영어를 다시 쓰세요.',cols=['영어 5개','섞인 한국어 뜻','영어 쓰기'],lines=5)
box(p,143,18,'B. 보기','[보기 1]    [보기 2]    [보기 3]    [보기 4]')
for j in range(4):
 box(p,166+j*25,22,f'{j+1}. [새 상황의 영어 문장] __________','[문맥을 알려 주는 한국어 문장 뜻]')

p=page('WORKBOOK 3 / 4','Sentences · 문장 복원','원문에서 배운 문법과 의미 덩어리의 순서를 확인합니다.')
box(p,52,69,'A. 알맞은 형태를 고르세요.',
    '1. [원문 문장] (정답 / 오답) [나머지 문장]\n2. [원문 문장] (정답 / 오답) [나머지 문장]\n3. [원문 문장] (정답 / 오답) [나머지 문장]\n4. [원문 문장] (정답 / 오답) [나머지 문장]')
for j in range(4):
 box(p,129+j*35,31,f'B-{j+1}. [한국어 완성 뜻]', '[섞인 덩어리 / 덩어리 / 덩어리 / 덩어리]',lines=1)

p=page('WORKBOOK 4 / 4','Organizer · 구조와 생각','글의 구조를 복원한 뒤 영어 요약과 내 생각으로 연결합니다.')
box(p,52,97,'A. 한국어 구조도 · 핵심 빈칸 6개',
    '[전체 주제 / 정의] ① __________ ② __________\n                    ↓\n[핵심 가지 A] ③ __________ ④ __________\n[핵심 가지 B] ⑤ __________ ⑥ __________\n\n[비교 · 시간순 · 과정 · 실험 · 문제 해결 중 원문에 맞게 노드/화살표 변경]')
box(p,157,18,'B. 요약 보기','[보기 1]  [보기 2]  [보기 3]  [보기 4]  [보기 5]  [보기 6]')
box(p,181,49,'영어 요약 완성',
    '[본책과 같은 의미 뼈대, 다른 빈칸 목표]\n① __________ ② __________ ③ __________\n④ __________ ⑤ __________ ⑥ __________')
box(p,237,31,'내 생각 정리하기','[본문과 연결되는 짧은 개인 적용 질문 1개]',lines=2)

def wrap(text,font,size,max_width):
    result=[]
    for para in text.split('\n'):
        line=''
        for ch in para:
            if pdfmetrics.stringWidth(line+ch,font,size)>max_width and line:
                result.append(line); line=ch
            else: line+=ch
        result.append(line)
    return result

pdfpath=ROOT/'워크시트_10쪽_빈판형.pdf'
c=canvas.Canvas(str(pdfpath),pagesize=(W,H))
c.setTitle('읽기 워크시트 10쪽 빈 판형')
checks=[]
for index,p in enumerate(pages,1):
    c.setFillColor(HexColor(BLUE)); c.rect(LEFT,H-23*MM,CW,7*MM,fill=1,stroke=0)
    c.setFillColor(HexColor('#FFFFFF')); c.setFont('KRB',9); c.drawString(LEFT+3*MM,H-21*MM,p['section'])
    c.setFillColor(HexColor(INK)); c.setFont('KRB',21); c.drawString(LEFT,H-36*MM,p['title'])
    c.setFont('KR',9); c.setFillColor(HexColor(GRAY)); c.drawString(LEFT,H-44*MM,p['subtitle'])
    for b in p['items']:
        x=LEFT; y=H-(b['y']+b['h'])*MM; bw=CW; bh=b['h']*MM
        c.setStrokeColor(HexColor('#BCD5DC')); c.setFillColor(HexColor('#FFFFFF'))
        c.roundRect(x,y,bw,bh,3*MM,fill=1,stroke=1)
        c.setFillColor(HexColor(PALE)); c.roundRect(x+.4,y+bh-10*MM,bw-.8,10*MM-.4,2.5*MM,fill=1,stroke=0)
        c.setFillColor(HexColor(BLUE)); c.setFont('KRB',9)
        c.drawString(x+3*MM,y+bh-6.5*MM,b['title'])
        if b['cols']:
            n=len(b['cols']); colw=(bw-6*MM)/n
            yy=y+bh-15*MM
            c.setFont('KRB',8)
            for k,col in enumerate(b['cols']):c.drawString(x+3*MM+k*colw,yy,col)
            rowh=(bh-22*MM)/b['lines']
            for row in range(b['lines']):
                ry=yy-(row+1)*rowh
                c.setStrokeColor(HexColor('#C9D7DC')); c.line(x+3*MM,ry-2*MM,x+bw-3*MM,ry-2*MM)
                c.setFont('KR',8); c.setFillColor(HexColor(GRAY));c.drawString(x+4*MM,ry,f'{row+1:02d}')
                for k in range(1,n):c.line(x+3*MM+k*colw,ry-2*MM,x+3*MM+k*colw,ry+rowh-2*MM)
        else:
            sz=10 if index in (2,3,4) else 9
            lines=wrap(b['body'],'KR',sz,bw-6*MM)
            yy=y+bh-16*MM
            c.setFont('KR',sz);c.setFillColor(HexColor(GRAY))
            for line in lines:
                c.drawString(x+3*MM,yy,line); yy-=5.4*MM
            if lines and yy+5.4*MM < y+.5*MM:checks.append(f'text overflow page {index}: {b["title"]}')
            for k in range(b['lines']):
                ly=y+4*MM+k*5*MM
                c.setStrokeColor(HexColor('#B3C5CB'));c.line(x+3*MM,ly,x+bw-3*MM,ly)
    c.setFillColor(HexColor(GRAY));c.setFont('KR',8)
    c.drawString(LEFT,10*MM,'읽기 워크시트 · 내용 입력 전 빈 판형')
    c.drawRightString(RIGHT,10*MM,f'{index:02d} / 10')
    c.showPage()
c.save()

css='''@page {size:203.8mm 289.7mm;margin:0} *{box-sizing:border-box} body{margin:0;background:#dfe7e9;color:#263a42;font-family:"Malgun Gothic",sans-serif} .page{width:203.8mm;height:289.7mm;position:relative;background:white;margin:12px auto;page-break-after:always;overflow:hidden}.bar{position:absolute;left:16mm;right:16mm;top:16mm;height:7mm;background:#19647a;color:white;font-size:9pt;padding:1.5mm 3mm;font-weight:bold}h1{position:absolute;left:16mm;top:25mm;margin:0;font-size:21pt}.sub{position:absolute;left:16mm;top:40mm;font-size:9pt;color:#667a82}.box{position:absolute;left:16mm;right:16mm;border:1px solid #bcd5dc;border-radius:3mm;overflow:hidden}.label{height:10mm;padding:2mm 3mm;background:#eaf5f7;color:#19647a;font-size:9pt;font-weight:bold}.body{padding:3mm;font-size:9pt;white-space:pre-wrap;line-height:5.4mm;color:#667a82}.rule{position:absolute;left:3mm;right:3mm;border-bottom:1px solid #b3c5cb}table{width:calc(100% - 6mm);margin:2mm 3mm;border-collapse:collapse;table-layout:fixed;font-size:8pt;color:#667a82}th{text-align:left;color:#19647a}td{border-bottom:1px solid #c9d7dc;border-right:1px solid #c9d7dc;padding-left:1mm}td:last-child{border-right:0}footer{position:absolute;bottom:8mm;left:16mm;right:16mm;color:#667a82;font-size:8pt;display:flex;justify-content:space-between}.tools{margin:12px auto;width:203.8mm;font-size:13px;line-height:1.6}.tools button{padding:8px 18px} @media print{body{background:white}.page{margin:0}.tools{display:none}}'''
parts=['<!doctype html><html lang="ko"><meta charset="utf-8"><title>읽기 워크시트 10쪽 편집 판형</title><style>'+css+'</style><div class="tools"><b>내용 입력 전 빈 판형</b> · 글자를 클릭하여 편집하세요. 편집 후 브라우저 인쇄에서 배율 100%, 머리말/꼬리말 해제, 배경 그래픽 켜기를 권장합니다. 편집 내용은 자동 저장되지 않으므로 아래 저장 버튼으로 HTML을 내려받으세요.<br><button onclick="window.print()">인쇄 / PDF 저장</button> <button onclick="saveCopy()">편집한 HTML 저장</button></div>']
for i,p in enumerate(pages,1):
    parts.append(f'<section class="page"><div class="bar" contenteditable="true">{html.escape(p["section"])}</div><h1 contenteditable="true">{html.escape(p["title"])}</h1><div class="sub" contenteditable="true">{html.escape(p["subtitle"])}</div>')
    for b in p['items']:
        parts.append(f'<div class="box" style="top:{b["y"]}mm;height:{b["h"]}mm"><div class="label" contenteditable="true">{html.escape(b["title"])}</div>')
        if b['cols']:
            parts.append('<table><thead><tr>'+''.join(f'<th contenteditable="true">{html.escape(col)}</th>' for col in b['cols'])+'</tr></thead><tbody>')
            rh=(b['h']-22)/b['lines']
            for row in range(b['lines']):
                parts.append(f'<tr style="height:{rh}mm">'+''.join(f'<td contenteditable="true">{row+1 if k==0 else "&nbsp;"}</td>' for k in range(len(b['cols'])))+'</tr>')
            parts.append('</tbody></table>')
        else:
            parts.append('<div class="body" contenteditable="true">'+html.escape(b['body'])+'</div>')
            for j in range(b['lines']):parts.append(f'<div class="rule" style="bottom:{4+j*5}mm"></div>')
        parts.append('</div>')
    parts.append(f'<footer><span>읽기 워크시트 · 내용 입력 전 빈 판형</span><span>{i:02d} / 10</span></footer></section>')
parts.append('''<script>function saveCopy(){let s='<!doctype html>\\n'+document.documentElement.outerHTML;let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'text/html;charset=utf-8'}));a.download='worksheet-edited.html';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}</script></html>''')
(ROOT/'워크시트_10쪽_편집판형.html').write_text(''.join(parts),encoding='utf-8')
(ROOT/'판형검수.json').write_text(json.dumps({'page_count':len(pages),'page_size_mm':[203.8,289.7],'text_overflow':checks,'note':'Blank layout only. Content-filled versions require a new layout review.'},ensure_ascii=False,indent=2),encoding='utf-8')
if checks:raise ValueError(checks)
print('Created 10-page PDF, editable HTML, JSON schema; no estimated text overflow.')
