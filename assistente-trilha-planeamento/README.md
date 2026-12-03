# Assistente Trilha — planeamento de objetivos

> **Um objetivo, cinco etapas, um Planner que se ajusta à vida real.**
>
> Kit de instruções reutilizáveis para planear objetivos de estudo, carreira ou negócio. Inclui um esquema de Planner relacional para Notion, cinco habilidades, uma instrução-mestra, modelos CSV e uma demonstração fictícia.

## O problema e o diferencial

Um objetivo como “mudar de carreira em seis meses” ainda não diz o que fazer a seguir, como encaixar o trabalho na rotina ou o que fazer se surgir um obstáculo. O **Assistente Trilha** transforma esse objetivo num processo acompanhado: clarifica o resultado, planeia ações, adapta o ritmo, prepara alternativas e revê evidências.

O diferencial é tratar o plano como uma hipótese ajustável, não como uma promessa. O assistente separa factos de suposições, preserva a decisão da pessoa e deixa explícito o que ainda falta confirmar. A execução do objetivo não é necessária para produzir uma estrutura de planeamento.

## Recursos do Notion e do ChatGPT

A proposta divide as funções entre um espaço estruturado de acompanhamento e um assistente conversacional:

| Ferramenta | Recurso escolhido | Porquê |
|---|---|---|
| Notion | Bases de dados com propriedades tipadas | Guardar objetivos, marcos, ações, obstáculos e revisões como registos consultáveis |
| Notion | Relações e rollups | Ligar tarefas a marcos e objetivos, preservando contexto e permitindo resumos |
| Notion | Vistas filtradas, calendário e modelos de página | Mostrar próximas ações e revisões relevantes sem reconstruir o plano a cada conversa |
| Notion AI (se disponível na conta) | Prompt da habilidade na página/registo pertinente | Usar o contexto visível da etapa e gerar uma proposta que a pessoa revê e copia manualmente; não presumir sincronização com o ChatGPT |
| ChatGPT | Instruções persistentes num GPT personalizado ou Project, se disponível na conta | Ensinar o método uma vez e reduzir prompts repetidos |
| ChatGPT | Cinco ficheiros Markdown como instruções ou materiais de referência | Tornar cada etapa reutilizável, testável e fácil de atualizar |
| ChatGPT | Conversa de revisão periódica | Transformar evidências e alterações de capacidade em próximos passos revistos |

**O que foi efetivamente implementado aqui:** documentação e ficheiros prontos para configuração manual. Este pacote **não** foi ligado a contas Notion ou ChatGPT, não usa uma conta real e não sincroniza dados. As imagens são mockups de portefólio, não capturas reais dos produtos. A escolha de recursos acima é a arquitetura proposta e não deve ser apresentada como integração já utilizada.

## Instruções aplicadas

A instrução-mestra está em [`instrucoes-assistente.md`](instrucoes-assistente.md). Define o papel, fluxo, gates de confirmação, privacidade e limites. O contrato versionado [`CONTRATO-PLANNER.md`](CONTRATO-PLANNER.md) garante que todas as etapas emitem o mesmo envelope JSON e os mesmos dez campos-base; atributos próprios de cada etapa ficam em `detalhes`.

As habilidades estão em [`skills/`](skills/). Cada uma inclui finalidade, quando ativar, entradas, processo, regras, saída, limites, aplicação ao cenário e teste de aceitação. Os testes verificam que o assistente sabe **não avançar** quando faltam pré-condições. Os resultados e limites estão em [`TESTES.md`](TESTES.md); não são uma certificação, teste numa conta de ChatGPT/Notion, nem prova de resultados profissionais.

## As cinco habilidades

| # | Nome | Descrição e função |
|---|---|---|
| 1 | **Esclarecer e registar o objetivo** | Converte um desejo num objetivo verificável. Recolhe motivo, estado atual, resultado, prazo, critérios, capacidade e limites; separa factos, hipóteses e desconhecidos. |
| 2 | **Transformar o objetivo em plano de ação** | Depois de o objetivo ser confirmado, decompõe-no em marcos e ações pequenas, com evidência, dependências, esforço estimado e prioridade. |
| 3 | **Adaptar o plano à rotina** | Só agenda depois de haver plano aprovado e janelas reais; inclui capacidade, margem, revisão e uma versão mínima opcional para semanas difíceis. |
| 4 | **Antecipar obstáculos e definir alternativas** | Liga barreiras a ações pertinentes; identifica sinais precoces, prevenção e alternativas condicionais do tipo “se/então”. |
| 5 | **Rever progresso e ajustar o plano** | Compara o planeado com evidências, aprendizagem e capacidade sem julgamento; decide em conjunto continuar, ajustar, reduzir, pausar ou encerrar. |

