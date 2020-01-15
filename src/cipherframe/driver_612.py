
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped

        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)

    def rotate(self, alias: str, new_key: bytes) -> None:
