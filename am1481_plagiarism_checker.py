import io
import tokenize
import keyword
import builtins
from difflib import SequenceMatcher

def tokenise_code(code: str) -> list:
    tokens = tokenize.generate_tokens(
        io.StringIO(code).readline
    )

    return list(tokens)

def normalise_tokens(tokens: list) -> list:
    normalised = []
    identifiers = {}

    for token in tokens:

        #Ignore unnecessary tokens
        if token.type in (
            tokenize.COMMENT,
            tokenize.NL,
            tokenize.ENDMARKER
        ):
            continue

        #Normalise identifiers
        if token.type == tokenize.NAME:
            if keyword.iskeyword(token.string) or token.string in vars(builtins):
                normalised.append(token.string)

            else:
                if token.string not in identifiers:
                    identifiers[token.string] = f"ID_{len(identifiers)}"

                normalised.append(identifiers[token.string])

        #Normalise structural tokens
        elif token.type in (
            tokenize.INDENT,
            tokenize.DEDENT,
            tokenize.NEWLINE
        ):
            normalised.append(tokenize.tok_name[token.type])

        # Retain all other token values
        else:
            normalised.append(token.string)

    return normalised


def calculate_similarity(tokens_a: list, tokens_b: list) -> float:

    if not tokens_a or not tokens_b:
        return 0.0

    forward = SequenceMatcher(None, tokens_a, tokens_b, autojunk=False).ratio()
    backward = SequenceMatcher(None, tokens_b, tokens_a, autojunk=False).ratio()
    similarity = (forward + backward) / 2 #For consistency

    return round(similarity * 100, 2)

def calculate_threshold(standardisation: float) -> float:
    if not 0 <= standardisation <= 1:
        raise ValueError(
            "Standardisation must be between 0 and 1"
        )
    return 75 + (25 * standardisation)

def check_plagiarism(code_a: str,code_b: str,standardisation: float) -> dict:

    threshold = calculate_threshold(standardisation)

    tokens_a = normalise_tokens(tokenise_code(code_a))
    tokens_b = normalise_tokens(tokenise_code(code_b))

    similarity = calculate_similarity(tokens_a, tokens_b)

    return {
        "similarity": similarity,
        "standardisation": standardisation,
        "threshold": threshold,
        "flagged": similarity >= threshold
    }

def main():

    code_a = """
    x = 5
    y = 10
    print(x + y)
    """

    code_b = """
    a = 5
    b = 10
    print(a * b)
    """

    standardisation = 0.8

    result = check_plagiarism(
        code_a,
        code_b,
        standardisation
    )

    print(f"Similarity: {result['similarity']}%")
    print(f"Standardisation: {result['standardisation']}")
    print(f"Threshold: {result['threshold']}%")
    print(f"Flagged: {result['flagged']}")


if __name__ == "__main__":
    main()