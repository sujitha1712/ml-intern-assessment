# Evaluation

## Evaluation: Trigram Language Model – Design Summary

 This document summarizes the design choices made while implementing the Trigram Language Model. The focus is on the storage of n-gram counts, text preprocessing, generation strategy, probabilistic sampling, and other key considerations. The goal was to create a simple yet effective trigram generator suitable for educational and assessment purposes.

## 1. Storage of N-gram Counts

## The model uses:
             
             self.trigrams = defaultdict(list)

## Resoning:
    
     Each key represents a bigram (w1, w2)

1. The value is a list of all observed next words w3

2. A list was chosen instead of a dictionary of counts because:

          It simplifies sampling — frequency weighting is done by the repeated entries.
          It avoids maintaining separate count dictionaries
          It keeps the model lightweight and easy to inspect

This approach strikes a balance between simplicity and correctness, enabling frequency-based sampling without additional complexity.

## 2. Text Cleaning, Tokenization & Unknown Words
## Tokenization Method


A lightweight tokenizer is implemented:

       tokens = re.findall(r"\b\w+\b|\.", text.lower())
## Design Choices
1. Lowercasing ensures uniform vocabulary.

2. The regex extracts words and periods while ignoring other punctuation.

3. No stopword removal is done, since all words contribute to realistic trigram transitions.

4. Empty tokens are removed as a post-processing step.

## Padding or Unknown Words

1. No explicit padding (e.g., <s>, </s>) is added.
The model begins sentences using naturally occurring bigrams from the text.

2. Unknown words are not specifically handled. If a context has no continuation, generation stops naturally.

This decision helps maintain simplicity and avoids artificially altering the data distribution.

## 3. Implementation of the generate Function:

## Starting Context Selection

The generator selects a random bigram (w1, w2) that begins with a valid alphabetic word:

         starts = [(tokens[i], tokens[i+1]) for i ... if tokens[i].isalpha()]

This prevents outputs from starting with punctuation and improves readability.

If no valid start exists, the model falls back to the first two tokens.

## 4. Probabilistic Sampling

The generate function relies on _sample(), which implements temperature-controlled sampling:

## Steps

1. Convert the list of next-word candidates into frequency counts.

2. Convert frequencies into probabilities.

3. Apply temperature:

Low temperature (< 1.0):
Sharper distribution → more predictable output

High temperature (> 1.0):
Flatter distribution → more creative output

4. Use random.choices for selection.

## Why Temperature?

It provides fine-grained control over the randomness of generations, allowing the same model to behave conservatively or creatively depending on the use case.

## 5. Other Design Considerations

Stopping Condition

Generation halts when:

1. A trigram continuation does not exist

2. max_words is reached

This ensures sentences do not run indefinitely.

## Minimal Cleanup

Spacing before periods is corrected using:


     sentence.replace(" .", ".")
This small post-processing step significantly improves output quality without requiring a full grammar or punctuation system.

## Simple and Transparent Architecture

The entire model design prioritizes:

1. Readability

2. Minimal dependencies

3. Predictable behavior

4. Ease of explanation for evaluation or interviews

Each function has a clear, single purpose, making the model easy to debug and extend.

## Conclusion

The final model is a clean, well-structured trigram generator that balances simplicity with functional depth. The design choices were made to prioritize transparency, educational clarity, and alignment with classical NLP techniques. The inclusion of temperature sampling enhances the model’s expressiveness, while the straightforward data structures make it easy to extend or optimize in future iterations.