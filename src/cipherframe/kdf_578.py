    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature
