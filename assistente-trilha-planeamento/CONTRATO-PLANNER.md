# Contrato do Planner — versão 1.0

Este contrato é a única interface de saída partilhada pelas cinco habilidades. Cada habilidade devolve um único objeto JSON `planner_update`, com uma ou mais linhas normalizadas; não alternar entre tabela, JSON livre ou esquemas incompatíveis. O conteúdo das linhas é aprovado pela pessoa antes de ser copiado para Notion ou outro destino.

## Envelope JSON obrigatório

```json
{
  "schema_version": "1.0",
  "planner_update": [
    {
      "objetivo": "texto",
      "marco": "texto",
      "ação": "texto",
      "data": "texto",
      "esforço": "texto",
      "estado": "rascunho",
      "obstáculo": "texto",
      "alternativa": "texto",
      "evidência": "texto",
      "próxima decisão": "texto",
      "detalhes": {}
    }
  ]
}
```

Cada linha tem **as mesmas dez chaves-base, na mesma ordem**, mais `detalhes`, um objeto para atributos específicos da etapa. As dez chaves-base são sempre strings. `detalhes` é sempre um objeto JSON; usa `{}` quando não há campos adicionais. A lista `planner_update` pode conter várias linhas se houver várias ações, obstáculos, marcos ou revisões. Não criar chaves de topo adicionais.

## Semântica dos campos-base

| Campo | Significado |
|---|---|
| `objetivo` | Formulação acordada ou claramente identificada como rascunho; nunca substituir sem consentimento. |
| `marco` | Resultado intermédio relacionado; se ainda não existir ou não estiver confirmado, escrever `por confirmar`. |
| `ação` | Próximo passo observável, pergunta de clarificação, revisão ou registo pertinente; não inventar ação de execução. |
| `data` | Data ou período acordado; até haver referência, escrever `por confirmar`. |
| `esforço` | Esforço/capacidade comunicado ou intervalo proposto; distinguir estimativa de facto e usar `por confirmar` quando desconhecido. |
| `estado` | Um dos estados canónicos descritos abaixo. |
| `obstáculo` | Barreira, sinal, dependência ou lacuna conhecida; distinguir facto, hipótese e incógnita. Usar `nenhum identificado` apenas após verificar; não assumir ausência. |
| `alternativa` | Resposta ou opção acordada/proposta com condições; usar `por confirmar` se não houver alternativa aprovada. |
| `evidência` | Evidência observável existente ou que se pretende recolher; identificar claramente “esperada” vs. “observada”. Não inventar resultados. |
| `próxima decisão` | Decisão pendente, pergunta, confirmação e passagem à etapa seguinte; indicar responsável e data apenas se acordados. |

### Desconhecidos e estados

- Campo desconhecido: escrever exatamente **`por confirmar`**; não usar vazio, `null` ou inferência silenciosa.
- Estados canónicos: `rascunho`, `aguarda confirmação`, `planeado`, `em curso`, `bloqueado`, `concluído`, `replaneado`, `pausado`, `encerrado`, `pendente`.
- Uma proposta ainda não aprovada fica `rascunho` ou `aguarda confirmação`; só passa a `planeado` após aprovação explícita.
- `concluído` exige evidência observada. `pausado` e `encerrado` requerem decisão da pessoa; não inferir de inatividade.
- Preservar histórico: não sobrescrever uma revisão anterior sem registar a alteração e o motivo.

## Uso de `detalhes`

`detalhes` transporta atributos opcionais próprios da etapa sem alterar os dez campos-base. Exemplos:

- Etapa 1: `motivo`, `estado_atual`, `resultado_observavel`, `criterio_sucesso`, `prazo_referencia`, `confianca`, `factos`, `hipoteses`, `desconhecidos`.
- Etapa 2: `tipo_registo`, `criterio_conclusao`, `dependencias`, `prioridade`, `duracao_estimada`, `confianca_estimativa`, `perguntas_em_aberto`, `limite_trabalho_em_curso`.
- Etapa 3: `tipo_sessao`, `janela`, `preferencia_confirmada`, `buffer`, `versao_minima`, `regra_replaneamento`.
- Etapa 4: `tipo_obstaculo`, `sinal_precoce`, `impacto`, `probabilidade`, `prevencao`, `regra_se_entao`, `condicoes_alternativa`.
- Etapa 5: `periodo_revisao`, `planeado`, `realizado`, `esforco_planeado`, `esforco_real`, `aprendizagem`, `capacidade_atual`, `decisao`, `proxima_revisao`.

Os campos de `detalhes` não são obrigatórios em todas as etapas: incluir apenas os pertinentes e conhecidos; incógnitas continuam `por confirmar`. Não guardar dados pessoais sensíveis ou desnecessários, especialmente em exemplos ou destinos públicos.

## Mapeamento para as bases do Notion

Cada linha de `planner_update` é um resumo copiável e pode ser mapeada ao registo adequado em Notion. `detalhes.tipo_registo` identifica `objetivo`, `marco`, `ação`, `obstáculo` ou `revisão`. Os campos tipados e as relações nativas (Objetivo ↔ Marcos/Ações/Obstáculos/Revisões; Marco ↔ Ações; Ações ↔ Obstáculos) são mantidos nas bases descritas em [`notion/ESQUEMA.md`](notion/ESQUEMA.md); não tentar serializar uma relação como texto e assumir que o Notion a reconhecerá.

## Passagens e confirmação

Fluxo recomendado: **1 → 2 → 3 → 4 → 5 → execução/revisão**. As etapas 3 e 4 podem ser repetidas ou ativadas apenas quando necessárias, desde que não se avance sem dados suficientes. A etapa 1 precisa de confirmação do objetivo antes da 2; a 2 precisa de confirmação do rascunho antes da execução; a 3 requer plano e disponibilidade reais; a 4 requer ação/marco pertinente; a 5 requer período e informação do que aconteceu. A etapa 5 regressa à 1 se o objetivo/premissas precisarem de validação, à 2 se o objetivo se mantiver mas o plano precisar de revisão, ou ao ciclo de execução se nenhuma alteração for necessária.

Nenhuma habilidade publica ou escreve dados no GitHub/Notion por conta própria. Para qualquer integração futura de escrita: identificar destino e permissões, apresentar pré-visualização e obter autorização explícita antes da alteração/publicação; nunca colocar segredos ou informação pessoal sensível em conteúdo público.
