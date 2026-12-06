import hashlib

def generate_hash(text):
    text_bytes = text.encode("utf-8")
    digest = hashlib.sha256(text_bytes).hexdigest()
    return digest

def compare_texts(text1, text2):
    hash1 = generate_hash(text1)
    hash2 = generate_hash(text2)

    print("\nFirst text hash:")
    print(hash1)

    print("\nSecond text hash:")
    print(hash2)

    if hash1 == hash2:
        print("\nThe texts are identical.")
    else:
        print("\nThe texts are different.")

def main():
    while True:
        print("\n===== SHA-256 PROJECT =====")
        print("1. Generate hash")
        print("2. Compare two texts(avalanche)2")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            text = input("Enter your text: ")
            print("\nSHA-256 Hash:")
            print(generate_hash(text))

        elif choice == "2":
            text1 = input("Enter first text: ")
            text2 = input("Enter second text: ")
            compare_texts(text1, text2)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()