# Análise de Dados de Viagens a Serviço em 2024


🎯 Objetivo



Analisar o número de instituições e órgãos que viajaram, custo por cargo, cargos que mais e menos viajaram, duração de viagens, mês em que mais ocorreram, através de operações estatísticas, filtragens, normalização e análises de gastos com Pandas.



 🧩 Fonte dos dados



Entrei no site do Portal da Transparência e escolhi o tema "Viagens a serviço" de 2024 como objeto da minha análise. Disponível em: https://portaldatransparencia.gov.br/download-de-dados



📊 Etapas da análise:



- Importação e limpeza dos dados: li o arquivo CSV e codifiquei de maneira específica, ajustando formatos numéricos e padronizando nomes de instituições.

- Criação de métricas: calculei o valor total gasto por viagem, considerando passagens, outros gastos e devoluções.

- Exploração por cargo e órgão:

1. Identifiquei os cargos com maior proporção de viagens.

2. Agrupei os dados para descobrir os cargos com maiores gastos totais, médios e máximos.

3. Filtrei os cargos que representam mais de 1% das viagens, com destaque para técnicos, professores e auditores.

- Análise temporal:

1. Converti datas para o padrão Python e criei colunas para mês da viagem e duração em dias.

2. Descobri os meses com maior volume de viagens e os cargos com maior média de duração.

- Insights extras:

 . Identifiquei a viagem mais cara (acima de R$100 mil).

 . Quantifiquei os cargos desconhecidos na base.



🧠 Considerações finais



Em relação a gastos:



- O cargo que mais gastou, em média, em viagens foi identificado (delegado de polícia (1a classe)).

- A maior parte dos gastos em viagens não pode ser identificada pelo cargo, mas esses cargos representam 38,80% dos dados filtrados, o que demostra que a maior parte dos gastos públicos estão concentradas nessa parte da amostra, já que são responsáveis pelos maiores gastos (R$$ 1.096.413.579,93).

- A natureza do órgão ou da instituição que mais viajou coincidiu com a do cargo que mais gastou, o que corrobora com a análise anterior de que as autoridades que trabalham no setor de segurança pública são as que mais precisam viajar.

- A natureza do cargo que menos gasta (especial) não coincide com a da função que menos viajou (administrativa), o que significa que existem outras áreas do serviço público que gastam menos em suas viagens do que os funcionários da área administrativa;



Em relação a duração de viagens:



- Os funcionários públicos viajaram, em média, por 5 dias no ano;

- A viagem mais longa teve 546 dias de duração;

- O mês em que mais viagens ocorreram foi novembro;

- Os meses de outubro e setembro vêm em 2ª e 3ª lugares, respectivamente, o que pode indicar uma sazonalidade de maior atividades institucional relacionada à necessidade de viajar no 2ª semestre do ano.
