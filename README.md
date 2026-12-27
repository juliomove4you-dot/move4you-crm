# Move4you CRM · Unidade Alameda

CRM da academia: tour no tablet, painel dos consultores e área da gestão.

- `docs/`: o site publicado no GitHub Pages (Settings → Pages → branch `main`, pasta `/docs`).
- `docs/config.js`: chaves públicas do projeto Firebase.
- `docs/firestore.rules`: regras de segurança para colar no console do Firebase.
- `docs/ferramentas.html`: backup e importação de dados.
- `fonte/index-claude.html`: a versão original, que roda no Claude.
- `tools/build_site.py`: gera `docs/index.html` a partir da versão original, trocando o banco do Claude pelo Firebase.

Nenhum dado de cliente fica neste repositório. Os dados ficam no Firebase, protegidos pela conta da unidade.

Passo a passo para colocar no ar: [COMO-COLOCAR-NO-AR.md](COMO-COLOCAR-NO-AR.md).
