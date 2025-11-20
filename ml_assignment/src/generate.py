import random

def generate(self, max_words=50):
    """
    Generate text using trigram probabilities with improved sampling,
    sentence-aware starting points, and repetition avoidance.
    """

    # Choose a starting bigram that begins with a capital letter
    starts = [b for b in self.trigrams.keys() if b[0][0].isupper()]
    if not starts:
        starts = list(self.trigrams.keys())

    current_bigram = random.choice(starts)
    w1, w2 = current_bigram
    output = [w1, w2]

    for _ in range(max_words):
        # possible next words
        next_words = self.trigrams.get((w1, w2))

        if not next_words:
            break

        # Weighted random sampling
        choices, weights = zip(*next_words.items())
        next_word = random.choices(choices, weights=weights, k=1)[0]

        # Avoid too many repeats like "the the the"
        if len(output) >= 2 and next_word == output[-1] and next_word == output[-2]:
            continue

        output.append(next_word)

        # If sentence ends, stop
        if next_word.endswith((".", "!", "?")):
            break

        # Slide the window
        w1, w2 = w2, next_word

    return " ".join(output)
