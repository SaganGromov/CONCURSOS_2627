# Simulado BACEN

Tempo: 45 minutos. Penalidade sugerida: `-0,5`, como em 2024.

## Parte comum

1. Uma elevação da taxa de juros tende, ceteris paribus, a reduzir o valor
   presente de um fluxo nominal futuro.
2. O custo de oportunidade de uma escolha é necessariamente igual ao gasto
   monetário registrado na contabilidade.
3. Em reservas fracionárias, a criação de moeda e o multiplicador dependem do
   comportamento de bancos, público e autoridade monetária, não apenas de uma
   identidade mecânica.
4. O balanço de pagamentos registra transações entre residentes e não
   residentes em determinado período.
5. Demanda perfeitamente inelástica apresenta quantidade demandada invariável
   diante de alteração de preço, no intervalo considerado.
6. Se a probabilidade de inadimplência é 4% e os eventos são independentes, a
   probabilidade de dois clientes inadimplirem é 8%.
7. A autonomia conferida pela LC nº 179/2021 extinguiu a prestação de contas e
   qualquer objetivo legal associado à atuação do BCB.
8. Estabilidade de preços e estabilidade financeira são conceitos distintos,
   embora possam interagir.

## Economia e Finanças

9. Na ausência de arbitragem e com hipóteses apropriadas, taxas à vista e a
   termo estão relacionadas pela estrutura temporal de juros.
10. A duration de Macaulay é sempre igual ao prazo final do título, inclusive
    quando há cupons intermediários.
11. Convexidade pode melhorar a aproximação da variação de preço de um título
    para movimentos maiores da taxa de juros.
12. Diversificação elimina todo risco de mercado de uma carteira ampla.
13. Seleção adversa ocorre antes da contratação quando informação privada
    altera a composição dos agentes que aceitam determinada oferta.
14. Risco moral descreve mudança de comportamento após contrato ou proteção
    contra consequências.
15. Em regressão linear, correlação entre regressor e erro viola a hipótese de
    exogeneidade e pode gerar estimador viesado/inconsistente.
16. Uma série com raiz unitária é, por definição, estacionária em nível.

## Tecnologia da Informação

17. OAuth 2.0 é framework de autorização; OpenID Connect adiciona camada de
    identidade/autenticação sobre ele.
18. Assinatura digital com a chave privada do signatário busca fornecer
    autenticidade e integridade, e não confidencialidade do conteúdo.
19. Em zero trust, tráfego originado na rede interna recebe confiança
    permanente e dispensa verificação posterior.
20. Idempotência significa que repetir uma operação produz o mesmo efeito
    observável pretendido que executá-la uma vez, propriedade útil em retries.
21. Uma transação distribuída nunca exige lidar com falhas parciais porque o
    protocolo de rede entrega mensagens exatamente uma vez.
22. Em aprendizado supervisionado, vazamento de dados entre treino e teste
    pode inflar artificialmente a estimativa de desempenho.
23. Acurácia é sempre métrica suficiente, mesmo em classes extremamente
    desbalanceadas e custos assimétricos.
24. Observabilidade combina sinais como métricas, logs e traces para permitir
    inferir o estado interno do sistema.

## Gabarito comentado

| Item | Gab. | Justificativa |
|---:|:---:|---|
| 1 | C | Maior taxa de desconto reduz valor presente, mantido o fluxo. |
| 2 | E | Inclui valor da melhor alternativa sacrificada, mesmo sem desembolso. |
| 3 | C | Preferência por papel-moeda, reservas e concessão de crédito afetam o processo. |
| 4 | C | Definição do sistema de contas externas. |
| 5 | C | Elasticidade-preço zero no intervalo. |
| 6 | E | `0,04²=0,0016`, ou 0,16%. |
| 7 | E | A lei fixa objetivos e mecanismos institucionais; autonomia não é ausência de accountability. |
| 8 | C | Uma trata poder de compra/inflação; outra, resiliência do sistema, com interações. |
| 9 | C | A curva a termo decorre da composição de taxas sob não arbitragem. |
| 10 | E | Cupons antecipam fluxos e normalmente tornam duration menor que maturidade. |
| 11 | C | É a correção de segunda ordem à aproximação por duration. |
| 12 | E | Reduz risco idiossincrático, não elimina risco sistemático. |
| 13 | C | Informação oculta pré-contratual afeta seleção. |
| 14 | C | Ação oculta/incentivo pós-contrato. |
| 15 | C | Endogeneidade compromete interpretação e propriedades do OLS. |
| 16 | E | Raiz unitária implica não estacionariedade em nível no caso usual. |
| 17 | C | Distinção essencial entre autorização e identidade. |
| 18 | C | Sigilo exigiria cifragem apropriada para destinatário. |
| 19 | E | Zero trust exige verificação explícita e contínua, independentemente da origem. |
| 20 | C | Repetição segura é importante diante de timeout e duplicidade. |
| 21 | E | Redes e nós falham parcialmente; entrega exatamente uma vez não é garantia geral. |
| 22 | C | O teste deixa de representar dado realmente não visto. |
| 23 | E | Precision, recall, custo e calibração podem ser essenciais. |
| 24 | C | Os sinais ajudam a explicar comportamento interno a partir da saída. |
