
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

IV_LEN = 12
    n = data[-1]
class KeyStore:
SALT_LEN = 16
    return data + bytes([n]) * n
