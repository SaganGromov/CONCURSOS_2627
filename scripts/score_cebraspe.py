#!/usr/bin/env python3
"""Score Certo/Errado exams with a configurable wrong-answer penalty."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass


VALID_KEY = {"C", "E", "-"}
VALID_ANSWER = {"C", "E", "_"}


@dataclass(frozen=True)
class Result:
    total_items: int
    valid_items: int
    correct: int
    wrong: int
    blank: int
    annulled: int
    raw_accuracy_percent: float
    attempted_accuracy_percent: float
    net_score: float
    net_percent: float
    wrong_penalty: float


def normalize(value: str) -> str:
    """Remove separators while preserving C, E, blank (_) and annulled (-)."""
    return re.sub(r"[\s,;|]+", "", value.upper())


def score(key: str, answers: str, wrong_penalty: float) -> Result:
    key = normalize(key)
    answers = normalize(answers)

    if wrong_penalty < 0:
        raise ValueError("A penalidade não pode ser negativa.")
    if len(key) != len(answers):
        raise ValueError(
            f"Gabarito e respostas têm tamanhos diferentes: {len(key)} != "
            f"{len(answers)}."
        )
    invalid_key = set(key) - VALID_KEY
    invalid_answers = set(answers) - VALID_ANSWER
    if invalid_key:
        raise ValueError(f"Símbolos inválidos no gabarito: {sorted(invalid_key)}")
    if invalid_answers:
        raise ValueError(
            f"Símbolos inválidos nas respostas: {sorted(invalid_answers)}"
        )

    correct = wrong = blank = annulled = 0
    for expected, answer in zip(key, answers):
        if expected == "-":
            annulled += 1
        elif answer == "_":
            blank += 1
        elif answer == expected:
            correct += 1
        else:
            wrong += 1

    valid = len(key) - annulled
    attempted = correct + wrong
    net = correct - wrong_penalty * wrong
    return Result(
        total_items=len(key),
        valid_items=valid,
        correct=correct,
        wrong=wrong,
        blank=blank,
        annulled=annulled,
        raw_accuracy_percent=round(100 * correct / valid, 2) if valid else 0.0,
        attempted_accuracy_percent=(
            round(100 * correct / attempted, 2) if attempted else 0.0
        ),
        net_score=round(net, 2),
        net_percent=round(100 * net / valid, 2) if valid else 0.0,
        wrong_penalty=wrong_penalty,
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Corrige itens C/E. Use _ para branco e - para anulado."
    )
    parser.add_argument("--key", required=True, help="Gabarito, por exemplo CEEC-")
    parser.add_argument(
        "--answers", required=True, help="Respostas, por exemplo C_EC_"
    )
    parser.add_argument(
        "--wrong-penalty",
        type=float,
        default=1.0,
        help="Perda por erro (ABIN 2018: 1; BACEN 2024: 0.5).",
    )
    parser.add_argument("--json", action="store_true", help="Saída em JSON.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        result = score(args.key, args.answers, args.wrong_penalty)
    except ValueError as exc:
        raise SystemExit(f"erro: {exc}") from exc

    if args.json:
        print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
        return 0

    print(f"Itens válidos:       {result.valid_items}")
    print(f"Acertos:             {result.correct}")
    print(f"Erros:               {result.wrong}")
    print(f"Brancos:             {result.blank}")
    print(f"Anulados:            {result.annulled}")
    print(f"Acurácia tentados:   {result.attempted_accuracy_percent:.2f}%")
    print(f"Nota líquida:        {result.net_score:.2f}")
    print(f"Percentual líquido:  {result.net_percent:.2f}%")
    threshold = 100 * args.wrong_penalty / (1 + args.wrong_penalty)
    print(f"Limiar teórico:      {threshold:.2f}% de confiança")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
