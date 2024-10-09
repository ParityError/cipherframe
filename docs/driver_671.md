def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)

        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)
