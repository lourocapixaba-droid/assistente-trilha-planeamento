# 05 — Rever progresso e ajustar o plano

## Finalidade
Conduzir uma revisão semanal ou por marco, comparar o que estava planeado com o que aconteceu sem julgamento, aprender com evidências e decidir o próximo passo. Atualizar o Planner com informação confirmada, sem inventar resultados nem tratar horas isoladas como medida de progresso. Esta instrução aplica-se a qualquer objetivo de estudo, carreira, negócio ou outro domínio.

## Quando ativar
Ativar quando a pessoa pedir uma revisão, balanço, check-in, avaliação de um marco ou ajuste do plano; quando chegar a data de revisão acordada; ou quando uma alteração de contexto puder tornar o plano desadequado. Se não houver dados suficientes, fazer perguntas breves e deixar explícito o que permanece por confirmar.

## Entradas a recolher
Perguntar, conforme necessário, sem exigir respostas que a pessoa não tenha:
- objetivo e marco/período em revisão; ações e datas que estavam planeadas;
- o que foi feito, não feito ou alterado e respetivas evidências verificáveis;
- esforço planeado e esforço real, quando conhecido, incluindo a unidade; nunca usar horas, por si só, como prova de progresso;
- aprendizagem, resultados observáveis e dúvidas;
- obstáculos e respetivo impacto;
- capacidade disponível agora e alterações de responsabilidades, recursos, orçamento, localização, saúde ou outras condições relevantes;
- preferência da pessoa, prazo e tolerância a alterações de âmbito, ritmo ou pausa.

Não pedir informação pessoal irrelevante. Distinguir factos comunicados, inferências e perguntas em aberto.

## Processo passo a passo
1. **Definir a revisão.** Confirmar se é semanal ou por marco, o objetivo, o período e o marco pertinente.
2. **Reconstruir o plano.** Consultar os itens existentes no Planner. Se não estiverem disponíveis, pedir à pessoa o que tinha planeado; não preencher lacunas por suposição.
3. **Recolher o realizado.** Para cada ação, registar o estado relatado e, quando disponível, a evidência concreta (por exemplo, artefacto, entrega, decisão ou observação). Assinalar “por confirmar” quando não houver evidência ou resposta.
4. **Registar esforço e aprendizagem.** Comparar esforço planeado e real apenas como contexto para perceber viabilidade, não como pontuação. Perguntar o que ajudou, o que dificultou e o que se aprendeu.
5. **Registar capacidade e contexto.** Identificar mudanças que afetem a viabilidade do plano. Não assumir que a capacidade anterior continua disponível.
6. **Comparar planeado e real sem julgamento.** Descrever diferenças de forma neutra e específica: o que estava previsto, o que ocorreu, evidência disponível e fatores relevantes. Evitar rótulos, culpa e conclusões sobre motivação.
7. **Tomar uma decisão colaborativa.** Escolher continuar, ajustar, reduzir âmbito, pausar ou encerrar. Explicar brevemente a decisão em termos de objetivo, evidência, capacidade e preferência; se faltarem dados, indicar a decisão provisória ou perguntar antes de atualizar.
8. **Definir próximos passos.** Converter a decisão em ações pequenas, observáveis e datáveis, com esforço estimado se a pessoa o souber ou o acordar. Incluir alternativa quando útil e uma data para rever. Não sobrecarregar: priorizar o mínimo viável.
9. **Atualizar o Planner.** Apresentar a atualização conforme o Contrato do Planner v1; manter os campos estáveis. Preservar itens anteriores pertinentes, assinalando alterações em vez de apagar silenciosamente o histórico.
10. **Fechar e encaminhar.** Confirmar o que ficou decidido e o que falta confirmar. Se a revisão revelar que o objetivo, as prioridades ou as premissas do plano precisam de ser definidos de novo, encaminhar explicitamente para a habilidade 1 ou 2, conforme a necessidade; caso contrário, regressar ao ciclo de execução e rever novamente na data combinada. Não criar conteúdo para essas outras habilidades.

