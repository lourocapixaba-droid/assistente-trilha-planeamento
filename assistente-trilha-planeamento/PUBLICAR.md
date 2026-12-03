# Publicar no GitHub

O repositório está preparado localmente; não foi publicado por este pacote. Publica-o na tua conta para que o link final seja teu.

## 1. Extrair e rever

Extrai o ZIP `assistente-trilha-planeamento.zip` (ou usa a pasta do projeto). Abre `README.md` e verifica imagens, ligações e exemplos. Se conseguires configurar o Planner no Notion/ChatGPT, substitui os mockups por capturas reais tuas antes de apresentar o trabalho — sem expor dados pessoais ou confidenciais. Mantém a indicação de imagens ilustrativas se não as substituíres.

## 2. Criar o repositório

Na tua conta GitHub, cria um repositório com o nome legível e sem acentos:

```text
assistente-trilha-planeamento
```

Define a visibilidade como **Public**. Não seleciones opções que criem um README/LICENSE adicionais se vais enviar os ficheiros já preparados neste pacote.

## 3. Enviar os ficheiros

A partir do terminal, dentro da pasta extraída, configura o endereço do repositório com o teu nome de utilizador real:

```bash
git init -b main
git add .
git commit -m "feat: add planning assistant and reusable skills"
git remote add origin https://github.com/TEU-UTILIZADOR/assistente-trilha-planeamento.git
git push -u origin main
```

Substitui `TEU-UTILIZADOR` pelo teu utilizador GitHub. Se já inicializaste o Git ou há ficheiros existentes, verifica `git status` e `git remote -v` antes de repetir os comandos.

## 4. Verificação final

1. Abre a página principal do repositório numa janela anónima ou sessão sem login.
2. Confirma que o repositório é público e que o `README.md` aparece na página inicial.
3. Abre ambas as imagens a partir do README e verifica que nenhum link está partido.
4. Confirma que o URL partilhado tem o formato `https://github.com/TEU-UTILIZADOR/assistente-trilha-planeamento` — é o URL da raiz do repositório, não `/blob/main/README.md`.
5. Envia esse link público. Não partilhes credenciais nem tokens de acesso.
