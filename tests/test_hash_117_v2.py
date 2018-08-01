
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16


key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
