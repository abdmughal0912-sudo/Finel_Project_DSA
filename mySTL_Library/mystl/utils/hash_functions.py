def hash_function(key):

    # If integer → return directly
    if type(key) == int:
        return key

    # If string → simple polynomial hash
    if type(key) == str:
        h = 0
        for ch in key:
            h = 31 * h + ord(ch)
        return h

    # Other types not supported
    print("Unsupported key type")
    return None


# ===== Example Usage =====
if __name__ == "__main__":
    print("Hash of 10:", hash_function(10))
    print("Hash of 'Ali':", hash_function("Ali"))