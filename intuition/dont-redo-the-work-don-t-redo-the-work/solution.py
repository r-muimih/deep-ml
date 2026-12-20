def work_to_write(prompt_length, new_words):
    # prompt_length: how many words the prompt has
    # new_words: how many words the model writes after it, one at a time
    # return how many words' keys and values it works out in all
    if prompt_length < 0 or new_words < 0:
        raise ValueError("lengths must not be negative")
    return prompt_length + new_words
