import re
class SimpleTokenizerV1:
    # Depends on an already created vocabulary
    # Create two dictionaries:
    # One indexed by a string (str_to_int)
    # One indexed by integer (int_to_str)
    def __init__(self,vocab):
        # Assign vocab to str_to_inst
        self.str_to_int = vocab
        self.int_to_str = {i:s for s,i in vocab.items()}

    def encode(self,text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)',text)
        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]
        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self,ids):
        text = " ".join([self.int_to_str[i] for i in ids])

        text = re.sub(r'\s+([,.?!"()\'])',r'\1',text)
        return text

