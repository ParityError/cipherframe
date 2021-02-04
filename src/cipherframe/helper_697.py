    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
