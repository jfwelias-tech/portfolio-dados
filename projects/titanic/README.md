# Projeto 04 · Titanic: seu personagem sobreviveria?

[English](README.en.md) · [Embarcar no simulador](https://jfwelias-tech.github.io/portfolio-dados/projects/titanic/)

## O problema

Muita gente conhece a história do Titanic pelo clássico de James Cameron. Entre romances e tragédias, o filme recria a viagem do navio que partiu de Southampton, na Inglaterra, em 10 de abril de 1912. Com o apoio da inteligência artificial e do machine learning, podemos identificar quais características dos passageiros estiveram associadas à sobrevivência ao naufrágio?

A base do Titanic é popular entre estudantes de ciência de dados em projetos de exploração e previsão. O arquivo reúne registros de 891 passageiros. [Consultar o CSV](https://drive.google.com/file/d/1YBOVngIdbdPAarnzADnPwTjNZuvBQinO/view)

## A solução e o processo

No Google Colab, explorei idade, sexo e classe da passagem com Python e Pandas. Separei 712 registros para treino e 179 para teste, preservando a proporção de sobreviventes. Havia 177 idades ausentes. Para os gráficos, usei as 714 idades registradas. Para o modelo, preenchi as lacunas com a mediana calculada dentro de cada etapa de treino.

Comparei regressão logística e árvore de decisão nas mesmas cinco divisões do treino. A árvore, limitada a três níveis, atingiu 81,2% de acurácia média, contra 78,8% da regressão. Usei o Codex como apoio de IA para escrever e conferir o código. [Ler a análise no GitHub](Projeto_04_Titanic_Machine_Learning.ipynb) · [Abrir no Google Colab](https://colab.research.google.com/github/jfwelias-tech/portfolio-dados/blob/master/projects/titanic/Projeto_04_Titanic_Machine_Learning.ipynb)

## Resultados e visualização

A árvore acertou **137 de 179 casos no teste (76,5%)**, contra 110 da regra de sempre prever o desfecho mais frequente (61,5%). Identificou 45 dos 69 sobreviventes, com recall de 65,2% e precisão de 71,4%.

A página inclui o histograma das idades, o gráfico de pontos por sobrevivência, a matriz de confusão e a árvore de decisão. A amostra representa parte dos passageiros e algumas folhas da árvore têm poucos exemplos.

No simulador, cada embarque usa a chance estimada pela árvore para sortear o destino do personagem. Uma passageira de 12 anos na 1ª classe, por exemplo, chega a um grupo em que 127 de 133 passageiros sobreviveram. A chance dela é de 95,5% em cada embarque, mesmo que o desfecho mude de uma viagem para outra.
