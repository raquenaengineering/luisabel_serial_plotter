"""File name, header line and time column of the recorded files."""
import csv
import os
import re
from datetime import datetime

import pytest

from luisabel_serial_plotter import main as main_module


def record(window, lines):
    window.start_recording()
    for line in lines:
        window.on_data_lines([line])
    window.stop_recording()
    with open(window.log_full_path, newline="") as csv_file:
        return list(csv.reader(csv_file))


def test_file_name_contains_date_and_time(window):
    window.start_recording()
    name = os.path.basename(window.log_full_path)
    assert re.fullmatch(r"log_\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d(_\d+)?\.csv", name)


@pytest.mark.parametrize("record_time", [True, False])
@pytest.mark.parametrize("record_header", [True, False])
@pytest.mark.parametrize("line, names", [("Temp:21.5,CO2:800", ["Temp", "CO2"]), ("21.5,800", ["value_1", "value_2"])])
def test_time_and_header(window, monkeypatch, record_time, record_header, line, names):
    monkeypatch.setattr(window, "record_time", record_time)
    monkeypatch.setattr(window, "record_header", record_header)
    rows = record(window, [line, line])

    if record_header:
        assert rows.pop(0) == (["time"] if record_time else []) + names
    assert len(rows) == 2
    for row in rows:
        if record_time:
            received = datetime.fromisoformat(row.pop(0))
            assert abs((datetime.now() - received).total_seconds()) < 10
        assert row == ["21.5", "800.0"]


def test_time_belongs_to_the_row(window, monkeypatch):
    monkeypatch.setattr(window, "n_data_points", 5)
    window.start_recording()
    expected = []
    for value in range(40):
        window.on_data_lines([str(value)])
        expected.append([window.dataset_times[-1].isoformat(sep=" ", timespec="milliseconds"), str(float(value))])
        window.on_record_timer()                            # also trims the dataset
    window.stop_recording()
    with open(window.log_full_path, newline="") as csv_file:
        assert list(csv.reader(csv_file)) == [["time", "value_1"]] + expected


def test_arguments_default_to_on():
    args, _ = main_module.parse_arguments([])
    assert args.time and args.header


def test_arguments_are_independent():
    args, _ = main_module.parse_arguments(["--no-time"])
    assert not args.time and args.header
    args, _ = main_module.parse_arguments(["--no-header"])
    assert args.time and not args.header


def test_unknown_arguments_are_left_to_qt():
    _, qt_args = main_module.parse_arguments(["-platform", "offscreen", "--no-time"])
    assert qt_args == ["-platform", "offscreen"]


def test_arguments_reach_the_window(monkeypatch):
    created = {}

    class FakeApplication:
        def __init__(self, argv):
            pass

        def setStyle(self, style):
            pass

        def exec(self):
            return 0

    monkeypatch.setattr(main_module, "QApplication", FakeApplication)
    monkeypatch.setattr(main_module, "MainWindow", lambda **kwargs: created.update(kwargs))
    monkeypatch.setattr("sys.argv", ["luisabel", "--no-time"])
    assert main_module.main() == 0
    assert created == {"record_time": False, "record_header": True}
