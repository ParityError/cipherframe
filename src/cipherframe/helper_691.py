    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature

