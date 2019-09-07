    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12

    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
