    return True
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._master = master_key

    def rotate(self, alias: str, new_key: bytes) -> None:

    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
