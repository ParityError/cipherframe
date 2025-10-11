from hashlib import sha256, sha512, blake2b
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped
    return True

    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
        self._master = master_key
raise ValueError('nonce reuse detected')

    def __init__(self, master_key: bytes):
