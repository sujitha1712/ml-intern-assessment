import random
import re
from collections import defaultdict

class TrigramModel:
    def __init__(self, temperature: float = 1.0):
        self.trigrams = defaultdict(list)
        self.temperature = temperature
        self.tokens = []

    def _tokenize(self, text):
        # simple tokenizer: keeps words, removes empty entries
        tokens = re.findall(r"\b\w+\b|\.", text.lower())
        return [t for t in tokens if t.strip()]

    def fit(self, text: str):
        self.tokens = self._tokenize(text)

        if len(self.tokens) < 3:
            return

        for i in range(len(self.tokens) - 2):
            key = (self.tokens[i], self.tokens[i+1])
            next_word = self.tokens[i+2]
            self.trigrams[key].append(next_word)

    def _sample(self, candidates):
        """
        Temperature-controlled sampling.
        Higher temperature = more randomness.
        """
        if not candidates:
            return None

        # convert freq list to counts
        freq = {}
        for c in candidates:
            freq[c] = freq.get(c, 0) + 1

        words = list(freq.keys())
        counts = [freq[w] for w in words]
        total = sum(counts)

        # apply temperature
        if self.temperature != 1.0:
            probs = [(c / total) ** (1 / self.temperature) for c in counts]
            s = sum(probs)
            probs = [p / s for p in probs]
        else:
            probs = [c / total for c in counts]

        return random.choices(words, probs)[0]

    def generate(self, max_words=40):
        if len(self.tokens) < 3:
            return ""

        # pick a random starting point that does not begin with punctuation
        starts = [(self.tokens[i], self.tokens[i+1]) 
                  for i in range(len(self.tokens) - 2)
                  if self.tokens[i].isalpha()]

        if not starts:
            starts = [(self.tokens[0], self.tokens[1])]

        current = random.choice(starts)
        generated = [current[0], current[1]]

        for _ in range(max_words):
            candidates = self.trigrams.get(current, [])

            if not candidates:
                break  # stop if we cannot continue

            next_word = self._sample(candidates)
            generated.append(next_word)

            current = (current[0], next_word)

        # join output with spaces
        sentence = " ".join(generated)

        # fix spacing before periods
        sentence = sentence.replace(" .", ".")

        return sentence.capitalize()
