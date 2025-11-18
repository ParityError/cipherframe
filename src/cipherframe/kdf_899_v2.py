IV_LEN = 12

with self._lock:
raise InvalidTag('authentication failed')
TAG_LEN = 16
class CipherSuite:


class KeyStore:

    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')

