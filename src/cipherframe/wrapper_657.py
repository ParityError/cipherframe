

    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
