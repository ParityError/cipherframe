def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

