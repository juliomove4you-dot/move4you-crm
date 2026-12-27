# Move4you CRM: como funciona o site

- **Endereço:** https://juliomove4you-dot.github.io/move4you-crm/
- **Hospedagem:** GitHub Pages, gratuito. O site sai da pasta `docs/` deste repositório.
- **Banco de dados e login:** Firebase, projeto `move4you-crm-19689`, plano gratuito Spark, em São Paulo.

## Acesso
- **Conta da unidade:** cada aparelho entra uma vez com o e-mail e a senha dela. O e-mail e a senha ficam com a gestão e **não** estão neste repositório.
- **PIN:** depois disso, cada pessoa usa o próprio PIN, como antes.
- **Novas contas:** a criação de contas pela internet está desligada.
- **Regras do banco** (`docs/firestore.rules`): só a conta da unidade lê e grava. Quem abre o link sem a senha não vê nenhum dado.

## Backup
- Em https://juliomove4you-dot.github.io/move4you-crm/ferramentas.html dá para **baixar um backup** de todos os dados e **importar** um backup.
- Recomendado: baixar uma vez por semana e guardar em lugar seguro. O arquivo tem nomes e telefones de clientes, então **nunca** coloque esse arquivo neste repositório.

## Trocar a senha da unidade
No console do Firebase:
1. Abra **Authentication → Usuários**.
2. Nos três pontinhos ao lado da conta, escolha **Redefinir senha**.
3. Depois, entre de novo em cada aparelho com a senha nova.

## Atualizar o CRM
- A versão original fica em `fonte/index-claude.html`.
- O comando `python3 tools/build_site.py` gera `docs/index.html`.
- Ao enviar para a branch `main`, o GitHub publica sozinho em 1 a 2 minutos.

## O que é diferente da versão do Claude
- **Feedback IA:** não gera o texto automaticamente. A gestão escreve e aprova à mão.
