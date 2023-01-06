from cryptography.exceptions import InvalidTag, InvalidSignature

nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
