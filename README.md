# Text Document Analyzer and Word Frequency Counter

A small Python 3 console project that analyzes text entered by the user. It counts characters, words, and unique words; finds the longest word; shows the three most frequent words; and searches for a word without case sensitivity. The project uses only Python's standard library and needs no internet connection or third-party package.

## Run the program

From this folder, run:

```bash
python3 word_counter.py
```

At the prompts, enter a line of text and then a word to search. Example:

```text
Enter text: I love Python and Python loves me
=== TEXT DOCUMENT ANALYZER ===
Characters  : 33
Words       : 7
Unique words: 6
Longest word: python
Top 3 words:
python ## 2
i # 1
love # 1
Search word: python
Found: 2
```

Words are converted to lowercase, whitespace separates words, and punctuation at the beginning or end of a word is removed. Punctuation inside a word (for example, the apostrophe in `don't`) remains. The character count includes spaces and punctuation as typed.

## Run the tests

The project includes an automated test suite using the built-in `unittest` module:

```bash
python3 -m unittest -v
```

No test framework or other package needs to be installed.

## Course concepts demonstrated

This project demonstrates more than the required three concepts:

1. **Functions, parameters, and return values:** `get_words()`, `count_words()`, and `search(word)` are small reusable methods; `main()` organizes the application.
2. **Lists, dictionaries, and string processing:** the analyzer stores cleaned words in a list and their frequencies in a dictionary, using lowercase conversion, splitting, and punctuation stripping.
3. **Input validation and exception handling:** empty or punctuation-only input receives a friendly message; early end-of-input and Ctrl+C are handled.
4. **Classes and inheritance:** `TextAnalyzer` inherits the `welcome()` method from `Program`.
5. **Testing and documentation:** `test_word_counter.py` contains automated tests, and this README provides setup, usage, and a demonstration guide.

File storage, Tkinter, databases, web frameworks, and external services are intentionally outside this project's scope.

## Short demonstration plan

1. Run the program with `I love Python and Python loves me`, then search for `python`.
2. Run it again with punctuation, for example `I love Python. Python is easy.`
3. Try blank input or punctuation-only input to show validation.
4. Explain why a list stores each word occurrence, why a dictionary stores frequencies, and how `TextAnalyzer` inherits from `Program`.
5. Run `python3 -m unittest -v` to show that the automated checks pass.

## Project files

- `word_counter.py` — console application.
- `test_word_counter.py` — automated tests.
- `docs/TSITA_PYTHON_final.pdf` — the supplied project report.
