# Simulados

## Ordem

1. [Diagnóstico comum](diagnostico-comum.md): 24 itens, 45 minutos.
2. [ABIN](abin.md): 20 itens, 35 minutos.
3. [ANPD](anpd.md): 20 itens, 35 minutos.
4. [BACEN](bacen.md): 24 itens, 45 minutos.
5. [Temas discursivos](temas-discursivos.md).

Faça sem consulta. Marque `C`, `E` ou `_` e anote confiança `A`, `M` ou `B`.
Depois use:

```sh
python scripts/score_cebraspe.py \
  --key CEEC \
  --answers C_EC \
  --wrong-penalty 1
```

Use `--wrong-penalty 1` para simular ABIN 2018 e `0.5` para BACEN 2024.
Estes simulados são diagnósticos curtos, não estimadores perfeitos de
classificação.
