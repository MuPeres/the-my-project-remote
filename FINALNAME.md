# Introdução
- Aqui será a introduçao do que será feito nesse arquivo .md!!!
# Capítulo 1
- Esse e o primeiro capitulo, onde foi iniciado os testes com o git
- Até aqui foi aprendido quais os estados de um arquivo no git (modified, staged e commited) e funcionamento básico
# Capítulo 2
## Skipping staging area
- Foram aprendidos comandos como o ```git commit -a -m "commit to skip staging area"```
## Detalhes do arquivo .md
- Para visualizar preview do arquivo .md basta dar ```Ctrl + Shift + V```
## Foram exploradas as mudanças que podem ser feitas no arquivo
- Alterar o nome de um arquivo localmente no git ele entende como deletar um e criar outro
- Para evitar isso, pode se alterar o nome direto pelo git através do comando ```git mv nome_velho nome_novo```
# Capítulo 3
## Adicionando remote e dando push
- Para adicionar um remote é necessário um repositório online
- O repositório online, geralmente com host no GitHub, pode ter qualquer nome
- Para adicionar remote com nome "origin" (padrão) usamos o comando ```git remote add origin https://github.com/MuPeres/```
- Agora ao dar o comando ```git push origin master``` podemos sincronizar o que se tem local com a nuvem
> É importante aprender sobre o ```git push --set-upstream origin hotfix```
# Capítulo 4
## Agora aprendendo sobre branches - kill feature
- A **branch** nada mais é que um ponteiro novo
- O próximo passo é aprender sobre merging de branches!
# REFERÊNCIAS
> Pro Git - 2nd ed.