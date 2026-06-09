from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    # 让测试在不执行 editable install 的情况下也能直接导入 src 下的包。
    sys.path.insert(0, str(SRC))
