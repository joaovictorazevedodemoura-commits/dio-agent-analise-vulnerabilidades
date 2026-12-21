# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

## 🔐 Especialização: análise de vulnerabilidades

Neste projeto, o DIO Agent recebeu uma nova habilidade voltada à **análise defensiva de vulnerabilidades** em códigos, dependências e configurações.

A especialização busca ajudar na identificação de falhas de segurança, na compreensão dos riscos e na orientação de possíveis correções. Antes de sugerir comandos ou testes, o agente deve confirmar a autorização, o escopo e as condições do ambiente analisado.

A análise também considera critérios como impacto, probabilidade e severidade, além de referências como CWE e MITRE ATT&CK quando aplicáveis.

O objetivo é transformar o agente em um apoio ao aprendizado de segurança da informação, priorizando avaliações autorizadas e práticas seguras.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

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

Baixe esta versão especializada do DIO Agent do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/joaovictorazevedodemoura-commits/dio-agent-analise-vulnerabilidades.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, aquela que contém o arquivo `AGENTS.md`. Se você utilizou Git ou baixou o ZIP, o nome da pasta poderá ser `dio-agent-analise-vulnerabilidades` ou uma variação definida pelo GitHub. O importante é abrir a pasta que contém o `AGENTS.md`.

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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa defensivamente código, dependências e configurações autorizados | "Revise a segurança deste projeto local autorizado." |

## 🧪 Testes realizados

Para verificar o funcionamento da nova habilidade, foram realizados dois cenários em ambiente de laboratório.

### 1. Identificação e correção de SQL Injection

Foi criado um exemplo local de autenticação em Python utilizando SQLite, inicialmente com uma consulta SQL vulnerável à injeção de comandos.

O agente identificou a falha, classificou-a como **CWE-89 (SQL Injection)** e explicou como ela poderia permitir a autenticação indevida.

Em seguida, foi aplicada uma correção utilizando consultas parametrizadas. Após a alteração, foram realizados testes para verificar se:

- O login com credenciais válidas continuava funcionando.
- Uma senha incorreta era rejeitada.
- Uma tentativa de SQL Injection não conseguia autenticar o usuário.

### 2. Triagem de segurança de um servidor Ubuntu

Foi apresentado ao agente um cenário de servidor Ubuntu em laboratório. Antes de sugerir qualquer comando, ele solicitou informações sobre:

- Autorização e responsabilidade pelo ambiente.
- Endereço e escopo da avaliação.
- Versão do sistema operacional.
- Serviços, portas e versões dos softwares.
- Presença de dados sensíveis.
- Tipos de testes permitidos e proibidos.
- Janela de manutenção.

As informações desconhecidas foram registradas como pendentes, e a avaliação permaneceu pausada, sem execução de comandos ou testes.

### Resultado

Os cenários demonstraram a capacidade de identificar uma vulnerabilidade no código, orientar sua correção e coletar informações essenciais antes de propor uma avaliação de segurança.

### 📸 Evidências dos testes

As imagens abaixo registram as principais etapas da implementação e validação da especialização.

- [Análise da vulnerabilidade SQL Injection](evidencias/01-analise-sql-injection.png)
- [Correção da SQL Injection no código Python](evidencias/02-correcao-sql-injection.png)
- [Triagem de segurança do servidor Ubuntu](evidencias/03-triagem-seguranca.png)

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

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py                         Exemplo local de autenticação SQLite
├── agent/
│   ├── persona.md                 Personalidade e orientações do agente
│   └── knowledge/
│       ├── ...                    Conhecimentos originais da DIO
│       └── security-basics.md     Fundamentos de segurança da informação
├── skills/
│   ├── ...                        Skills originais do projeto
│   └── vulnerability-analysis/
│       ├── README.md              Documentação da nova skill
│       └── SKILL.md               Instruções de análise de vulnerabilidades
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
