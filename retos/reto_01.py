def count_tokens(text: str, vocab: dict[str, int]) -> list[int]:
    unk_token: int = 0

    toks: list[str] = text.lower().split()

    tok_to_id: list[int] = [vocab.get(tok, unk_token) for tok in toks]

    return tok_to_id

if __name__ == "__main__":
    vocab: dict[str, int] = {
        "<UNK>": 0,
        "hola": 1,
        "mundo": 2,
        "desde": 3,
        "python": 4,
    }

    assert count_tokens("", vocab) == [], "Cadena vacía"

    assert 0 in count_tokens("waos python", vocab), "Cadena inválida"

    assert 0 not in count_tokens("hola mundo desde python", vocab), "Cadena válida"
