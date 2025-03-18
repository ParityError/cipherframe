    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
