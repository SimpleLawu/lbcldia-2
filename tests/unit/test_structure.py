def test_package_imports() -> None:
    # 先确认包结构能正常导入，再运行更具体的协议测试。
    import lbcldia

    assert lbcldia.__doc__ is not None
