# Move4you CRM como site (100% gratuito)

- **Site:** GitHub Pages, gratuito.
- **Banco de dados e login da unidade:** Firebase do Google, plano gratuito "Spark", sem cartão de crédito.

Para uma academia, o limite gratuito do Firebase sobra: 50 mil leituras e 20 mil gravações por dia, e 1 GB de dados.

---

## Parte 1: Firebase (você faz, uns 10 minutos)

### 1. Criar o projeto
1. Entre em https://console.firebase.google.com com a conta Google da academia.
2. Clique em **Criar um projeto** e dê o nome `move4you-crm`.
3. Quando perguntar sobre o **Google Analytics**, desative. Não é necessário.
4. Clique em **Criar projeto**.

### 2. Ligar o banco de dados
1. No menu da esquerda, abra **Criação → Firestore Database** e clique em **Criar banco de dados**.
2. Em localização, escolha **southamerica-east1 (São Paulo)**.
3. Escolha **Iniciar no modo de produção** e clique em **Criar**.

### 3. Ligar o login e criar a conta da unidade
1. No menu, abra **Criação → Authentication** e clique em **Vamos começar**.
2. Em **Método de login**, escolha **E-mail/senha**, ative a primeira chave e salve.
3. Na aba **Usuários**, clique em **Adicionar usuário**.
   - Use um e-mail da academia, por exemplo `crm.alameda@gmail.com`.
   - Crie uma senha forte.
4. Esse é o **acesso da unidade**: cada tablet ou celular entra uma vez com ele. Depois, cada pessoa usa o próprio PIN, como hoje.
5. Na aba **Configurações → Ações do usuário**, desmarque **Ativar criação (inscrição)**. Assim ninguém consegue criar outra conta.

### 4. Pegar as chaves do site
1. Clique na engrenagem (⚙) ao lado de "Visão geral do projeto" e abra **Configurações do projeto**.
2. Em "Seus apps", clique no ícone **</>** (Web).
3. Em apelido, escreva `crm` e clique em **Registrar app**. Não marque "Firebase Hosting".
4. Vai aparecer um bloco `const firebaseConfig = { apiKey: "...", ... }`.
5. **Copie esse bloco e me mande.** Essas chaves não são senha: elas ficam visíveis no próprio site, e quem protege os dados é a regra de segurança do passo 5.

### 5. Regras de segurança (eu preparo, você cola)
1. Me mande também o **e-mail da unidade** que você criou no passo 3.
2. Eu te devolvo o texto das regras.
3. Você cola em **Firestore Database → Regras** e clica em **Publicar**.

Com essas regras, só quem entrar com a conta da unidade lê ou grava os dados. Quem abrir o link sem a senha não vê nada.

---

## Parte 2: GitHub (eu faço a maior parte)

1. Crie uma conta gratuita em https://github.com, se ainda não tiver.
2. Eu te mando um botão para criar o repositório `move4you-crm`. **Precisa ser público**, porque o GitHub Pages gratuito só funciona assim.
   - O código fica visível, mas **nenhum dado de cliente vai para o GitHub**. Os dados ficam só no Firebase, protegidos pela senha da unidade.
3. Eu envio os arquivos do site para o repositório.
4. Você liga o site, uma vez:
   - No repositório, abra **Settings → Pages**.
   - Em "Branch", escolha `main` e a pasta `/docs`.
   - Clique em **Save**.
5. Em 1 a 2 minutos o site fica no ar em `https://SEU-USUARIO.github.io/move4you-crm/`.

---

## Parte 3: levar os dados do Claude para o site

1. No dia da troca, me avise. Eu gero um arquivo de backup com os dados atuais do CRM: equipe com os PINs, clientes, agenda, cobranças, caixa e o resto.
2. Você abre `https://SEU-USUARIO.github.io/move4you-crm/ferramentas.html`, entra com a conta da unidade e usa **Importar backup**.
3. A partir daí, todos passam a usar só o link do site. O artifact do Claude para de ser usado, para os dados não ficarem divididos em dois lugares.

**Backup:** na mesma página de ferramentas, o botão **Baixar backup** gera uma cópia de tudo quando você quiser. Recomendo baixar uma vez por semana.

---

## O que muda em relação à versão do Claude

- **Primeiro acesso em cada aparelho:** pede o e-mail e a senha da unidade, uma única vez. O resto continua igual: PIN de cada um, modo tablet, Kommo, premiação.
- **Funciona offline:** se a internet cair, continua funcionando e sincroniza quando ela voltar.
- **Feedback IA:** **não gera o texto sozinho** no site, porque a IA do Claude só existe dentro do Claude, e usar uma IA no site é pago. Você continua escrevendo e aprovando o feedback à mão na mesma tela.
- **Tablet como aplicativo:** dá para "Adicionar à tela inicial" no tablet, e o CRM abre como aplicativo.
