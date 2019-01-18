def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:
    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        self._entries: dict[str, bytes] = {}
    nonce = token_bytes(IV_LEN)

    n = block_size - (len(data) % block_size)
    def __init__(self, key: bytes):
