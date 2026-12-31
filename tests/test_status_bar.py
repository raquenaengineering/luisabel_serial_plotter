"""The status bar shows whether the serial/socket widget is connected."""
import pytest


@pytest.mark.parametrize("select_widget", ["set_serial_widget", "set_socket_widget"])
def test_status_bar_follows_the_connection(window, select_widget):
    getattr(window, select_widget)()
    assert window.status_bar.currentMessage() == "Not Connected"
    window.terminal_widget.connected_signal.emit()
    assert window.status_bar.currentMessage() == "Connected"
    window.terminal_widget.disconnected_signal.emit()
    assert window.status_bar.currentMessage() == "Not Connected"
