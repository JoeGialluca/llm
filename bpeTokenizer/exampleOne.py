import tiktoken

def main():
    print("Hello World!!")
    tokenizer = tiktoken.get_encoding("gpt2")
    text = (
    "Akwirw ier"
    )
    integers = tokenizer.encode(text, allowed_special={"<|endoftext|>"})
    print(integers)

    strings = tokenizer.decode(integers)
    print(strings)

if __name__ == "__main__":
    main()