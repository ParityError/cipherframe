
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
