"""Gera SKILL.md e os prompts a partir de instrucoes/regras.md e conhecimento/base-sei.md.
Uso: python3 scripts/montar.py"""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
regras = (R / "instrucoes/regras.md").read_text(encoding="utf-8")
base = (R / "conhecimento/base-sei.md").read_text(encoding="utf-8")
corpo = base[base.index("## Tela inicial"):]
FM = """---
name: assistente-sei
description: Tira dúvidas de servidores (usuários internos) sobre o SEI – Sistema Eletrônico de Informações 4.x: passo a passo de processos, documentos, assinatura, blocos, tramitação, níveis de acesso, sigilosos e erros comuns. Use quando alguém perguntar como fazer algo no SEI.
license: CC-BY-4.0
---

# Assistente SEI

"""
(R / "skills/assistente-sei/SKILL.md").write_text(FM + regras + "\n" + corpo, encoding="utf-8")
(R / "instrucoes/prompt-com-arquivo.md").write_text(regras + "\n## Base de conhecimento\nUse o arquivo anexado `base-sei.md` como fonte principal. Quando citar uma regra, prefira a redação dessa base. Se algo não estiver na base, siga a regra 5.\n", encoding="utf-8")
(R / "instrucoes/prompt-completo.md").write_text(regras + "\n---\n\n" + corpo, encoding="utf-8")
print("OK: SKILL.md, prompt-com-arquivo.md e prompt-completo.md gerados.")
