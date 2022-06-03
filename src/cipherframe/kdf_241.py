
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
