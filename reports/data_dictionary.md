# SteamScope Analytics

## Dicionário de Dados Inicial

| Coluna               | Tipo  | O que representa                            | Relevância                  | Justificativa                                                                |
| -------------------- | ----- | ------------------------------------------- | --------------------------- | ---------------------------------------------------------------------------- |
| app_id               | int   | Identificador único do jogo na Steam        | Essencial                   | Permite identificar cada jogo sem ambiguidades                               |
| name                 | str   | Nome do jogo                                | Essencial                   | Facilita identificação e validação dos registros                             |
| release_date         | str   | Data de lançamento                          | Essencial                   | Necessária para analisar tendências ao longo do tempo                        |
| coming_soon          | bool  | Indica se o jogo ainda será lançado         | Talvez útil                 | Pode ajudar a separar jogos já disponíveis de lançamentos futuros            |
| price_usd            | float | Preço do jogo em dólares                    | Essencial                   | Necessário para análises de preço e posicionamento                           |
| is_free              | bool  | Indica se o jogo é gratuito                 | Essencial                   | Permite comparar jogos gratuitos e pagos                                     |
| discount_pct         | int   | Percentual de desconto atual                | Talvez útil                 | Pode influenciar preço e popularidade no momento da coleta                   |
| developer            | str   | Desenvolvedora do jogo                      | Talvez útil                 | Pode ser útil para análises futuras, mas não é central para o objetivo atual |
| publisher            | str   | Publicadora do jogo                         | Talvez útil                 | Pode ajudar em análises de mercado, mas não é prioridade inicial             |
| genres               | str   | Gêneros associados ao jogo                  | Essencial                   | Fundamental para identificar tendências por gênero                           |
| categories           | str   | Recursos e modos disponíveis                | Essencial                   | Permite analisar características como single-player, multiplayer e co-op     |
| tags                 | str   | Tags atribuídas ao jogo                     | Essencial                   | Ajuda a identificar características mais específicas do conteúdo             |
| platforms_win        | bool  | Disponibilidade para Windows                | Talvez útil                 | Pode ajudar em análises de plataforma                                        |
| platforms_mac        | bool  | Disponibilidade para macOS                  | Talvez útil                 | Pode ajudar em análises de plataforma                                        |
| platforms_linux      | bool  | Disponibilidade para Linux                  | Talvez útil                 | Pode ajudar em análises de plataforma                                        |
| metacritic_score     | float | Nota do jogo no Metacritic                  | Talvez útil                 | Pode indicar qualidade percebida, mas possui muitos valores ausentes         |
| recommendations      | int   | Quantidade de recomendações                 | Essencial                   | Pode funcionar como indicador de popularidade e interesse                    |
| positive_reviews     | int   | Quantidade de avaliações positivas          | Essencial                   | Fundamental para calcular recepção dos jogadores                             |
| negative_reviews     | int   | Quantidade de avaliações negativas          | Essencial                   | Necessária para calcular proporção de avaliações positivas                   |
| estimated_owners     | str   | Faixa estimada de proprietários             | Essencial                   | Importante como proxy de alcance e popularidade                              |
| avg_playtime_forever | int   | Tempo médio total de jogo                   | Essencial                   | Indicador importante de engajamento                                          |
| avg_playtime_2weeks  | int   | Tempo médio jogado nas últimas duas semanas | Essencial                   | Ajuda a medir engajamento recente                                            |
| median_playtime      | int   | Mediana do tempo de jogo                    | Essencial                   | Representa melhor o comportamento típico quando existem valores extremos     |
| peak_ccu             | int   | Maior número de jogadores simultâneos       | Essencial                   | Forte indicador de popularidade e atividade                                  |
| required_age         | int   | Idade mínima indicada                       | Provavelmente desnecessária | Não responde diretamente às perguntas principais                             |
| dlc_count            | int   | Quantidade de DLCs                          | Talvez útil                 | Pode representar estratégia de monetização ou longevidade                    |
| achievements         | int   | Quantidade de conquistas                    | Talvez útil                 | Pode estar relacionada à estrutura ou profundidade do jogo                   |
| short_description    | str   | Descrição curta do jogo                     | Provavelmente desnecessária | Texto livre e não necessário para as análises iniciais                       |
| header_image         | str   | URL da imagem de capa                       | Provavelmente desnecessária | Não contribui diretamente para as perguntas de negócio                       |
