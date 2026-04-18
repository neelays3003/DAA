# Make both numbers equal length by adding leading zeros
def make_equal_length(x, y):
    len1 = len(x)
    len2 = len(y)

    if len1 < len2:
        x = '0' * (len2 - len1) + x
    elif len2 < len1:
        y = '0' * (len1 - len2) + y
    return x, y, max(len1, len2)

# Add two large decimal numbers (string-based)
def add_strings(a, b):
    a, b, _ = make_equal_length(a, b)
    carry = 0
    result = ""
    for i in range(len(a) - 1, -1, -1):
        summation = int(a[i]) + int(b[i]) + carry
        result = str(summation % 10) + result
        carry = summation // 10
    if carry:
        result = str(carry) + result
    return result

# Subtract b from a (assuming a >= b)
def subtract_strings(a, b):
    a, b, _ = make_equal_length(a, b)
    borrow = 0
    result = ""

    for i in range(len(a) - 1, -1, -1):
        diff = int(a[i]) - int(b[i]) - borrow

        if diff < 0:
            diff += 10
            borrow = 1
        else:
            borrow = 0

        result = str(diff) + result

    result = result.lstrip('0')
    return result if result else "0"

# Multiply by 10^power (append zeros)
def multiply_by_power(num, power):
    return num + '0' * power

# Main Karatsuba function
def karatsuba(X, Y):
    X, Y, n = make_equal_length(X, Y)

    # Base case
    if n == 1:
        return str(int(X) * int(Y))

    mid = n // 2

    # Split numbers
    XL = X[:mid]
    XR = X[mid:]
    YL = Y[:mid]
    YR = Y[mid:]

    # Recursive multiplications
    a = karatsuba(XL, YL)
    b = karatsuba(XR, YR)
    c = add_strings(XL, XR)
    d = add_strings(YL, YR)
    e = karatsuba(c, d)

    # Karatsuba middle term
    middle = subtract_strings(subtract_strings(e, a), b)

    # Final combination
    return add_strings(
        add_strings(
            multiply_by_power(a, 2 * (n - mid)),
            multiply_by_power(middle, (n - mid))
        ),
        b   
    )

# USER INPUT SECTION
if __name__ == "__main__":
    print("Karatsuba Algorithm \n")
    X = input("Enter first large number (15+ digits): ").strip()
    Y = input("Enter second large number (15+ digits): ").strip()

    result = karatsuba(X, Y)

    print("\nKaratsuba Product:")
    print(result)

    # Verification
    print("\nVerification using Python built-in multiplication:")
    print(str(int(X) * int(Y)))