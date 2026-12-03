# Guia de uso e configuração

Este repositório é um kit de implementação. Não está ligado a contas externas; as ações de configuração abaixo são feitas pela pessoa que o publicar.

## 1. Preparar o Planner no Notion

1. Cria cinco bases de dados: Objetivos, Marcos, Ações, Obstáculos e Revisões.
2. Usa [`notion/ESQUEMA.md`](notion/ESQUEMA.md) para definir propriedades, estados e tipos.
3. Se preferires, importa cada CSV de [`templates/`](templates/) e revê os tipos de propriedade. CSV não transporta relações Notion; acrescenta-as manualmente conforme o esquema.
4. Cria as vistas: Objetivos em curso, Próximas ações, Calendário de ações, Marcos por objetivo, Obstáculos em aberto e Revisões pendentes.
5. Usa `examples/DEMONSTRACAO.md` para inserir dados fictícios numa cópia de teste. Não uses informação pessoal no exemplo público do GitHub.

Se o Notion AI estiver disponível na tua conta, abre a página do objetivo ou do registo pertinente e cola a instrução da habilidade que pretendes usar, juntamente com o contexto mínimo necessário. Pede a resposta no Contrato do Planner v1, confirma factos, campos por confirmar e estado, e só depois copia manualmente a saída para a base certa. Não assumes que a IA cria relações, altera bases ou sincroniza o ChatGPT automaticamente.

## 2. Preparar o assistente no ChatGPT

Se os recursos da tua conta permitirem, cria um GPT personalizado ou um Project para manter instruções. A disponibilidade e os limites dos produtos dependem da conta; confirma-os na interface antes de configurar.

1. Copia o conteúdo de [`instrucoes-assistente.md`](instrucoes-assistente.md) para o campo de instruções persistentes.
2. Adiciona os cinco ficheiros de `skills/` como materiais de referência ou incorpora as instruções relevantes, conforme a interface disponível.
3. Inicia uma conversa de teste com o objetivo fictício descrito em `examples/DEMONSTRACAO.md`.
4. Valida que a resposta assinala o que está por confirmar e não transforma o prazo num resultado garantido.
5. Revê a saída e copia manualmente as decisões aprovadas para as bases do Notion.

## 3. Ativar uma habilidade

Exemplos de pedidos:

- “Ajuda-me a esclarecer e registar este objetivo: …”
- “Transforma este objetivo validado num plano de ação.”
- “Adapta este plano às horas e janelas que tenho disponíveis.”
- “Ajuda-me a antecipar obstáculos e preparar alternativas.”
- “Faz a revisão desta semana com estes resultados e evidências: …”

Se a informação necessária faltar, responde às perguntas essenciais da habilidade ou pede à IA que marque os campos como “a confirmar”. Não inventes respostas para acelerar o processo.

## 4. Ciclo recomendado

1. Clarificar o objetivo e combinar o critério de sucesso.
2. Criar marcos e ações verificáveis.
3. Reservar blocos realistas de tempo e uma versão mínima para semanas difíceis.
4. Preparar uma alternativa para os obstáculos mais prováveis.
5. Rever evidências e capacidade; escolher uma decisão e registar a próxima ação.
6. Repetir apenas a etapa que precisa de atualização — não é necessário refazer tudo se o contexto continuar válido.

## 5. O que não está implementado

Não existe sincronização Notion–ChatGPT, automação de revisão semanal, plugin, integração com Google Agenda, publicação automática ou envio de dados. O utilizador aprova alterações e atualiza o Planner manualmente. Tratar integração, agendamento e pesquisas de mercado como evolução futura, não como capacidades existentes.
