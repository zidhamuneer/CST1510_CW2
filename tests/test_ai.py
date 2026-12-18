
import pandas as pd
from app_model.ai import build_data_summary


def test_build_data_summary():
    df = pd.DataFrame({
        "country": ["UAE", "India"],
        "cases": [100, 200]
    })

    summary = build_data_summary(df)

    assert "2 rows" in summary
    assert "country" in summary
    assert "cases" in summary
