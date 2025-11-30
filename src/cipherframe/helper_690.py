from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
