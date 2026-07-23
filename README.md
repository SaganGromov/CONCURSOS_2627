# CONCURSOS 2026-2027: ABIN, ANPD e BACEN

Kit aberto de preparação para os próximos concursos da Agência Brasileira de
Inteligência (ABIN), Agência Nacional de Proteção de Dados (ANPD) e Banco
Central do Brasil (BACEN).

O repositório combina:

- um **núcleo comum** de Português, Direito Administrativo, Estado,
  raciocínio quantitativo, inglês, dados e segurança da informação;
- trilhas específicas por órgão;
- editais, provas, gabaritos e padrões de resposta oficiais;
- simulados autorais comentados;
- cronogramas, registro de erros e ferramentas de correção.

> Data de corte: **23/07/2026**. Concurso muda com o edital. Antes de tomar
> qualquer decisão de inscrição, confira a página oficial indicada em
> [STATUS_EDITAIS.md](STATUS_EDITAIS.md).

## Comece aqui

1. Leia [COMO_USAR.md](COMO_USAR.md).
2. Faça o [diagnóstico comum](simulados/diagnostico-comum.md) sem consulta.
3. Escolha provisoriamente um alvo principal em
   [planejamento/decisao-de-trilha.md](planejamento/decisao-de-trilha.md).
4. Inicie o [ciclo de 24 semanas](planejamento/cronograma-24-semanas.md).
5. Registre sessões em [planejamento/tracker.csv](planejamento/tracker.csv) e
   erros em [planejamento/caderno-de-erros.csv](planejamento/caderno-de-erros.csv).
6. Reavalie pesos a cada quatro semanas e imediatamente após qualquer edital.

## Mapa do repositório

| Caminho | Conteúdo |
|---|---|
| [nucleo-comum/](nucleo-comum/) | Matriz compartilhada, método e fontes gratuitas |
| [abin/](abin/) | Oficial/Agente, inteligência, geopolítica, idiomas e TAF |
| [anpd/](anpd/) | Trilha preditiva para Especialista em Regulação de Proteção de Dados |
| [bacen/](bacen/) | Área 1 (Economia e Finanças) e Área 2 (TI) |
| [provas/](provas/) | Acervo oficial selecionado e catálogo completo |
| [simulados/](simulados/) | Objetivas, discursivas, folhas e gabaritos comentados |
| [planejamento/](planejamento/) | Ciclos, métricas e planilhas |
| [scripts/](scripts/) | Corretor Cebraspe e validações do acervo |

## Regra de prioridade

Até sair edital novo, use aproximadamente:

- **50%** do tempo no núcleo comum;
- **35%** na trilha específica do alvo principal;
- **15%** em manutenção dos outros dois alvos.

Para ANPD, que já está autorizada e deve publicar edital até dezembro de 2026,
suba temporariamente o específico para 50%. Ao sair qualquer edital, faça a
verticalização em 24 horas e substitua as apostas pela cobrança literal.

## Limites e integridade

Não há promessa de aprovação. O material melhora a execução, mas não substitui
constância, correção ativa, atualização legislativa nem análise do edital.
PDFs de terceiros permanecem com seus autores e são incluídos apenas quando
publicados oficialmente para acesso público. Material comercial não é
redistribuído. Veja [NOTICE.md](NOTICE.md).

## Comandos

```sh
make validate
python scripts/score_cebraspe.py --key CEEC --answers C_EC --wrong-penalty 1
make check-links
```

`_` representa item em branco. A penalidade foi `1` na ABIN 2018 e `0,5` no
BACEN 2024; sempre use a regra do edital em vigor.
