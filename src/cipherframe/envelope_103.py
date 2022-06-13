        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)

        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8

def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
