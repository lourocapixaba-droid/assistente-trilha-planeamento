# Esquema do Planner no Notion

Este esquema transforma o método das cinco habilidades num Planner relacional, sem exigir uma base original da Trilha. As cinco bases são **Objetivos**, **Marcos**, **Ações**, **Obstáculos** e **Revisões**. As relações são configuradas manualmente no Notion; importar CSV não cria relações automaticamente.

O formato partilhado das saídas está em [`../CONTRATO-PLANNER.md`](../CONTRATO-PLANNER.md). Cada registo do contrato tem os dez campos-base estáveis; campos específicos da etapa podem ser guardados nas propriedades correspondentes destas bases e resumidos em `detalhes`.

## Bases de dados e propriedades

### 1. Objetivos

Um registo por objetivo, desde rascunho até arquivo.

| Propriedade | Tipo Notion sugerido | Utilização |
|---|---|---|
| Objetivo | Título | Resultado que a pessoa pretende alcançar |
| Estado | Estado | Um dos estados canónicos do Contrato v1 |
| Resultado observável | Texto | Evidência concreta de sucesso; evitar formulações vagas |
| Critério de sucesso | Texto | Condição acordada para considerar alcançado |
| Motivo | Texto | Por que razão este objetivo importa |
| Prazo desejado | Data | Alvo negociado, não promessa |
| Início | Data | Data de início do ciclo, se confirmada |
| Horas disponíveis/semana | Número | Capacidade declarada; distinguir de tempo sustentável/confirmado |
| Limites e recursos | Texto | Orçamento, energia, responsabilidades, ferramentas e outros limites; recolher o mínimo necessário |
| Confiança (0–10) | Número | Perceção declarada, não probabilidade científica |
| Marcos | Relação → Marcos | Marcos associados ao objetivo |
| Ações | Relação → Ações | Ações do objetivo |
| Obstáculos | Relação → Obstáculos | Riscos e barreiras relevantes |
| Revisões | Relação → Revisões | Histórico de decisões e evidências |
| Última revisão | Rollup | Data da revisão mais recente |

### 2. Marcos

Um registo por resultado intermédio verificável.

| Propriedade | Tipo Notion sugerido | Utilização |
|---|---|---|
| Marco | Título | Resultado intermédio, não lista de tarefas |
| Objetivo | Relação → Objetivos | Objetivo a que o marco contribui |
| Estado | Estado | Um dos estados canónicos do Contrato v1 |
| Data-alvo | Data | Data indicativa; por confirmar até aprovada |
| Critério de conclusão | Texto | Evidência necessária para considerar o marco concluído |
| Prioridade | Seleção | Alta, média ou baixa, após acordo |
| Dependências | Relação → Ações ou texto | O que precisa de acontecer antes |
| Ações | Relação → Ações | Ações que contribuem para o resultado |
| Evidência | URL ou ficheiro | Link/referência, se existir e puder ser partilhado |

### 3. Ações

Um registo por próxima ação executável. Manter o trabalho em curso reduzido.

| Propriedade | Tipo Notion sugerido | Utilização |
|---|---|---|
| Ação | Título | Verbo + objeto; tem de ser possível começar sem adivinhar o próximo passo |
| Objetivo | Relação → Objetivos | Contexto do objetivo |
| Marco | Relação → Marcos | Resultado intermédio relacionado |
| Estado | Estado | Um dos estados canónicos do Contrato v1 |
| Data | Data | Janela confirmada ou indicativa, de acordo com o estado |
| Esforço estimado (h) | Número | Estimativa, com confiança indicada em propriedade/texto complementar |
| Duração estimada | Texto ou número | Duração de calendário, distinta do esforço de trabalho |
| Prioridade | Seleção | Alta, média, baixa; não assumir urgência |
| Dependências | Texto ou relação a Ações | O que precisa de acontecer primeiro |
| Critério de conclusão | Texto | Condição observável para fechar a ação |
| Evidência/resultado | Texto ou URL | Resultado produzido; preencher depois de observado |
| Obstáculos associados | Relação → Obstáculos | Barreiras que podem bloquear esta ação |
| Próxima decisão | Texto | O que deve ser decidido após executar/rever |

### 4. Obstáculos

Um registo por barreira ou hipótese de risco; não tratar hipóteses como ocorrências.

