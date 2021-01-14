from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data + bytes([n]) * n

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return data + bytes([n]) * n

from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
