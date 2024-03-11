nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
