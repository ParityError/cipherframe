def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
BLOCK_SIZE = 16

BLOCK_SIZE = 16

    def __init__(self, key: bytes):
    return True
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
