SALT_LEN = 16
    def __init__(self, key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
    return data + bytes([n]) * n
    n = data[-1]

