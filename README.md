Em termos simples, um pipeline é uma série de etapas automáticas que processam dados de um ponto A para um ponto B. A principal vantagem de um pipeline é que, uma vez configurado, ele pode ser executado repetidamente e em larga escala, sem a necessidade de intervenção manual.

1. Extração (Extract)
Nesta etapa, o pipeline se conecta à fonte de dados. A fonte pode ser um arquivo CSV, um banco de dados, uma API ou qualquer outra origem. A meta é ler os dados brutos e prepará-los para o processamento. A extração acontece no arquivo src/extract.py, que lê o arquivo raw_data.csv e o transforma em um formato que o Python entende, um DataFrame do Pandas.

2. Transformação (Transform)
Esta é a etapa mais importante. Aqui, as regras de limpeza e tratamento são aplicadas para corrigir e padronizar os dados. A ideia é garantir que os dados estejam consistentes, corretos e prontos para uso.

3. Carregamento (Load)
Na etapa final, os dados limpos são salvos em um destino de sua escolha. O destino pode ser outro arquivo, um banco de dados de produção (como o PostgreSQL) ou um sistema de análise.
O carregamento é feito em src/load.py. O script pega o DataFrame transformado e o salva em uma tabela em um banco de dados SQLite (processed_data.db), deixando-o pronto para ser consultado e usado.