| Propriedade | Tipo Notion sugerido | Utilização |
|---|---|---|
| Obstáculo | Título | Barreira em linguagem neutra, sem culpa |
| Objetivo | Relação → Objetivos | Objetivo afetado |
| Marco | Relação → Marcos | Marco afetado, se conhecido |
| Ações associadas | Relação → Ações | Ações efetivamente expostas |
| Tipo | Seleção | Tempo, orçamento, conhecimento, energia, acesso, contexto, outro |
| Sinal precoce | Texto | Como detetar que a barreira está a surgir |
| Probabilidade | Seleção | Baixa, média, alta ou por confirmar; estimativa subjetiva |
| Impacto | Seleção | Baixo, médio, alto ou por confirmar |
| Prevenção | Texto | O que pode reduzir o risco antes de ocorrer |
| Plano se/então | Texto | “Se X acontecer, então farei Y”, sujeito a confirmação |
| Alternativa | Texto | Opção viável/condicional e respetivos requisitos |
| Estado | Estado | Um dos estados canónicos do Contrato v1 |

### 5. Revisões

Um registo por revisão semanal ou de marco. A revisão informa decisões, não atribui nota à pessoa.

| Propriedade | Tipo Notion sugerido | Utilização |
|---|---|---|
| Revisão | Título | Ex.: “Revisão — semana 1” |
| Objetivo | Relação → Objetivos | Objetivo revisto |
| Data | Data | Data da revisão |
| Tipo | Seleção | Semanal, marco, extraordinária |
| Planeado vs. realizado | Texto | Comparação factual sem julgamento |
| Esforço planeado vs. real | Texto ou número | Contexto, não medida de valor/progresso isolada |
| Evidências | Texto ou URL | O que demonstra progresso, se observado |
| Aprendizagem | Texto | O que ficou mais claro |
| Capacidade atual | Número + unidade/texto | Capacidade declarada para o próximo ciclo |
| Obstáculos | Relação → Obstáculos | Obstáculos encontrados ou previstos |
| Decisão | Seleção | Continuar, ajustar, reduzir âmbito, pausar, encerrar |
| Próxima ação | Relação → Ações | Próximo passo acordado |
| Próxima revisão | Data | Data ou condição acordada |

## Estados canónicos

Usar os mesmos valores no Planner e nas saídas do assistente: `rascunho`, `aguarda confirmação`, `planeado`, `em curso`, `bloqueado`, `concluído`, `replaneado`, `pausado`, `encerrado`, `pendente`. Um objetivo/ação proposta não passa a `planeado` antes de confirmação. `concluído` exige evidência observada; `pausado` ou `encerrado` exige decisão explícita. Desconhecidos aparecem como `por confirmar`, nunca como campo vazio nem `null`.

## Relações úteis

- **Objetivos ↔ Marcos, Ações, Obstáculos e Revisões**: mantém contexto e permite rever cada etapa por objetivo.
- **Marcos ↔ Ações**: liga resultados intermédios a tarefas que os produzem.
- **Ações ↔ Obstáculos**: torna visíveis os bloqueios junto do trabalho afetado.
- **Revisões ↔ Obstáculos e Próxima ação**: liga reflexão a decisão executável.
- Rollups opcionais em Objetivos: número de marcos concluídos, próximas ações em aberto e data da última revisão. Não usar rollups como medida de valor pessoal.

## Vistas recomendadas

1. **Objetivos em curso** — filtrar por Estado = `em curso` e agrupar por objetivo.
2. **Próximas ações** — Estado = `planeado` ou `em curso`; ordenar por data e prioridade.
3. **Calendário de ações** — calendário por Data, filtrado para ações não concluídas.
4. **Marcos por objetivo** — quadro por Estado, agrupado por objetivo.
5. **Obstáculos em aberto** — Estado diferente de `concluído`/`encerrado`; ordenar por impacto.
6. **Revisões pendentes** — revisões por data e tipo; modelo de página com perguntas da habilidade 5.

## Implementação e limites

- Criar as cinco bases e depois configurar relações bidirecionais.
- As vistas e modelos apoiam o fluxo; não substituem decisões humanas nem criam automatizações.
- CSVs em `../templates/` são cabeçalhos vazios para importação inicial. Depois de importar, confirmar tipos de propriedade e criar relações manualmente.
- Os exemplos em `../examples/DEMONSTRACAO.md` são fictícios e não contêm dados de uma pessoa real.
- O pacote não está ligado a uma conta Notion, Notion AI, ChatGPT, GitHub ou Google Agenda. Revisões agendadas e sincronização são possibilidades futuras, não funcionalidades implementadas.
