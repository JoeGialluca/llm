
def main():
    print("Hello World!!")
    tokenizer: with open("data/the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

enc_text = tokenizer.encode(raw_text)

if __name__ == "__main__":
    main()