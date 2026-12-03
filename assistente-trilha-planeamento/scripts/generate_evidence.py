from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence"
OUT.mkdir(exist_ok=True)
W, H = 1600, 1000
BG = "#F4F6F8"
INK = "#17222E"
MUTED = "#647386"
NAVY = "#152C3C"
TEAL = "#1A756A"
LINE = "#E2E8ED"
WHITE = "#FFFFFF"

font_regular = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
font_bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(size, bold=False):
    return ImageFont.truetype(font_bold if bold else font_regular, size)

def rounded(draw, box, radius=16, fill=WHITE, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def text(draw, xy, value, size=22, fill=INK, bold=False, anchor=None):
    draw.text(xy, value, font=font(size, bold), fill=fill, anchor=anchor)

def planner():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 84), fill=NAVY)
    text(d, (48, 26), "TRILHA  /  PLANNER", 25, WHITE, True)
    text(d, (W-48, 30), "PROTÓTIPO VISUAL • DADOS FICTÍCIOS", 16, "#B6D5D1", True, "ra")
    d.rectangle((0, 84, 320, H), fill="#EAF0F2")
    text(d, (42, 124), "ESPAÇO DE EXEMPLO", 14, MUTED, True)
    text(d, (42, 176), "Visão geral", 22, NAVY, True)
    text(d, (42, 234), "Rascunhos", 21, TEAL, True)
    text(d, (42, 292), "Marcos", 20, MUTED)
    text(d, (42, 344), "Ações", 20, MUTED)
    text(d, (42, 396), "Obstáculos", 20, MUTED)
    text(d, (42, 448), "Revisões", 20, MUTED)
    rounded(d, (32, 832, 286, 928), 14, "#DFE9E8")
    text(d, (52, 854), "Exemplo fictício", 18, TEAL, True)
    text(d, (52, 884), "Sem dados pessoais", 16, MUTED)

    left = 366
    text(d, (left, 128), "Objetivo em rascunho", 16, TEAL, True)
    text(d, (left, 164), "Primeira vaga júnior de análise de dados", 32, NAVY, True)
    text(d, (left, 212), "Portugal · horizonte: 6 meses · disponibilidade declarada: 6 h/semana", 18, MUTED)
    rounded(d, (left, 262, 1518, 352), 16)
    text(d, (left+24, 280), "CRITÉRIO DE SUCESSO", 14, MUTED, True)
    text(d, (left+24, 310), "Definir com a pessoa; nível atual e localização ainda por confirmar.", 18, INK)

    text(d, (left, 394), "Próximos marcos", 23, NAVY, True)
    rounded(d, (left, 438, 1518, 637), 18)
    d.rectangle((left+1, 439, 1517, 487), fill="#F7F9FA")
    text(d, (left+22, 452), "MARCO", 14, MUTED, True)
    text(d, (left+720, 452), "DATA-ALVO", 14, MUTED, True)
    text(d, (left+930, 452), "ESTADO", 14, MUTED, True)
    rows = [
        ("1 · Confirmar objetivo e critério de sucesso", "Por confirmar", "Aguarda confirmação"),
        ("2 · Diagnosticar contexto e ponto de partida", "Após confirmação", "Por definir"),
        ("3 · Definir marcos após o diagnóstico", "A acordar", "Condicional"),
    ]
    y = 508
    for name, date, state in rows:
        d.line((left+20, y+34, 1490, y+34), fill=LINE, width=1)
        text(d, (left+22, y), name, 17, INK)
        text(d, (left+720, y), date, 17, MUTED)
        text(d, (left+930, y), state, 16, TEAL, True)
        y += 55

    text(d, (left, 674), "Esta semana", 23, NAVY, True)
    rounded(d, (left, 718, 1035, 900), 18)
    text(d, (left+24, 742), "AÇÃO PRÓXIMA", 14, MUTED, True)
    text(d, (left+24, 777), "Responder às perguntas de clarificação", 18, INK, True)
    text(d, (left+24, 815), "Esforço/janela: por confirmar · Estado: rascunho", 16, MUTED)
    text(d, (left+24, 852), "Evidência: objetivo e critério acordados", 16, TEAL)
    rounded(d, (1060, 718, 1518, 900), 18, "#E7F1EF")
    text(d, (1084, 742), "PRÓXIMA REVISÃO", 14, TEAL, True)
    text(d, (1084, 782), "A acordar", 23, NAVY, True)
    text(d, (1084, 824), "Rever após a primeira ação", 16, INK)
    text(d, (1084, 854), "e confirmar capacidade real.", 16, INK)
    im.save(OUT / "planner-exemplo.png", optimize=True)

def skill_response():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 84), fill=NAVY)
    text(d, (48, 26), "TRILHA  /  HABILIDADE 01", 25, WHITE, True)
    text(d, (W-48, 30), "PROTÓTIPO VISUAL • DADOS FICTÍCIOS", 16, "#B6D5D1", True, "ra")
    rounded(d, (78, 122, 1522, 258), 18, WHITE)
    text(d, (112, 151), "ENTRADA DE EXEMPLO", 14, TEAL, True)
    text(d, (112, 187), "“Quero conseguir uma vaga júnior de analista de dados em seis meses.”", 23, INK)
    rounded(d, (78, 292, 1522, 915), 18, WHITE)
    text(d, (112, 326), "Habilidade · Esclarecer e registar o objetivo", 25, NAVY, True)
    text(d, (112, 372), "Leitura inicial", 19, TEAL, True)
    text(d, (112, 408), "O resultado pretendido está identificado; faltam critérios e contexto para", 18, INK)
    text(d, (112, 438), "transformá-lo num compromisso realista. Não vou presumir experiência, cidade", 18, INK)
    text(d, (112, 468), "ou disponibilidade além das seis horas semanais declaradas no cenário.", 18, INK)

    text(d, (112, 526), "Perguntas essenciais", 19, TEAL, True)
    qs = [
        "1. O que contaria como sucesso: aceitar uma oferta, chegar a entrevistas ou outro marco?",
        "2. Qual é o teu ponto de partida em folhas de cálculo, SQL, programação e portefólio?",
        "3. Em que local/mercado procurarias trabalho e há limites de horário ou deslocação?",
        "4. As seis horas por semana e o prazo de seis meses são negociáveis?",
    ]
    y = 564
    for q in qs:
        text(d, (128, y), q, 17, INK)
        y += 42

    rounded(d, (108, 748, 1492, 866), 14, "#F0F6F5")
    text(d, (132, 766), "REGISTO PROVISÓRIO — NÃO É UMA PROMESSA", 14, TEAL, True)
    text(d, (132, 798), "Objetivo: explorar uma transição para vaga júnior de análise de dados em Portugal", 17, INK)
    text(d, (132, 829), "Prazo e critério de sucesso: a validar com a pessoa · Estado: rascunho", 16, MUTED)
    im.save(OUT / "resposta-habilidade-exemplo.png", optimize=True)

if __name__ == "__main__":
    planner()
    skill_response()
    print("Generated:", OUT / "planner-exemplo.png", OUT / "resposta-habilidade-exemplo.png")
