        return decrypt(self._master, wrapped, alias.encode())
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)

