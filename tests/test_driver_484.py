
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16

        if len(key) != KEY_LEN:



MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
