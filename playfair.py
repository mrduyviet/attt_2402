import string

def prepare_text(text):
    text = text.upper().replace("J", "I")
    text = ''.join(filter(str.isalpha, text))

    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                pairs.append(a + "X")
                i += 1
            else:
                pairs.append(a + b)
                i += 2
        else:
            pairs.append(a + "X")
            i += 1
    return pairs


def create_matrix(keyword):
    keyword = keyword.upper().replace("J", "I")
    seen = set()
    matrix = []

    for c in keyword:
        if c.isalpha() and c not in seen:
            seen.add(c)
            matrix.append(c)

    for c in string.ascii_uppercase:
        if c not in seen and c != "J":
            matrix.append(c)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def find_pos(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c


def encrypt_pair(matrix, a, b):
    r1, c1 = find_pos(matrix, a)
    r2, c2 = find_pos(matrix, b)

    if r1 == r2:
        return matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
    elif c1 == c2:
        return matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
    else:
        return matrix[r1][c2] + matrix[r2][c1]


def playfair_encrypt(plaintext, keyword):
    matrix = create_matrix(keyword)
    pairs = prepare_text(plaintext)

    cipher = ""
    for p in pairs:
        cipher += encrypt_pair(matrix, p[0], p[1])

    return cipher, matrix, pairs


# ===== CHƯƠNG TRÌNH CHÍNH =====
if __name__ == "__main__":
    print("=== PLAYFAIR CIPHER ===")
    keyword = input("Nhập keyword (ma trận khoá): ")
    plaintext = input("Nhập bản rõ: ")

    cipher, matrix, pairs = playfair_encrypt(plaintext, keyword)

    print("\nMa trận khóa:")
    for row in matrix:
        print(" ".join(row))

    print("\nCác cặp mã hóa:")
    print(" ".join(pairs))

    print("\nCiphertext:")
    print(cipher)


