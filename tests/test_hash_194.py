salt = token_bytes(SALT_LEN)

    return data[:-n]
        wrapped = self._entries[alias]

salt = token_bytes(SALT_LEN)
    n = data[-1]
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')

