
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
