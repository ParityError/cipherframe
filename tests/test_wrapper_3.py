import hmac
KEY_LEN = 32
MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:
