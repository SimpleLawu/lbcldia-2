"""`Setup` 算法实现。"""

from __future__ import annotations

from lbcldia.common.curve import ECGroup, SECP256K1_ORDER
from lbcldia.common.types import MasterSecretKey, PublicParameters


def setup(security_bits: int = 256, order: int = SECP256K1_ORDER) -> tuple[PublicParameters, MasterSecretKey]:
    """实现论文中的 ``Setup(k)`` 算法。

    对应论文里的步骤：
    1. 生成素数阶加法群 ``G`` 及其生成元 ``P``；
    2. 随机选取 KGC 主密钥 ``s``；
    3. 计算公开系统点 ``P_pub = sP``；
    4. 发布公开参数 ``params = {q, G, P, P_pub, H1, H2, H3}``。

    当前实现基于 ``ecdsa`` 库提供的真实 ``SECP256k1`` 曲线。
    """

    if order != SECP256K1_ORDER:
        raise ValueError("the current implementation only supports SECP256k1")

    # ``G`` 和生成元 ``P`` 直接来自具体的椭圆曲线库。
    group = ECGroup.secp256k1()
    # ``s`` 是论文中的 KGC 主密钥。
    s = group.random_scalar()
    P = group.generator
    # ``P_pub = sP`` 是发布给所有用户的系统公开点。
    P_pub = s * P

    params = PublicParameters(
        security_bits=security_bits,
        q=order,
        group=group,
        P=P,
        P_pub=P_pub,
    )
    # 主密钥单独保存，后续建模 KGC 行为时更清晰，也不会把 ``s`` 混进公开参数。
    msk = MasterSecretKey(s=s)
    return params, msk
