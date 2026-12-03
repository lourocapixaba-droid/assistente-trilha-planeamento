#!/usr/bin/env python3
"""Valida ligações locais, evidências e contrato do pacote Assistente Trilha."""
from pathlib import Path
import json
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

required = [
    "README.md", "CONTRATO-PLANNER.md", "instrucoes-assistente.md",
    "GUIA-DE-USO.md", "PUBLICAR.md", "LICENSE",
    "notion/ESQUEMA.md", "examples/DEMONSTRACAO.md",
    "evidence/planner-exemplo.png", "evidence/resposta-habilidade-exemplo.png",
]
for name in required:
    if not (ROOT / name).exists():
        errors.append(f"Ficheiro obrigatório em falta: {name}")

skills = sorted((ROOT / "skills").glob("*.md"))
if len(skills) != 5:
    errors.append(f"Esperadas 5 habilidades, encontradas {len(skills)}")
for path in skills:
    body = path.read_text(encoding="utf-8")
    for heading in ("## Finalidade", "## Quando ativar", "## Formato de saída", "## Aplicação ao cenário de teste", "## Teste de aceitação"):
        if heading not in body:
            errors.append(f"{path.relative_to(ROOT)}: secção em falta: {heading}")
    if "../CONTRATO-PLANNER.md" not in body:
        errors.append(f"{path.relative_to(ROOT)}: referência ao contrato comum em falta")

# Verifica a lista de campos-base e a ordem numérica no contrato.
contract = (ROOT / "CONTRATO-PLANNER.md").read_text(encoding="utf-8")
base_fields = ["objetivo", "marco", "ação", "data", "esforço", "estado", "obstáculo", "alternativa", "evidência", "próxima decisão"]
positions = [contract.find(f'"{field}"') for field in base_fields]
if any(p < 0 for p in positions):
    errors.append("Um ou mais campos-base não aparecem como chaves JSON no contrato")
elif positions != sorted(positions):
    errors.append("A ordem dos campos-base no contrato não corresponde à especificação")

# Verifica o exemplo JSON principal da demonstração.
demo = (ROOT / "examples/DEMONSTRACAO.md").read_text(encoding="utf-8")
match = re.search(r"```json\s*(\{.*?\})\s*```", demo, flags=re.S)
if not match:
    errors.append("A demonstração não contém um bloco JSON válido para testar")
else:
    try:
        sample = json.loads(match.group(1))
        if sample.get("schema_version") != "1.0":
            errors.append("A demonstração não usa schema_version 1.0")
        records = sample.get("planner_update")
        if not isinstance(records, list) or not records:
            errors.append("planner_update deve ser uma lista não vazia")
        else:
            expected = base_fields + ["detalhes"]
            for i, record in enumerate(records):
                if list(record.keys()) != expected:
                    errors.append(f"Registo {i} não segue a ordem/chaves do Contrato v1")
                if any(not isinstance(record.get(key), str) for key in base_fields):
                    errors.append(f"Registo {i} tem valor base que não é texto")
                if not isinstance(record.get("detalhes"), dict):
                    errors.append(f"Registo {i} não tem objeto detalhes")
    except Exception as exc:
        errors.append(f"JSON da demonstração inválido: {exc}")

# Verifica todos os caminhos Markdown locais nos documentos centrais e habilidades.
markdown_docs = ["README.md", "GUIA-DE-USO.md", "PUBLICAR.md", "notion/ESQUEMA.md", "examples/DEMONSTRACAO.md"]
markdown_docs.extend(str(path.relative_to(ROOT)) for path in skills)
for rel in markdown_docs:
    path = ROOT / rel
    if not path.exists():
        continue
    content = path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", content):
        target = target.split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (path.parent / target).exists():
            errors.append(f"Link local partido em {rel}: {target}")

# Verifica ficheiros PNG e dimensões mínimas para leitura.
for name in ("evidence/planner-exemplo.png", "evidence/resposta-habilidade-exemplo.png"):
    path = ROOT / name
    if not path.exists():
        continue
    raw = path.read_bytes()
    if len(raw) < 24 or raw[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"Imagem PNG inválida: {name}")
    else:
        width, height = struct.unpack(">II", raw[16:24])
        if width < 1000 or height < 600:
            errors.append(f"Imagem pequena demais para evidência legível: {name} ({width}x{height})")

if errors:
    print("FALHOU:")
    for error in errors:
        print("-", error)
    sys.exit(1)

print("OK — pacote estruturalmente completo")
print(f"- Habilidades: {len(skills)}")
print(f"- Registos de demonstração: {len(sample['planner_update'])}")
print("- Ligações locais e PNGs verificados")