O percurso base é **1 → 2 → 3 → 4 → 5**. As etapas 3 e 4 podem ser repetidas ou ativadas quando forem pertinentes; a etapa 5 regressa à 1 se o objetivo precisar de revisão, à 2 se bastar rever o plano ou ao ciclo de execução se não houver mudanças.

## Estrutura do Planner

O Planner tem cinco bases relacionais:

- **Objetivos:** resultado observável, critério de sucesso, motivo, prazo, capacidade declarada, limites e estado.
- **Marcos:** resultados intermédios, critérios de conclusão, datas-alvo, prioridades e dependências.
- **Ações:** próximas tarefas, objetivo/marco relacionado, estado, data, esforço, critério e evidência.
- **Obstáculos:** tipo, sinal precoce, impacto, prevenção, plano se/então e alternativa.
- **Revisões:** planeado vs. realizado, evidências, aprendizagem, capacidade atual, decisão e próxima ação.

As relações Objetivos↔Marcos/Ações/Obstáculos/Revisões e Marcos↔Ações ligam planeamento à execução; Ações↔Obstáculos liga a contingência ao trabalho afetado. Propriedades completas, estados canónicos, vistas e configuração estão em [`notion/ESQUEMA.md`](notion/ESQUEMA.md). Os CSVs em [`templates/`](templates/) contêm cabeçalhos para importação; relações devem ser criadas manualmente.

## Demonstração prática

Objetivo fictício: **obter a primeira vaga júnior de analista de dados em Portugal em seis meses**, com **seis horas semanais declaradas** e **orçamento limitado**. Competências, cidade/modalidade, responsabilidades, data de início, critério exato de sucesso e sustentabilidade das horas são desconhecidos.

A demonstração mostra a resposta de cada habilidade e um registo JSON compatível com o contrato. O plano não presume competências, formação, projetos ou candidaturas e não promete emprego. O resultado é um Planner estruturado, mas ainda incompleto onde é necessário pedir confirmação. Lê [`examples/DEMONSTRACAO.md`](examples/DEMONSTRACAO.md).

### Mockup do Planner

![Mockup do Planner com objetivo, marcos condicionais, ação de clarificação e revisão por acordar; dados fictícios](evidence/planner-exemplo.png)

### Mockup da resposta de uma habilidade

![Mockup da habilidade de esclarecimento a responder a um objetivo fictício, sem dados pessoais](evidence/resposta-habilidade-exemplo.png)

**Nota sobre evidências:** estas imagens foram criadas para ilustrar o produto e estão marcadas como protótipos visuais com dados fictícios. Não são prints de Notion ou ChatGPT. Se o portefólio exigir capturas reais, configura e testa a tua própria instância, substitui as imagens e verifica que nenhum dado pessoal ou confidencial aparece. O gerador reproduzível está em [`scripts/generate_evidence.py`](scripts/generate_evidence.py) e usa Pillow, listada em [`scripts/requirements.txt`](scripts/requirements.txt).

## Privacidade e utilização responsável

- A demonstração usa dados inteiramente fictícios e não contém objetivos pessoais ou confidenciais.
- Recolhe só o necessário; permite “prefiro não indicar” e usa “por confirmar” para desconhecidos.
- Não trata hipóteses como compromisso, nem horas/tarefas como medida de valor pessoal.
- Confirma prazos, capacidade, marcos e ações com a pessoa; não promete resultados.
- Não publiques exemplos que incluam dados pessoais, credenciais ou informação confidencial.

## Publicação

Nome recomendado: **`assistente-trilha-planeamento`** — minúsculas, legível e sem acentos. O pacote local ainda não foi publicado. Segue [`PUBLICAR.md`](PUBLICAR.md) e partilha, depois, o link público da raiz do repositório na tua conta — não o URL de um ficheiro individual. O guia de configuração manual está em [`GUIA-DE-USO.md`](GUIA-DE-USO.md).

## Licença

Licença MIT: [`LICENSE`](LICENSE).
