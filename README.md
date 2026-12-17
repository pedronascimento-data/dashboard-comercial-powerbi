# Dashboard Comercial — Power BI

Mini-case de inteligência comercial para acompanhar o desempenho de uma equipe de vendas frente às metas mensais. Os dados são **inteiramente fictícios** e não representam qualquer empresa real.

## Perguntas de negócio

- A equipe atingiu a meta de faturamento líquido?
- Quais representantes e competências exigem atenção?
- Como devoluções e ticket médio afetam a leitura do desempenho?

## Evidências disponíveis

| Artefato | Finalidade |
|---|---|
| [Base sintética](dados/comercial_mensal.csv) | 12 registros: quatro representantes em três meses |
| [Medidas DAX](powerbi/medidas.dax) | Nove indicadores comerciais |
| [Validação reproduzível](testes/validar.py) | Conferência de chaves, integridade e totais com Python |

## Resultados de referência

Valores obtidos da agregação da base sintética completa:

| Indicador | Resultado |
|---|---:|
| Meta | R$ 809.000,00 |
| Faturamento bruto | R$ 862.500,00 |
| Devoluções | R$ 19.500,00 |
| Faturamento líquido | R$ 843.000,00 |
| Atingimento | 104,20% |
| Pedidos | 843 |
| Ticket médio | R$ 1.000,00 |

## Como reproduzir no Power BI Desktop

1. Importe o CSV e nomeie a tabela `Comercial`.
2. Defina `competencia` e `representante` como texto; os demais campos como número inteiro (valores monetários em BRL).
3. Crie individualmente as medidas do arquivo DAX. Formate atingimento e taxa de devolução como percentual e valores financeiros como moeda.
4. Configure cartões para líquido, meta, atingimento e ticket; use competências no eixo de tendência e representantes como eixo de comparação.
5. Compare os resultados totais com a tabela acima; execute a validação de referência com `python testes/validar.py`.

O grão é **um registro por representante e mês**. Assim, os valores e as contagens de pedidos são aditivos. Não há dados transacionais nem clientes individuais nesta base.

## Status

Base sintética, regras de negócio, medidas propostas e script de conferência disponíveis. A montagem e validação do relatório no Power BI Desktop ainda são pendentes; não há arquivo PBIX nem dashboard publicado.

Para um case mais completo, consulte [Atlas Distribuidora Analytics](https://github.com/pedronascimento-data/atlas-distribuidora-analytics).
