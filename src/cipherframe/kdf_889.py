raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if n == 0 or n > BLOCK_SIZE:

    def store(self, alias: str, key: bytes) -> None:

