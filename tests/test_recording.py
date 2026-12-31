"""Each received row has to be recorded exactly once."""
import csv
import os

import pytest


@pytest.fixture
def recorder(window, monkeypatch):
    monkeypatch.setattr(window, "record_time", False, raising=False)
    monkeypatch.setattr(window, "record_header", False, raising=False)
    return window


def send(window, values):
    for value in values:
        window.on_data_lines([str(value)])


def recorded(window):
    with open(window.log_full_path, newline="") as csv_file:
        return [float(row[0]) for row in csv.reader(csv_file)]


def test_record_timer_is_running(window):
    assert window.record_timer.isActive()


def test_rows_are_recorded_once(recorder):
    recorder.start_recording()
    for start in range(0, 50, 10):
        send(recorder, range(start, start + 10))
        recorder.on_record_timer()
        recorder.on_record_timer()                          # nothing new arrived
    recorder.stop_recording()
    assert recorded(recorder) == list(range(50))


def test_equal_values_are_all_recorded(recorder):
    recorder.start_recording()
    send(recorder, [21.5] * 5)
    recorder.stop_recording()
    assert recorded(recorder) == [21.5] * 5


def test_only_data_received_while_recording(recorder):
    send(recorder, [1, 2])
    recorder.start_recording()
    send(recorder, [3, 4])
    recorder.stop_recording()
    send(recorder, [5, 6])
    recorder.on_record_timer()
    assert recorded(recorder) == [3, 4]


def test_no_gaps_when_the_dataset_is_trimmed(recorder, monkeypatch):
    monkeypatch.setattr(recorder, "n_data_points", 20)
    recorder.start_recording()
    for value in range(300):
        send(recorder, [value])
        if value % 7 == 0:
            recorder.on_record_timer()
    recorder.stop_recording()
    assert len(recorder.dataset) < 300                      # it really was trimmed
    assert recorded(recorder) == list(range(300))


def test_clearing_the_plot_does_not_lose_data(recorder):
    recorder.start_recording()
    send(recorder, [1, 2])
    recorder.clear_dataset()
    send(recorder, [3])
    recorder.stop_recording()
    assert recorded(recorder) == [1, 2, 3]


def test_each_recording_has_its_own_file(recorder):
    recorder.start_recording()
    send(recorder, [1])
    recorder.stop_recording()
    first = recorder.log_full_path
    recorder.start_recording()
    send(recorder, [2])
    recorder.stop_recording()
    assert recorder.log_full_path != first
    assert recorded(recorder) == [2]


def test_empty_recording_creates_no_file(recorder):
    recorder.start_recording()
    recorder.stop_recording()
    assert not os.path.exists(recorder.log_full_path)
