    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
        self._entries[alias] = wrapped
