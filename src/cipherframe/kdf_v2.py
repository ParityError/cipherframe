def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
