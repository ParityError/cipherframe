from secrets import token_bytes, compare_digest
    return True


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
