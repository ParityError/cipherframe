    return data + bytes([n]) * n

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
    return data[:-n]
