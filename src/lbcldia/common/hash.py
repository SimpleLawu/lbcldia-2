"""与论文中 H1/H2/H3 记号对应的哈希辅助函数。"""

from __future__ import annotations

import hashlib
from typing import Any

from lbcldia.common.curve import ECPoint


def _serialize_part(part: Any) -> bytes:
    """把不同类型的输入稳定地序列化成字节串。"""

    if isinstance(part, bytes):
        return part
    if isinstance(part, str):
        return part.encode("utf-8")
    if isinstance(part, int):
        # 整数统一转成大端字节串后再参与哈希。
        width = max(1, (part.bit_length() + 7) // 8)
        return part.to_bytes(width, "big", signed=False)
    if isinstance(part, ECPoint):
        # 曲线点必须采用规范编码，否则 H1/H2/H3 在不同进程里可能无法复现。
        return part.to_bytes()
    return repr(part).encode("utf-8")


def hash_to_scalar(order: int, domain: str, *parts: Any) -> int:
    """带域分离地把任意输入哈希到 ``Z_q^*``。"""

    hasher = hashlib.sha256()
    hasher.update(domain.encode("ascii"))
    for part in parts:
        # 对每段输入做长度前缀，避免变长字段直接拼接带来的歧义。
        encoded = _serialize_part(part)
        hasher.update(len(encoded).to_bytes(4, "big"))
        hasher.update(encoded)

    digest = int.from_bytes(hasher.digest(), "big") % order
    # 论文要求结果位于 Z_q^*，因此极少数情况下若得到 0，就映射到 1。
    return digest or 1


def h1(order: int, identity: str, R: ECPoint, P_pub: ECPoint) -> int:
    """论文中的哈希 ``H1(ID, R, P_pub)``。"""

    return hash_to_scalar(order, "H1", identity, R, P_pub)


def h2(order: int, identity: str, filename: str, index: int, public_key: Any) -> int:
    """论文中的哈希 ``H2(ID, Fname, i, PK)``。"""

    return hash_to_scalar(order, "H2", identity, filename, index, public_key)


def h3(
    order: int,
    identity: str,
    index: int,
    U: ECPoint,
    public_key: Any,
) -> int:
    """论文中的哈希 ``H3(ID, i, U, PK)``。"""

    return hash_to_scalar(order, "H3", identity, index, U, public_key)
