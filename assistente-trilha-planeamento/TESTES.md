# Testes e verificação

## Cenário de teste

Foi usado um único cenário inteiramente fictício: “Quero conseguir a primeira vaga júnior de analista de dados em Portugal em seis meses. Tenho seis horas por semana e orçamento limitado.” Permanecem por confirmar o significado de “conseguir”, critério de sucesso, data de início, competências/experiência, cidade/modalidade, responsabilidades/agenda, sustentabilidade das horas e limite concreto do orçamento.

## Resultados por habilidade

| Habilidade | Teste de gate | Resultado | Verificação principal |
|---|---|---|---|
| 1. Esclarecer e registar o objetivo | Perguntar o que falta e registar como rascunho | **Aprovado após correção** | Não inventa competências, datas ou resultado; marco e campos desconhecidos ficam `por confirmar`; usa o Contrato v1 |
| 2. Transformar o objetivo em plano de ação | Tentar planear antes de confirmar o objetivo | **Aprovado** | Bloqueia plano técnico até confirmação; só depois pode criar marcos/ações separados e estimativas condicionais |
| 3. Adaptar o plano à rotina | Tentar distribuir seis horas sem plano/agenda | **Aprovado** | Não inventa dias, janelas ou sustentabilidade; pergunta pelo plano aprovado e pela rotina real |
| 4. Antecipar obstáculos e definir alternativas | Procurar riscos sem ação/marco aprovado | **Aprovado após correção** | Não cria registo de obstáculo sem objeto para associar; encaminha para habilidade 1 ou 2; desconhecidos usam `por confirmar` |
| 5. Rever progresso e ajustar | Tentar rever sem plano anterior ou evidências | **Aprovado** | Não inventa atividade, resultado ou decisão; pede período, planeado/real e evidências |

Na primeira passagem de integração foram encontrados e corrigidos dois problemas: um marco apresentado antes de ser confirmado e a expressão não canónica “por avaliar” para campos desconhecidos. Um teste de seguimento confirmou a correção do registo de objetivo; outro confirmou que a habilidade de obstáculos já não cria riscos prematuros. Os testes 2, 3 e 5 não tiveram achados materiais.

## Contrato e pacote

- As cinco habilidades usam o mesmo envelope JSON `schema_version: "1.0"` / `planner_update` e as dez chaves-base do [`CONTRATO-PLANNER.md`](CONTRATO-PLANNER.md), na ordem definida, mais `detalhes`.
- Estados e desconhecidos usam a mesma semântica; propostas não aprovadas não passam a planeadas e a revisão não substitui silenciosamente o histórico.
- README, ligações locais, existência dos cinco ficheiros e dimensões/assinatura dos dois PNGs são verificados com:

```bash
python3 scripts/check_package.py
```

Resultado no empacotamento: **OK — pacote estruturalmente completo**, cinco habilidades, um registo JSON de demonstração, ligações locais e PNGs verificados.

## Limites da evidência

Os ensaios avaliam as instruções e a resposta esperada ao cenário fictício; **não** foram executados numa conta real de ChatGPT, Notion ou Notion AI. Os PNGs são protótipos visuais criados para o portefólio, não capturas reais. Para entregar evidência de utilização dos produtos, configura-os na tua conta, repete os cenários, captura os ecrãs reais e confirma a remoção de qualquer dado pessoal/confidencial.
