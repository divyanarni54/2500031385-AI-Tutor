
# Byte Pair Tokenization using pre-trained GPT-2 tokenizer

from transformers import AutoTokenizer
from collections import Counter

# Load GPT-2 tokenizer
tokenizer = AutoTokenizer.from_pretrained("gpt2")

# Get input sentence
text = input("Enter a sentence: ") or "I love learning python"

# Tokenization
tokens = tokenizer.tokenize(text)

# Convert tokens into IDs
token_ids = tokenizer.convert_tokens_to_ids(tokens)

# Display results
print("Tokens:", tokens)
print("Token IDs:", token_ids)
print("Original text:", text)
print("BPE tokenized text:", tokens)
print("Token IDs:", token_ids)
print("Length of tokens:", len(tokens))
