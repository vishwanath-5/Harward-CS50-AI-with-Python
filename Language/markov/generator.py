# pyrefly: ignore [missing-import]
import markovify
import sys

# Read text from file
if len(sys.argv) != 2:
    sys.exit("Usage: python generator.py sample.txt")
with open(sys.argv[1]) as file:
    text = file.read()
# Train model
text_model = markovify.Text(text)
# Generate sentences
print("\n" + "-" * 50 + "\n")
for i in range(5):
    print(text_model.make_sentence())
    print()