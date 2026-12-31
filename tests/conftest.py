import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")       # no display needed to run the tests

import pytest

from luisabel_serial_plotter import parsers
from luisabel_serial_plotter.main_window import MainWindow, QApplication


@pytest.fixture(scope="session")
def shared_window():
    """The main window keeps part of its state in class attributes, so only one can exist per process."""
    app = QApplication.instance() or QApplication([])
    window = MainWindow()
    window.record_timer.timeout.disconnect()                # the tests trigger on_record_timer() themselves
    yield window
    window.close()
    app.processEvents()


@pytest.fixture
def window(shared_window, tmp_path, monkeypatch):
    """Main window without data, which records into a temporary folder."""
    monkeypatch.chdir(tmp_path)
    shared_window.parser = parsers.parsers()
    shared_window.clear_dataset()
    yield shared_window
    shared_window.stop_recording()
