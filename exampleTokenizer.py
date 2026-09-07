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

# Create the dictionary of tokens
def createVocab():
    # Open a file and read the contents into a single string variable.
    with open("the-verdict.txt","r",encoding="utf-8") as f:
        raw_text =f.read()
    print("Total number of characters:", len(raw_text))
    # Create a list of individual words and special characters from 
    # the string variable.
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)',raw_text)
    # Filter out spaces and newlines
    # [ what_to_add | for_each_item | only_if_this_condition_is_true ]
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    # Remove all duplicates by creatinga set, and then sort it in 
    # ascending order.
    all_words = sorted(set(preprocessed))
    all_words.extend(["<|endoftext\>","<|unk|>"])
    # Builds a vocabulary dictionary that maps every unique text token 
    # to a unique integer ID
    # Ex. 'apple':0 , "banana:1"
    vocab = {token: integer for integer, token in enumerate(all_words)}
    return vocab

if __name__ == "__main__":
    main()