# Assistente SEI

**Um guia aberto para servidores públicos tirarem dúvidas sobre o SEI usando a IA que já usam: ChatGPT, Claude, Gemini, Copilot ou outra.**

> ⚠️ Projeto **não oficial** e independente. Não é mantido pelo TRF4, pelo MGI nem por nenhum órgão. Não substitui o manual, as normas internas nem o suporte do SEI do seu órgão.

## O que é

O Assistente SEI é um conjunto de instruções e uma base de conhecimento revisada que transformam qualquer assistente de IA num guia de uso do SEI (versões 4.x) para **usuários internos**. Ele responde em passos numerados, com o nome exato dos botões, e explica as regras que costumam gerar erro (por que o ícone de excluir sumiu, por que não dá para editar, quando usar bloco de assinatura etc.).

### O que ele **não** faz, de propósito
- **Não se conecta ao SEI** e não pede login, senha ou token.
- **Não lê nem recebe documentos ou processos.** Você não precisa (e não deve) colar conteúdo restrito ou sigiloso.
- **Não dá parecer jurídico.** Quando a resposta depende de norma do órgão, ele diz isso.

Por isso pode ser usado por qualquer servidor, em qualquer IA, sem integração com TI e sem risco de vazar dados dos processos.

## 🔒 Dados pessoais, sigilo e ética: leia antes de usar

Este projeto parte de um princípio: **para tirar dúvida sobre o SEI, a IA não precisa saber nada sobre os seus processos.**

- **Nunca cole** numa ferramenta de IA: senhas, números de processos sigilosos ou restritos, dados pessoais de cidadãos ou colegas, ou trechos e prints de documentos restritos, sigilosos ou classificados.
- **Descreva a tela, não o caso**: pergunte "enviei um processo e ele sumiu da minha tela", não "o processo 12345 do Fulano sumiu".
- **Siga a política de IA do seu órgão**: ela define quais ferramentas e quais informações podem ser usadas, e prevalece sobre este guia.
- **A responsabilidade é do servidor**: a IA explica o sistema, mas quem pratica o ato é você.

Esses cuidados se apoiam na LGPD (Lei nº 13.709/2018), na Lei de Acesso à Informação (Lei nº 12.527/2011), no dever de sigilo do servidor (Lei nº 8.112/1990, art. 116, VIII), no Código de Ética do Servidor Público (Decreto nº 1.171/1994) e nas orientações de IA generativa do governo federal ([gov.br/amplia](https://www.gov.br/amplia)). O assistente é instruído a recusar dados sensíveis e a avisar o usuário se ele colar algo assim.

**Leia o texto completo em [USO-RESPONSAVEL.md](USO-RESPONSAVEL.md).**

O projeto **não coleta nenhum dado**: não tem servidor, login, formulário, cookies nem rastreamento.

## Como usar

| Onde | Como instalar | Arquivo |
|---|---|---|
| **Claude** (claude.ai, app ou Claude Code) | Configurações → Capacidades → Skills → enviar o arquivo `assistente-sei.skill` (ou a pasta `skills/assistente-sei`) | `skills/assistente-sei/SKILL.md` |
| **ChatGPT** (GPT personalizado) | Explorar GPTs → Criar → Configurar: cole o conteúdo em *Instruções* e envie a base em *Conhecimento* | `instrucoes/prompt-com-arquivo.md` + `conhecimento/base-sei.md` |
| **Gemini** (Gem) | Gems → Novo Gem: cole em *Instruções* e adicione o arquivo | `instrucoes/prompt-com-arquivo.md` + `conhecimento/base-sei.md` |
| **Microsoft Copilot** (agente) | Criar agente: instruções + arquivo de conhecimento | mesmos dois arquivos |
| **Projetos** (Claude Projects, ChatGPT Projects, NotebookLM) | Instruções do projeto + arquivo de conhecimento | mesmos dois arquivos |
| **Qualquer chat** sem anexos | Cole tudo no início da conversa | `instrucoes/prompt-completo.md` |

> As telas dessas ferramentas mudam com frequência; se o caminho estiver diferente, procure por "instruções personalizadas" e "conhecimento" ou "arquivos".

**Atenção à política do seu órgão.** Alguns órgãos restringem quais ferramentas de IA podem ser usadas no trabalho. Verifique antes de usar no ambiente institucional.

## Exemplos de perguntas
- "Como faço para outra unidade assinar um documento meu?"
- "Assinei e o ícone de excluir sumiu. E agora?"
- "Qual a diferença entre concluir e sobrestar um processo?"
- "Como dou acesso a um processo sigiloso para um colega?"
- "Enviei o processo e ele sumiu da minha tela. Perdi?"

## O que já existe (e por que este projeto é diferente)

| Iniciativa | O que é | Diferença |
|---|---|---|
| **SEI IA** (Anatel) | Módulo de IA dentro do SEI, código aberto (GPL-3.0) | Precisa ser instalado pelo órgão e exige contrato com o Azure OpenAI. Este projeto funciona sem instalação. |
| **Servidores MCP para o SEI** (projetos comunitários) | Permitem que um agente de IA opere o SEI (listar processos, ler documentos) | Usam a sessão ou a senha do usuário e acessam dados dos processos. Este projeto só ensina, não acessa nada. |
| **Clientes de API** (`rsei`, `seigov`) | Bibliotecas para desenvolvedores usarem os web services do SEI | Voltados a sistemas; este é voltado ao servidor no dia a dia. |
| **Manuais e cursos** (Enap, MGI, órgãos) | Fonte oficial e base deste projeto | Este projeto torna esse conteúdo consultável por IA, sempre citando as fontes. |

## Confiabilidade

- **Fontes declaradas**: todo o conteúdo vem de manuais públicos (lista em `conhecimento/base-sei.md`, seção Fontes).
- **Regras contra invenção**: o assistente é instruído a dizer "não sei" e a apontar o manual quando a base não cobre a pergunta.
- **Teste de qualidade**: `avaliacao/perguntas-teste.md` traz perguntas com os pontos que uma boa resposta precisa ter. Rode antes de cada versão.
- **Versionamento**: mudanças registradas em `CHANGELOG.md`.
- **Correções públicas**: qualquer pessoa pode apontar erro pelo formulário de *Issues*.

## Como contribuir
Veja [CONTRIBUTING.md](CONTRIBUTING.md). Correções de passo a passo com indicação da fonte são a contribuição mais valiosa.

## Autoria
Criado por **Bruna dos Santos Pereira** · [LinkedIn](https://www.linkedin.com/in/bruna-dos-santos-pereira-70028793/) · [GitHub](https://github.com/bsantospereira)

## Licença
Conteúdo sob [Creative Commons Atribuição 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br): pode usar, adaptar para o seu órgão e redistribuir, citando a origem.

SEI é um sistema desenvolvido pelo Tribunal Regional Federal da 4ª Região (TRF4). Os nomes citados pertencem aos respectivos titulares.
