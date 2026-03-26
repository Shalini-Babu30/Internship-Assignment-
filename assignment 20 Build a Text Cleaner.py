import string
stopwords = ["is", "the", "and", "a", "to", "in", "of", "it"]
text = input("Enter a sentence: ")
text = text.lower()
text = text.translate(str.maketrans("", "", string.punctuation))
words = text.split()
cleaned_words = [word for word in words if word not in stopwords]
cleaned_text = " ".join(cleaned_words)
print("Cleaned Text:", cleaned_text)
