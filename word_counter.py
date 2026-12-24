"""A beginner-friendly console text analyzer and word-frequency counter."""

import string


# Parent class: this demonstrates a simple shared method.
class Program:
    def welcome(self):
        """Print the program title."""
        print("=== TEXT DOCUMENT ANALYZER ===")


# Child class: TextAnalyzer inherits welcome() from Program.
class TextAnalyzer(Program):
    def __init__(self, text):
        """Save the original text and prepare a list of cleaned words."""
        self.text = text
        self.words = self.get_words()

    def get_words(self):
        """Return lowercase words with punctuation removed at the edges."""
        words = []
        for word in self.text.lower().split():
            word = word.strip(string.punctuation)
            if word:
                words.append(word)
        return words

    def count_words(self):
        """Return a dictionary containing each word and its frequency."""
        counts = {}
        for word in self.words:
            counts[word] = counts.get(word, 0) + 1
        return counts

    def search(self, word):
        """Return how many times a cleaned, case-insensitive word appears."""
        cleaned_word = word.strip().lower().strip(string.punctuation)
        return self.words.count(cleaned_word)

    def report(self):
        """Print a summary and the three most frequent words."""
        counts = self.count_words()

        print("Characters  :", len(self.text))
        print("Words       :", len(self.words))
        print("Unique words:", len(counts))

        if not self.words:
            print("Longest word: N/A")
            print("Top 3 words:")
            return

        print("Longest word:", max(self.words, key=len))

        # Sorting is stable, so tied counts keep first-seen order.
        top_words = sorted(counts, key=counts.get, reverse=True)
        print("Top 3 words:")
        for word in top_words[:3]:
            print(word, "#" * counts[word], counts[word])


def main():
    """Read input, run the analyzer, and handle early input termination."""
    try:
        analyzer = TextAnalyzer(input("Enter text: "))

        if not analyzer.words:
            print("Please type some text!")
            return

        analyzer.welcome()
        analyzer.report()
        search_word = input("Search word: ")
        print()
        print("Found:", analyzer.search(search_word))

    except (EOFError, KeyboardInterrupt):
        print("\nPlease type some text!")


if __name__ == "__main__":
    main()
