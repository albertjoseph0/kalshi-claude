from __future__ import annotations

import base64
import time
from dataclasses import dataclass
from pathlib import Path

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


@dataclass(frozen=True)
class KalshiSigner:
    api_key_id: str
    private_key: rsa.RSAPrivateKey

    @staticmethod
    def from_pem(*, api_key_id: str, pem: str) -> "KalshiSigner":
        key = serialization.load_pem_private_key(pem.encode("utf-8"), password=None)
        if not isinstance(key, rsa.RSAPrivateKey):
            raise TypeError("Private key must be RSA")
        return KalshiSigner(api_key_id=api_key_id, private_key=key)

    @staticmethod
    def from_path(*, api_key_id: str, path: Path) -> "KalshiSigner":
        pem = path.read_text(encoding="utf-8")
        return KalshiSigner.from_pem(api_key_id=api_key_id, pem=pem)

    def sign(self, *, method: str, path: str, body: str = "", timestamp_ms: int | None = None) -> dict[str, str]:
        ts = int(time.time() * 1000) if timestamp_ms is None else int(timestamp_ms)
        msg = f"{ts}{method.upper()}{path}{body}".encode("utf-8")
        sig = self.private_key.sign(
            msg,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        return {
            "KALSHI-ACCESS-KEY": self.api_key_id,
            "KALSHI-ACCESS-TIMESTAMP": str(ts),
            "KALSHI-ACCESS-SIGNATURE": base64.b64encode(sig).decode("ascii"),
        }

