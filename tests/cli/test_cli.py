import datetime as dt
import json
import re

from typer.testing import CliRunner

from pyomie import cli
from pyomie.cli import app
from pyomie.model import OMIEResults

runner = CliRunner()


def test_help():
    """The help message includes the CLI name."""
    res = runner.invoke(app, ["--help"])
    assert res.exit_code == 0

    help_text = res.stdout
    assert re.search(r"Fetch the OMIE spot price data", help_text)


def test_spot_runs_without_current_event_loop(monkeypatch):
    """The CLI must not rely on an implicit event loop (removed in Python 3.14)."""
    requested_dates = []

    async def fake_spot_price(session, market_date):
        requested_dates.append(market_date)
        return OMIEResults(
            updated_at=dt.datetime(2025, 12, 1),
            market_date=market_date,
            contents={"foo": 1},
            raw="raw,csv",
        )

    monkeypatch.setattr(cli, "spot_price", fake_spot_price)

    res = runner.invoke(app, ["2025-12-01", "--csv"])
    assert res.exit_code == 0, res.output
    assert res.stdout == "raw,csv"
    assert requested_dates == [dt.date(2025, 12, 1)]
