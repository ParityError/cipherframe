from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
