    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    nonce = token_bytes(IV_LEN)
import struct
