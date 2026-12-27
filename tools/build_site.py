"""Gera docs/index.html a partir de fonte/index-claude.html (a versão do Claude), trocando o banco do Claude pelo Firebase."""
import pathlib,sys
R=pathlib.Path(__file__).resolve().parent.parent
s=(R/'fonte/index-claude.html').read_text()
shim=(R/'tools/firebase-shim.html').read_text();gate=(R/'tools/firebase-gate.html').read_text()
a='<script>\n{\n'
assert s.count(a)==1,'marcador do script principal não encontrado'
s=s.replace(a,shim+a,1)
i=s.index('<body');j=s.index('>',i)+1
s=s[:j]+'\n'+gate+s[j:]
s=s.replace('<head>','<head>\n<meta name="robots" content="noindex,nofollow">\n<link rel="manifest" href="manifest.json">',1)
(R/'docs/index.html').write_text(s);print('docs/index.html gerado',len(s),'bytes')
