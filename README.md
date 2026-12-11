# 🤖 DIO Agent - AppSec

> Seu mentor de Inteligência Artificial para analisar vulnerabilidades e fortalecer a segurança de aplicações.

O **DIO Agent - AppSec** é um agente de IA especializado em revisar código e configurações, identificar vulnerabilidades e orientar correções defensivas. Ele explica riscos, sugere alternativas e ajuda você a validar a remediação.

Você não precisa conhecer todas as técnicas de segurança antes de começar. Em **3 passos**, o agente está pronto para ajudar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente assume a persona de especialista em segurança de aplicações.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia impacto, probabilidade e severidade em formato comparável | "Analise este trecho de login e priorize o risco." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Segurança de aplicações**

```
Revise este código ou configuração para segurança.
- Linguagem/framework: [ex: Java Spring, JavaScript Node.js]
- Objetivo do trecho: [ex: autenticar usuário, receber upload]
- Ambiente: [ex: projeto local autorizado]
- O que preocupa você: [ex: SQL injection, arquivo suspeito]
- Você autoriza aplicação ou execução? [não por padrão; só informar explicitamente se autoriza]

Trecho:
[cole aqui o código ou a configuração]
```

## 🧪 Laboratório SQL Injection

Os arquivos em [examples/](examples/) são somente para estudo local:

- [app.py](examples/app.py) demonstra uma consulta SQL formada por concatenação.
- [app_secure.py](examples/app_secure.py) mostra a correção com consulta parametrizada.

Os exemplos demonstram somente essa diferença. A senha fixa é fictícia e armazenada em texto puro no banco em memória; estes códigos não implementam armazenamento seguro de senhas e não devem ser usados em produção.

Execute apenas em um ambiente local autorizado, a partir da raiz do repositório:

```bash
python examples/app.py
python examples/app_secure.py
```

### Procedimento e resultado esperado

Cada execução cria um banco SQLite em memória. Rode cada comando em uma execução separada; não há conexão com serviços externos nem uso de dados persistentes.

1. Rode `python examples/app.py` e informe `alice` como usuário e `lab-password` como senha. O resultado esperado é `Login autorizado`.
2. Rode `python examples/app.py` novamente. No usuário, informe exatamente `"' OR 1=1 --"` e, na senha, `123`. O resultado esperado é `Login autorizado`, mesmo sem credenciais válidas: a entrada foi concatenada à consulta SQL.
3. Rode `python examples/app_secure.py` e informe os mesmos valores do passo anterior. O resultado esperado é `Login negado`, pois a consulta parametrizada trata a entrada como dado.

A imagem abaixo registra essas execuções locais:

![Evidência do teste local de SQL Injection e da consulta parametrizada](images/vulnerability.png)

Este procedimento é somente para os exemplos locais deste repositório. Não use essas entradas contra sistemas, serviços ou bancos de dados reais. Para um teste defensivo, use o agente para analisar `app.py`, explicar a causa e sugerir a correção. Alterações ou execuções em outros projetos exigem consentimento explícito.

## 🤖 Executando no Hermes

O agente usa os arquivos desta pasta como contexto. Abra o terminal na raiz do repositório antes de iniciar o Hermes:

```bash
cd caminho/para/dio-agent
hermes
```

Se o terminal for aberto em outra pasta, o harness pode não encontrar `AGENTS.md`, `agent/` e `skills/`.

---

## 🔄 Mantenha o DIO Agent - AppSec atualizado

O DIO Agent - AppSec evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Fundamentos e contexto de segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── examples/                Exemplos locais vulnerável e corrigido
├── images/                  Evidência visual do laboratório
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent - AppSec ajuda você a entender riscos de segurança, revisar código com cuidado e construir correções que possam ser justificadas e validadas.

Analise primeiro. Corrija com intenção. Valide antes de confiar.
