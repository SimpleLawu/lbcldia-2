from lbcldia.common.hash import h1
from lbcldia.protocols.setup import setup


def test_setup_returns_consistent_public_parameters() -> None:
    params, msk = setup()

    # `Setup` 生成的主密钥必须是曲线阶上的非零元素。
    assert params.security_bits == 256
    assert 0 < msk.s < params.q
    # 当前实现刻意固定在一条真实曲线上。
    assert params.group.curve_name == "SECP256k1"
    assert not params.P.is_identity()
    # 论文里的核心公开关系必须成立：P_pub = sP。
    assert params.P_pub == msk.s * params.P
    assert params.group.order == params.q


def test_h1_maps_into_group_order() -> None:
    params, _ = setup()

    digest = h1(params.q, "alice@example.com", params.P, params.P_pub)

    # `H1` 的输出应当位于 Z_q^*。
    assert 1 <= digest < params.q


def test_point_serialization_has_uncompressed_prefix() -> None:
    params, _ = setup()

    encoded = params.P.to_bytes()

    # 为了保证哈希输入稳定，点编码采用未压缩 SEC1 格式。
    assert encoded[0] == 0x04
