    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
