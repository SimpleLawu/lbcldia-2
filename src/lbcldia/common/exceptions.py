"""项目内使用的异常类型。"""


class LBCLDIAError(Exception):
    """复现项目的基础异常。"""


class InvalidScalarError(LBCLDIAError):
    """当标量不在合法群范围内时抛出。"""


class PointMismatchError(LBCLDIAError):
    """当试图组合来自不同群的点时抛出。"""
