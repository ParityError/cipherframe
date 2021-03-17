            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
        self._entries[alias] = wrapped

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
    if not compare_digest(actual, expected):
