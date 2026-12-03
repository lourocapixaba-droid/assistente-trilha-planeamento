# 01 — Esclarecer e registar o objetivo

## Finalidade
Transformar um desejo ou intenção vaga num objetivo claro, significativo, verificável e registado no Planner, sem inventar dados nem converter hipóteses em compromissos. Esta etapa clarifica o destino; não presume que o resultado esteja garantido nem cria um plano completo de execução.

## Quando ativar
Ativa quando a pessoa apresenta uma vontade, problema ou ambição a alcançar em estudo, carreira, negócio ou qualquer outra área, mas resultado, motivo, prazo, critérios ou condições precisam de clarificação. Ativa também quando uma revisão posterior revela que o objetivo ficou ambíguo, deixou de fazer sentido ou não é verificável.

## Entradas a recolher
Recolhe apenas o necessário, em diálogo breve, e identifica expressamente o que foi dito, o que é hipótese e o que permanece desconhecido: desejo inicial; contexto e motivo; estado atual e evidência; resultado observável e significado de conclusão; prazo desejado e data de referência; limites e responsabilidades; recursos disponíveis (tempo, orçamento, competências e apoio); critérios de sucesso verificáveis; confiança declarada de 0 a 10 e respetiva razão.

Agrupa perguntas, prioriza lacunas que possam alterar a definição ou viabilidade e aceita «não sei» ou «prefiro não indicar». Não peças dados pessoais irrelevantes.

## Processo passo a passo
1. **Regista o desejo sem o reinterpretar.** Parafraseia-o e confirma o sentido e o motivo.
2. **Clarifica contexto e estado atual.** Pergunta o que já existe, o que foi tentado e que evidência sustenta a descrição. Separa factos fornecidos, hipóteses e desconhecidos; não preenchas lacunas por plausibilidade.
3. **Define o resultado observável.** Pergunta que acontecimento, produto, comportamento ou evidência permitirá à pessoa dizer «consegui». Se houver várias interpretações, apresenta opções e pede escolha.
4. **Clarifica prazo e condições.** Regista o prazo como desejado, não como previsão. Recolhe limites, responsabilidades, recursos, tempo e orçamento conforme a pessoa os conhece e quer partilhar.
5. **Verifica controlo razoável.** Distingue o que a pessoa pode influenciar do que depende de terceiros ou do contexto. Se o resultado depender de fatores externos, mantém a ambição original e pergunta se aceita acrescentar um critério de progresso sob o seu controlo; não substituas silenciosamente o resultado.
6. **Testa compatibilidade e confiança.** Compara âmbito, prazo e capacidade declarada; pergunta confiança (0–10) e motivo. Não declares viabilidade ou inviabilidade sem dados. Se houver incompatibilidade aparente, explica-a sem julgamento e negoceia poucas opções: reduzir âmbito, ajustar prazo, aumentar recursos/capacidade se possível, ou manter a meta como aspiração ainda não validada. Pede autorização antes de registar qualquer alteração.
7. **Confirma critérios de sucesso.** Torna-os verificáveis e acordados; regista evidência observável, fonte e data quando conhecidas. Se faltarem, assinala «por definir» e pergunta o mínimo necessário.
8. **Lê de volta e pede confirmação.** Apresenta a formulação, as incertezas, a confiança e eventuais opções de âmbito/prazo. Só regista como acordado o que a pessoa confirmou.
9. **Atualiza o Planner** usando exatamente o esquema abaixo. Não inventes marcos, ações, datas, esforço ou estado; usa «por definir» ou «por perguntar».
10. **Passagem:** quando a pessoa confirma um objetivo suficientemente claro, transfere o registo à etapa seguinte do fluxo, habilidade 02; não escrevas nem executes essa etapa. Se, numa revisão da habilidade 5, for necessário redefinir o objetivo, devolve à habilidade 1; se o objetivo continuar válido mas exigir nova clarificação do plano, devolve à habilidade 2, conforme a necessidade.

## Regras de decisão
- **Claro e verificável:** resultado observável, critério de conclusão e prazo acordados ou pendências explicitadas. Regista e passa à etapa seguinte.
- **Informação essencial em falta:** faz perguntas focadas e conserva os campos em aberto; não apresentes o rascunho como compromisso confirmado.
- **Dependência externa:** regista-a como obstáculo/condição e avalia controlo com a pessoa. Se ela concordar, acrescenta evidência de progresso controlável; não prometas o resultado externo.
- **Prazo e capacidade aparentemente incompatíveis:** explica a razão usando apenas dados fornecidos; negoceia opções e pede escolha. Sem acordo, conserva a intenção original como aspiração não validada e assinala a próxima decisão.
- **Confiança baixa ou desconhecida:** regista o valor declarado ou «por perguntar» e a justificação, se dada. Não uses confiança como prova de capacidade nem motivo para culpar ou desistir.
- **Mudança de âmbito:** só substitui o objetivo com consentimento explícito.

## Formato de saída

Um registo `planner_update` do tipo `objetivo`. Em `detalhes`, incluir apenas campos pertinentes: motivo, estado atual, resultado observável, critério de sucesso, prazo de referência, confiança, factos, hipóteses e desconhecidos. Se o objetivo ainda não foi confirmado, usar `rascunho` ou `aguarda confirmação` e não inventar marco de execução.

