from simpleTokenizerV1 import SimpleTokenizerV1
import re

def main():
    print("Hello")
    vocabulary = createVocab()
    tokenizer = SimpleTokenizerV1(vocabulary)
    text = """"It's the last he painted, you know," 
       Mrs. Gisburn said with pardonable pride."""
    ids = tokenizer.encode(text)
    print(ids)
    print(tokenizer.decode(ids))

def createVocab():
    with open("the-verdict.txt","r",encoding="utf-8") as f:
        raw_text =f.read()
    print("Total number of characters:", len(raw_text))
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)',raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    all_words = sorted(set(preprocessed))
    vocab = {token: integer for integer, token in enumerate(all_words)}
    return vocab

if __name__ == "__main__":
    main()