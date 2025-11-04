class StringReverser:
    def __init__(self, text):
        self.text = text

    def reverse_words(self):
        words = self.text.split()
        reversed_words = words[::-1]
        return ' '.join(reversed_words)


sentence = "Python is a powerful language"
reverser = StringReverser(sentence)
print("Original:", sentence)
print("Reversed:", reverser.reverse_words())