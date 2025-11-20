# Trigram Language Model

This directory contains the full implementation of a Trigram Language Model capable of learning from text and generating new sentences based on trigram probabilities. The model includes tokenization, n-gram extraction, temperature-controlled sampling, and text generation.

## How to Run 
## 1. Install Dependencies

Make sure you have Python 3.10+ installed.

Install required packages:

    pip install -r requirements.txt
## 2. Train and Generate Text

A sample script (generate.py) is already provided in:

     ml_assignment/src/generate.py
Run it using:
  
    python ml_assignment/src/generate.py  
This will:

1. Load the example corpus from data/example_corpus.txt

2. Train the trigram model

3. Generate text and print it to the terminal

## 3. Running Tests

Pytest is included in requirements.
Run all tests with:

    pytest
You should see:

    3 passed
## 4. Using the Model in Your Own Code

Example usage:

    from ngram_model import TrigramModel

    model = TrigramModel(temperature=1.0)
    model.fit("your training text here")

    generated = model.generate(max_words=40)
    print(generated)


## Design Choices
A full explanation of model design decisions is documented in:

    evaluation.md

This includes:

1. How trigram counts are stored

2. How text is cleaned and tokenized

3. How generation and sampling are implemented

4. Additional architectural decisions
