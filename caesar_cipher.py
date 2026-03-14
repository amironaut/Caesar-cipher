def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("Caesar Cipher")
    print("1. Encrypt")
    print("2. Decrypt")
    choice = input("Choice: ")
    text = input("Text: ")
    shift = int(input("Shift (0-25): ")) % 26

    if choice == "1":
        print(encrypt(text, shift))
    else:
        print(decrypt(text, shift))


if __name__ == "__main__":
    main()