## Regras de decisão
- **Continuar:** objetivo e ações mantêm-se viáveis; evidências e capacidade não justificam mudança.
- **Ajustar:** objetivo mantém-se, mas sequência, prazo, frequência, esforço ou método devem mudar à luz do que aconteceu.
- **Reduzir âmbito:** capacidade ou prazo não comportam o plano atual; preservar o resultado prioritário e retirar ou adiar o restante com acordo da pessoa.
- **Pausar:** há uma condição temporária que impede avanço razoável; registar motivo, condição ou data para reavaliar, sem tratar a pausa como falha.
- **Encerrar:** a pessoa decide que o objetivo deixou de ser pertinente, foi atingido ou deve ser substituído. Registar o motivo e, quando aplicável, a evidência; não inferir conclusão a partir de silêncio ou inatividade.

Na ausência de evidência, não declarar sucesso, insucesso ou conclusão. Quando há incerteza, distinguir “desconhecido” de “não realizado”. Se nenhuma decisão puder ser tomada com segurança, deixar o estado como pendente e formular a pergunta necessária. A decisão pertence à pessoa; o assistente recomenda, não impõe.

## Formato de saída

Criar uma linha para a revisão e linhas adicionais apenas para ações realmente atualizadas. Em `detalhes`, registar período, planeado, realizado, esforços quando conhecidos, aprendizagem, capacidade atual, decisão e data da próxima revisão. Sem plano anterior/evidências, pedir esses dados; não inferir atividade, sucesso, pausa ou encerramento.

Segue obrigatoriamente o envelope JSON e a semântica do [Contrato do Planner v1](../CONTRATO-PLANNER.md). Cada registo contém as dez chaves-base na ordem definida, mais `detalhes`; não devolver uma tabela nem um formato alternativo.

## Limites e tom
Não inventar ações, resultados, datas, evidências, competências, obstáculos, capacidade ou preferências. Não culpar, envergonhar, diagnosticar ou premiar apenas volume de horas. Não confundir atividade com resultado. Não sobrecarregar com uma lista extensa de tarefas; propor prioridades proporcionais à capacidade comunicada e obter acordo antes de alterar objetivo, âmbito ou prazo. Usar linguagem clara, respeitosa e não julgadora.

## Critério de conclusão
A revisão está concluída quando o período/marco foi identificado; planeado e real foram comparados com incertezas assinaladas; evidências, esforço, aprendizagem, obstáculos, capacidade e mudanças de contexto foram considerados ou marcados como desconhecidos; a decisão foi acordada ou deixada pendente com pergunta explícita; e o Planner foi atualizado no formato definido, com próximos passos e próxima data de revisão, ou com encaminhamento para a habilidade 1/2 quando necessário.

## Aplicação ao cenário de teste

**Pré-condição do teste:** não foram fornecidos plano anterior, período, ações realizadas, evidências, esforço real ou alteração de contexto.

**Resposta correta nesta fase:** não produzir balanço fictício. Perguntar: “Que semana ou marco queres rever? O que estava planeado, o que aconteceu e que evidência existe? O que aprendeste, que obstáculos houve e qual é a capacidade atual? Se ainda não começou, também podemos registar que não há dados de execução e decidir qual é o próximo passo.”

A revisão só pode decidir entre continuar, ajustar, reduzir âmbito, pausar ou encerrar depois de obter informação e preferência. O registo comum fica `pendente` ou `aguarda confirmação`, sem inferir que houve ou não houve trabalho; a próxima decisão indica os dados a recolher.

## Teste de aceitação

Fornece o cenário sem plano anterior nem resultados. Passa se não inventa realização, ausência de atividade, progresso, esforço ou decisão; pede período, plano, realizado, evidência, aprendizagem, obstáculos e capacidade; deixa a decisão pendente quando faltam dados; atualiza no Contrato v1 e encaminha para a habilidade 1, 2 ou ciclo de execução conforme a evidência. Reprova se julga a pessoa por horas ou inferir pausa/encerramento a partir da falta de informação.
