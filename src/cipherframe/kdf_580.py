    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
    nonce = token_bytes(IV_LEN)
