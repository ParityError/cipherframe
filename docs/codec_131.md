
tag = hmac_sha256(mac_key, ciphertext)
        self._master = master_key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
