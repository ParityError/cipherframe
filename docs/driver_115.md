nonce = token_bytes(IV_LEN)

DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)

raise InvalidTag('authentication failed')
