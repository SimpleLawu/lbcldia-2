"""基于 ``ecdsa`` 库的椭圆曲线抽象层。"""

from __future__ import annotations

from dataclasses import dataclass
from secrets import randbelow

from ecdsa import curves
from ecdsa.ellipticcurve import INFINITY, PointJacobi

from lbcldia.common.exceptions import InvalidScalarError, PointMismatchError


SECP256K1 = curves.SECP256k1
SECP256K1_ORDER = SECP256K1.order


@dataclass(frozen=True)
class ECPoint:
    """椭圆曲线上的点。

    这里对 ``ecdsa`` 的原始点对象做一层封装，便于上层协议代码直接使用
    论文里的记号和接口：点加、点减、标量乘，以及用于哈希的稳定序列化。
    """

    point: PointJacobi
    order: int

    def __add__(self, other: "ECPoint") -> "ECPoint":
        # 论文全程采用加法群记号。
        self._require_same_group(other)
        return ECPoint(self.point + other.point, self.order)

    def __sub__(self, other: "ECPoint") -> "ECPoint":
        # 点减法本质上是加上对方的逆元。
        self._require_same_group(other)
        return ECPoint(self.point + (-other.point), self.order)

    def __rmul__(self, scalar: int) -> "ECPoint":
        return self.scalar_mul(scalar)

    def scalar_mul(self, scalar: int) -> "ECPoint":
        return ECPoint(scalar * self.point, self.order)

    def is_identity(self) -> bool:
        return self.point == INFINITY

    @property
    def x(self) -> int:
        return int(self.point.x())

    @property
    def y(self) -> int:
        return int(self.point.y())

    def to_bytes(self) -> bytes:
        # 哈希输入必须确定编码，因此这里使用标准未压缩 SEC1 格式：
        # 0x04 || x || y
        width = max(1, (self.order.bit_length() + 7) // 8)
        return b"\x04" + self.x.to_bytes(width, "big") + self.y.to_bytes(width, "big")

    def _require_same_group(self, other: "ECPoint") -> None:
        if self.order != other.order:
            raise PointMismatchError("points belong to different groups")


@dataclass(frozen=True)
class ECGroup:
    """带生成元 ``P`` 的素数阶椭圆曲线群。

    当前实现固定使用 ``SECP256k1``，这样后续协议代码依赖的就是真实曲线，
    而不是前面那个教学型的代数群模拟。
    """

    order: int
    generator: ECPoint
    curve_name: str

    @classmethod
    def secp256k1(cls) -> "ECGroup":
        # ``ecdsa`` 已经提供了这条曲线的标准生成元。
        return cls(
            order=SECP256K1.order,
            generator=ECPoint(SECP256K1.generator, SECP256K1.order),
            curve_name=SECP256K1.name,
        )

    def normalize_scalar(self, scalar: int) -> int:
        # 论文中的很多公式都定义在 Z_q^* 上，因此这里排除 0。
        value = scalar % self.order
        if value == 0:
            raise InvalidScalarError("scalar must be non-zero modulo the group order")
        return value

    def random_scalar(self) -> int:
        # 用拒绝采样避免返回 0，因为论文里的密钥生成和哈希到标量步骤
        # 默认都要求结果落在非零元素集合里。
        scalar = 0
        while scalar == 0:
            scalar = randbelow(self.order)
        return scalar
