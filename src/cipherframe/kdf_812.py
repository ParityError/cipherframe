def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)

import struct
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
        raise InvalidSignature('mac mismatch')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
