import math

def importance(times_in_doc, docs_with_word, total_docs):
    # times_in_doc: how often this document uses the word
    # docs_with_word: how many documents in the library use it
    # total_docs: how many documents the library has
    # return how important the word is to this document
    if total_docs <= 0:
        raise ValueError("total_docs must be positive")
    if times_in_doc < 0 or docs_with_word < 0 or docs_with_word > total_docs:
        raise ValueError("counts must be non-negative and docs_with_word at most total_docs")
    if times_in_doc == 0 or docs_with_word == 0:
        return 0.0  # the document doesn't use the word, so it can't be about it
    rarity = math.log(total_docs / docs_with_word)
    return times_in_doc * rarity
