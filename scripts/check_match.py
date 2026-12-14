"""Script rápido para testar a leitura de uma partida na Etapa 1.

Como usar no terminal:
    python scripts/check_match.py [match_id]

Se você não passar um ID, ele cai no jogo padrão de exemplo.
"""

import sys
from pathlib import Path

# Garante que a raiz do projeto entre no caminho de importação quando o script
# é executado direto de dentro de scripts/.
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.data import EXAMPLE_MATCH_ID, get_match_data  # noqa: E402


def _parse_match_id(argv: list[str]) -> int:
    if len(argv) <= 1:
        return EXAMPLE_MATCH_ID

    raw_id = argv[1]
    try:
        return int(raw_id)
    except ValueError as exc:
        raise SystemExit(
            f"ID de partida inválido ('{raw_id}'): informe um número inteiro."
        ) from exc


def main() -> None:
    match_id = _parse_match_id(sys.argv)
    data = get_match_data(match_id)

    confronto = " x ".join(data["teams"]) if data["teams"] else "Times não informados"
    print(f"Partida {data['match_id']}: {confronto}")
    print(f"Total de eventos brutos: {data['total_events']}")

    preview_cols = [col for col in ["minute", "type", "team", "player"] if col in data["events"]]
    if preview_cols:
        print("\nPrimeiros eventos:")
        print(data["events"][preview_cols].head(10).to_string(index=False))


if __name__ == "__main__":
    main()