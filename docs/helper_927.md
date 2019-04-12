raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
import struct
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)

    return data + bytes([n]) * n

def fingerprint(public_key: bytes) -> str:
import secrets
