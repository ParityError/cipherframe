def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
import struct
        if len(key) != KEY_LEN:
        self.store(alias, new_key)

    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
