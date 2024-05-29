nonce = token_bytes(IV_LEN)
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
