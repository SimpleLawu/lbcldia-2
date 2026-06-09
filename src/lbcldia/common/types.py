"""复现项目里使用的数据类型容器。"""

from __future__ import annotations

from dataclasses import dataclass

from lbcldia.common.curve import ECGroup, ECPoint


@dataclass(frozen=True)
class MasterSecretKey:
    """KGC 主密钥。

    论文里把这个值记作 ``s``。
    """

    s: int


@dataclass(frozen=True)
class PublicParameters:
    """`Setup` 输出的公开参数。

    这里对应论文中的公开元组 ``{q, G, P, P_pub, H1, H2, H3}``。
    其中哈希函数以代码形式存在，不直接存进这个数据类，其余部分则显式保存。
    """

    security_bits: int
    q: int
    group: ECGroup
    P: ECPoint
    P_pub: ECPoint


@dataclass(frozen=True)
class PartialSecretKey:
    """KGC 生成的部分私钥。

    论文里记作 ``PSK = (d, R)``。
    """

    d: int
    R: ECPoint


@dataclass(frozen=True)
class UserSecretKey:
    """用户私钥。

    论文中定义为 ``SK = (x, d)``。
    """

    x: int
    d: int


@dataclass(frozen=True)
class UserPublicKey:
    """用户公钥。

    论文中定义为 ``PK = (X, R)``。
    """

    X: ECPoint
    R: ECPoint
