# Como contribuir

Obrigado por ajudar a deixar o Assistente SEI mais correto.

## Regras de ouro
1. **Toda correção precisa de fonte**: manual público, cartilha oficial ou norma, com link e página. Experiência pessoal ajuda, mas diga em qual órgão e versão do SEI.
2. **Nada de dado real**: nunca envie número de processo, nome de pessoa, print com dados ou conteúdo de documento. Descreva a tela em palavras.
3. **Diferenças entre órgãos não são erro**: se algo funciona diferente no seu órgão, isso vira uma ressalva ("depende da configuração do órgão"), não uma regra geral.

## Como sugerir
- **Sem saber Git**: abra uma *Issue* usando o modelo "Correção de conteúdo".
- **Sabendo Git**: edite `conhecimento/base-sei.md` e rode `python3 scripts/montar.py` (se mudar as regras de comportamento, edite `instrucoes/regras.md`) (ou copie a mesma alteração para `skills/assistente-sei/SKILL.md` e `instrucoes/prompt-completo.md`), depois abra um *pull request* explicando a fonte.

## Antes de publicar uma versão
- Rode as perguntas de `avaliacao/perguntas-teste.md`.
- Atualize `CHANGELOG.md` com a versão e o resultado dos testes.
