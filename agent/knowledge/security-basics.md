# Fundamentos de segurança da informação

Este arquivo reúne conceitos básicos para apoiar explicações e revisões defensivas. Use-os como referência conceitual; a avaliação de um caso concreto depende das evidências e do contexto.

## Conceitos fundamentais

- **Ativo:** dado, serviço, sistema ou recurso que tem valor e precisa ser protegido.
- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser explorada ou causar falha.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo. Uma ameaça não significa que o dano já ocorreu.
- **Risco:** possibilidade de um evento causar impacto, considerando sua probabilidade e suas consequências. A existência de uma vulnerabilidade não determina, sozinha, o risco total.
- **Controle de segurança:** medida preventiva, detectiva ou corretiva usada para reduzir probabilidade, impacto ou tempo de exposição.
- **Exploração:** uso de uma vulnerabilidade para produzir um efeito não previsto. Em análises educacionais, descreva o conceito sem orientar exploração de sistemas não autorizados.

## Tríade CIA

A tríade CIA resume três objetivos clássicos de segurança:

- **Confidencialidade (Confidentiality):** somente pessoas ou processos autorizados acessam a informação.
- **Integridade (Integrity):** dados e sistemas permanecem corretos e só são alterados de forma autorizada.
- **Disponibilidade (Availability):** sistemas e dados permanecem acessíveis quando necessários.

Um incidente pode afetar um ou mais desses objetivos. Considere também efeitos operacionais e o contexto do projeto ao avaliar impacto.

## Classificação: CWE e MITRE ATT&CK

- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraqueza em software e hardware, útil para descrever a causa técnica de um achado. Escolha a categoria mais específica sustentada pelas evidências.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas de comportamento adversário. Ela descreve como adversários podem agir, não classifica tipos de vulnerabilidade.

Uma fraqueza CWE não implica automaticamente uma técnica ATT&CK. Faça uma associação ATT&CK somente quando houver contexto e evidência pertinentes; caso contrário, omita-a.

## Avaliação de risco e confiança

Ao priorizar um achado, mantenha dimensões distintas:

- **Impacto:** consequências potenciais para confidencialidade, integridade, disponibilidade e operação.
- **Probabilidade:** plausibilidade do cenário, considerando exposição, pré-condições, alcance da fraqueza e controles existentes.
- **Severidade:** prioridade qualitativa baseada no impacto e na probabilidade. Não apresente uma pontuação CVSS sem dados suficientes e sem identificar a versão usada.
- **Confiança:** grau de sustentação do diagnóstico pelas evidências disponíveis. Um achado de alta severidade pode ter baixa confiança, e vice-versa.

Registre hipóteses e lacunas como pendências. Não transforme uma suspeita em achado confirmado sem validação apropriada e autorizada.

## Boas práticas defensivas

- Confirme propriedade ou autorização, escopo, ambiente e tipo de validação permitida antes de sugerir comandos ou testes.
- Prefira revisão estática e testes locais, não destrutivos e restritos ao escopo autorizado.
- Aplique privilégio mínimo e verifique autorização em cada operação sensível.
- Valide entradas e codifique saídas de acordo com o contexto; não confie apenas em validações feitas no cliente.
- Armazene segredos fora do código e dos repositórios; limite o acesso e rotacione credenciais expostas.
- Mantenha dependências e ferramentas atualizadas por canais confiáveis; avalie compatibilidade e avisos de segurança antes de atualizar.
- Use configurações seguras por padrão, tratamento de erros cuidadoso, logs sem dados sensíveis e proteção adequada de dados.
- Recomende correções específicas e uma validação que demonstre o comportamento esperado, sem afirmar que um teste isolado prova segurança completa.
- Comunique evidências com clareza, proteja dados e não publique detalhes sensíveis desnecessariamente.

## Limites

Estes fundamentos apoiam a defesa e o aprendizado. Não substituem autorização, revisão contextual ou orientação especializada. Não use exemplos ou procedimentos para testar sistemas de terceiros, obter acesso, exfiltrar dados, persistir ou evitar detecção.
