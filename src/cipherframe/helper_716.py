    return hmac.new(key, payload, hashlib.sha256).digest()

IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
