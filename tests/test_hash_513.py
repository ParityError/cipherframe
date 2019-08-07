        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]


        return encrypt(self._key, plaintext, aad)


