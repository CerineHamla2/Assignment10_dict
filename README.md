# Assignment10_dict
# Card Deck and Protein Translation

## 1. Program Descriptions

**Card Deck:**

The first part creates a standard deck of 52 cards using two nested dictionaries. `deck_by_suit` groups the cards by suit, with the 13 card values under each suit. `deck_by_value` groups the cards by value, with the four suits under each value. Both dictionaries use an empty dictionary as a placeholder for each card.

**Protein Function:**

The `Protein()` function takes an RNA sequence and returns the encoded protein as a string of one-letter amino acid codes. It starts at the first `AUG` and reads three bases at a time until it reaches a stop codon or runs out of complete codons. It also replaces `T` with `U` so the sample sequence can be used.

The function has two optional arguments. `length=True` prints the number of amino acids in the protein. `most_common=True` prints the most frequent codon among those that were translated into amino acids. If multiple codons tie, it prints the one that appeared first.

## 2. How to Run the Programs

Run the Python file in VS Code. The program prints both versions of the card deck, followed by the results for the protein sequence included in the file.

**Card Deck Examples:**

```python
print(deck_by_suit["Hearts"]["Ace"])
print(deck_by_value["Ace"]["Hearts"])
```

Both examples print `{}` because the Ace of Hearts is stored as an empty dictionary in both versions of the deck.

- I tested the Protein function using the sequence provided in the assignment. With both optional arguments turned on, it prints:

```text
Protein length: 3
Most common codon: AUG
MWG
```

## 3. Sources and Contributors

- **Sources:** lecture slides on Python dictionaries and built-in methods, and the [DNA and RNA codon tables](https://en.wikipedia.org/wiki/DNA_and_RNA_codon_tables).
- **Contributors:** Cerine
