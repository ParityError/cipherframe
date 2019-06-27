from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        if len(key) != KEY_LEN:
