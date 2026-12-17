from neighbors import neighbors
from reverse_complement import reverse_complement


def frequent_words_with_mismatches_and_reverse_complements(
    text: str, k: int, d: int
) -> set[str]:
    fr = {}
    for i in range(len(text) - k + 1):
        word = text[i : i + k]
        for neighbor in neighbors(word, d):
            fr[neighbor] = fr.get(neighbor, 0) + 1

    if not fr:
        return set()

    res = {}
    for word, count in fr.items():
        rc_word = reverse_complement(word)
        score = count + fr.get(rc_word, 0)
        res[word] = score
        res[rc_word] = score

    max_res = max(res.values())
    return {word for word, count in res.items() if count == max_res}
