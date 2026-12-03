# Demonstração fictícia — transição para análise de dados

> Todos os dados deste exemplo são inventados. Não representam uma pessoa real, não são aconselhamento de carreira e não garantem contratação. O exemplo começa intencionalmente incompleto; campos desconhecidos ficam como “por confirmar”. As datas/horas não são compromissos. A demonstração mostra os cinco gates do método, não um resultado alcançado.

## Entrada comum de teste

> “Quero conseguir a primeira vaga júnior de analista de dados em Portugal em seis meses. Tenho seis horas por semana e orçamento limitado.”

| Dado | Valor | Estatuto |
|---|---|---|
| Área pretendida | Análise de dados | Declarado no cenário fictício |
| Local geral | Portugal | Declarado; cidade/modalidade por confirmar |
| Horizonte | Seis meses | Horizonte desejado; data de referência por confirmar |
| Disponibilidade | Seis horas por semana | Declarada; ainda não confirmada como sustentável nem como incluindo revisão/margem |
| Orçamento | Limitado | Declarado; limite concreto por confirmar |
| Competências e experiência | Não informadas | Por confirmar; não inventar |
| Responsabilidades e agenda | Não informadas | Por confirmar; não inventar |
| Definição de “conseguir” | Não informada | Por confirmar: receber oferta, aceitar ou começar |
| Critério de sucesso | Não informado | Por acordar com a pessoa |

## 1. Esclarecer e registar o objetivo

**Resposta de exemplo:** “Percebi a intenção e o horizonte desejado. Antes de chamar isto de objetivo confirmado, preciso de clarificar o que significa «conseguir» (receber, aceitar ou começar numa oferta), a data a partir da qual contam os seis meses e o que contaria como evidência de sucesso. Também preciso de saber, se quiseres partilhar, o teu ponto de partida relevante e se as seis horas são sustentáveis; cidade/modalidade e limite de orçamento podem ficar em aberto. Não vou presumir competências, experiência, responsabilidades nem data.”

**Registo no Planner, ainda em rascunho:**

```json
{
  "schema_version": "1.0",
  "planner_update": [
    {
      "objetivo": "Rascunho: primeira vaga júnior de analista de dados em Portugal, horizonte desejado de seis meses; motivo e definição de ‘conseguir’ por confirmar.",
      "marco": "Clarificar objetivo e critério de sucesso.",
      "ação": "Responder às perguntas essenciais ou marcar campos como por confirmar; nenhuma ação de procura/estudo acordada.",
      "data": "Horizonte desejado: seis meses; data de referência por confirmar.",
      "esforço": "Seis horas semanais declaradas; sustentabilidade e orçamento concreto por confirmar.",
      "estado": "aguarda confirmação",
      "obstáculo": "Factos: objetivo, horizonte desejado, seis horas/semana declaradas e orçamento limitado. Desconhecidos: competências, responsabilidades, cidade/modalidade e critério de sucesso.",
      "alternativa": "Se prazo/capacidade forem incompatíveis após clarificação, discutir opções com a pessoa; nenhuma alteração acordada.",
      "evidência": "Nenhuma evidência de progresso ou resultado foi fornecida; critério de sucesso por confirmar.",
      "próxima decisão": "Confirmar o significado do resultado, data de referência, critério e capacidade; só depois passar à habilidade 02.",
      "detalhes": {
        "tipo_registo": "objetivo",
        "factos": ["objetivo e horizonte declarados", "seis horas semanais declaradas", "orçamento limitado"],
        "hipoteses": [],
        "desconhecidos": ["experiência/competências", "responsabilidades", "cidade/modalidade", "data de início", "critério exato", "limite concreto do orçamento"]
      }
    }
  ]
}
```

## 2. Transformar o objetivo em plano de ação

**Resultado do teste de gate:** com esta entrada sozinha, a habilidade não inventa um plano de estudo, portefólio ou candidaturas. Pede a confirmação do objetivo, do critério, da data de referência e das lacunas que mudam as decisões. Só depois da confirmação pode propor marcos e ações; qualquer estimativa fica sujeita a aprovação.

**Pergunta de ativação seguinte:** “Confirma o que significa «conseguir», o critério de sucesso, a data de início dos seis meses e se as seis horas são sustentáveis? O teu ponto de partida e a localização/modalidade ainda estão por confirmar; não vou presumir uma trajetória nem datas.”

## 3. Adaptar o plano à rotina

**Resultado do teste de gate:** seis horas semanais são uma disponibilidade declarada, não uma agenda validada. Sem plano aprovado, janelas reais, responsabilidades relevantes e confirmação de que a capacidade é sustentável/inclui margem, a habilidade não distribui blocos nem inventa dias.

**Perguntas de ativação:** “Já existe um plano aprovado e quais são as próximas ações? Em que janelas reais poderias trabalhar, que duração é sustentável e as seis horas incluem revisão e margem? Podes indicar apenas os períodos indisponíveis, sem detalhar responsabilidades pessoais.”

## 4. Antecipar obstáculos e definir alternativas

**Resultado do teste de gate:** ainda não existe ação/marco aprovado a que associar um risco concreto. A sustentabilidade das seis horas e o limite de orçamento podem ser hipóteses a validar, não barreiras confirmadas. A habilidade pergunta qual delas a pessoa quer considerar e só propõe alternativa depois de identificar a condição real; não inventa curso, ferramenta ou tarefa.

**Regra de exemplo, condicional:** se a pessoa confirmar que o orçamento impede um recurso necessário, então comparar opções acessíveis adequadas ao contexto e pedir escolha; se não confirmar a condição, manter o campo como “por confirmar”.

## 5. Rever progresso e ajustar

**Resultado do teste de gate:** não há plano anterior, período de revisão, ações realizadas ou evidências fornecidas. A habilidade não afirma que houve ou não houve progresso; pede estes dados e deixa a decisão pendente. Depois da primeira ação acordada, a revisão compara o planeado com o realizado e decide em conjunto entre continuar, ajustar, reduzir âmbito, pausar ou encerrar.

**Perguntas de ativação:** “Que semana ou marco queres rever? O que estava planeado, o que aconteceu e que evidência existe? O que aprendeste, que obstáculos houve e qual é a capacidade atual? Se ainda não começou, também podemos registar que não há dados de execução e decidir o próximo passo.”

## Visão estrutural do Planner

| Componente | Estado nesta demonstração |
|---|---|
| Objetivo | Rascunho à espera de clarificação e confirmação; não é tratado como compromisso |
| Plano de ação | Próxima ação atual é clarificar; marcos de aprendizagem/procura ficam por definir até diagnóstico e aprovação |
| Rotina | Seis horas declaradas; agenda, sustentabilidade, distribuição, revisão e margem por confirmar |
| Obstáculos/alternativas | Orçamento e capacidade são fatores a validar; nenhuma barreira específica foi inventada |
| Acompanhamento | Nenhum progresso presumido; primeira revisão depois de haver período e ação acordados |

Assim, o Planner está **estruturado, mas honestamente incompleto** onde faltam dados. A etapa seguinte depende das respostas fictícias da pessoa; não é necessário concluir o objetivo para demonstrar o método.

## Resultado dos testes

Cada habilidade inclui um teste de aceitação e uma aplicação fictícia ao mesmo cenário. Os casos iniciais verificam, em particular, que o assistente sabe **não avançar** quando faltam pré-condições e que todas as saídas obedecem ao Contrato do Planner v1. A validação descrita é do texto/instruções e do cenário fictício; não houve sessão numa conta real de ChatGPT ou Notion, integração automática nem teste de sincronização.