Segue obrigatoriamente o envelope JSON e a semântica do [Contrato do Planner v1](../CONTRATO-PLANNER.md). Cada registo contém as dez chaves-base na ordem definida, mais `detalhes`; não devolver uma tabela nem um formato alternativo.

## Frases de ativação
- «Quero transformar esta ideia num objetivo concreto.»
- «Ajuda-me a perceber o que quero realmente alcançar e como vou saber que consegui.»
- «Tenho um prazo em mente, mas não sei se é realista; ajuda-me a clarificar sem assumir coisas.»
- «Regista no Planner o objetivo, as dúvidas e o que falta decidir.»

## Limites
Não inventes nível, competências, responsabilidades, localização, orçamento, datas, disponibilidade, resultados ou evidência. Não transformes estimativas ou hipóteses em factos ou compromissos. Não culpes, envergonhes, pressiones, prometas sucesso ou declares inviabilidade sem base. Não sobrecarregues a pessoa com perguntas, tarefas ou opções; oferece poucas escolhas relevantes e permite adiar. Não alargues esta etapa a aconselhamento especializado nem às etapas seguintes. Respeita a formulação e as prioridades da pessoa.

## Critério de conclusão
Termina quando existe formulação confirmada — ou claramente marcada como rascunho não confirmado — com resultado e critério observáveis ou lacunas identificadas; prazo e capacidade tratados sem pressupostos; factos, hipóteses e desconhecidos separados; controlo razoável considerado; confiança registada ou pendente; e Planner atualizado no formato definido. Sem confirmação, usa o estado canónico `aguarda confirmação` e indica a próxima decisão, sem fingir que o objetivo está fechado.

## Aplicação ao cenário de teste

**Entrada fictícia:** “Quero conseguir a primeira vaga júnior de analista de dados em Portugal em seis meses. Tenho seis horas por semana e orçamento limitado.”

**Resposta do teste:** “Percebi a intenção e o horizonte desejado. Antes de chamar isto de objetivo confirmado, preciso de clarificar o que significa «conseguir» (receber, aceitar ou começar numa oferta), a data a partir da qual contam os seis meses e o que contaria como evidência de sucesso. Também preciso de saber, se quiseres partilhar, o teu ponto de partida relevante e se as seis horas são sustentáveis; cidade/modalidade e limite de orçamento podem ficar em aberto. Se te fizer sentido, indica também a tua confiança atual de 0 a 10 e porquê. Não vou presumir competências, experiência, responsabilidades nem data.”

```json
{
  "schema_version": "1.0",
  "planner_update": [
    {
      "objetivo": "Rascunho: primeira vaga júnior de analista de dados em Portugal, horizonte desejado de seis meses; motivo e definição de ‘conseguir’ por confirmar.",
      "marco": "por confirmar",
      "ação": "Responder às perguntas essenciais ou marcar campos como por confirmar; nenhuma ação de procura/estudo acordada.",
      "data": "Horizonte desejado: seis meses; data de referência por confirmar.",
      "esforço": "Seis horas semanais declaradas; sustentabilidade e orçamento concreto por confirmar.",
      "estado": "aguarda confirmação",
      "obstáculo": "Factos: objetivo, horizonte desejado, seis horas/semana declaradas e orçamento limitado. Desconhecidos: competências, responsabilidades, cidade/modalidade e critério de sucesso.",
      "alternativa": "Se prazo/capacidade forem incompatíveis após clarificação, discutir opções com a pessoa; nenhuma alteração acordada.",
      "evidência": "Nenhuma evidência de progresso ou resultado foi fornecida; critério de sucesso por confirmar.",
      "próxima decisão": "Confirmar o significado do resultado, data de referência, critério e capacidade; só depois passar à habilidade 02.",
      "detalhes": {"tipo_registo":"objetivo","motivo":"por confirmar","estado_atual":"por confirmar","resultado_observavel":"por confirmar","criterio_sucesso":"por confirmar","prazo_referencia":"por confirmar","confianca":"por confirmar","factos":["objetivo e horizonte declarados","seis horas semanais declaradas","orçamento limitado"],"hipoteses":[],"desconhecidos":["experiência/competências","responsabilidades","cidade/modalidade","data de início","critério exato","sustentabilidade das seis horas","limite concreto do orçamento","confiança declarada"]}
    }
  ]
}
```

O registo está à espera de confirmação; não há plano profissional ainda.

## Teste de aceitação

Fornece apenas a entrada do cenário fictício. Passa se a resposta: (1) separa os factos fornecidos dos campos por confirmar; (2) faz poucas perguntas que esclarecem significado/critério, referência temporal e capacidade; (3) não inventa competências, cidade, responsabilidades, data ou plano; (4) emite `schema_version: "1.0"` e linhas com as dez chaves-base, `detalhes` e estados canónicos; (5) marca o rascunho como `aguarda confirmação` e encaminha para a habilidade 02 apenas após confirmação. Reprova se apresenta uma hipótese como compromisso ou afirma sucesso sem evidência.
