'''
    <Luisabel Serial plotter, a serial plotter with advanced features.>
    Copyright (C) 2020  Raul Quesada Navarro

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
'''

import argparse
import sys

from luisabel_serial_plotter.main_window import QApplication, MainWindow

def parse_arguments(argv):
    parser = argparse.ArgumentParser(
        prog="luisabel",
        description="Serial/socket plotter with CSV recording.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--time",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="add a column with the reception time to recorded files (default: on)",
    )
    parser.add_argument(
        "--header",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="start recorded files with a line containing the column names (default: on)",
    )
    return parser.parse_known_args(argv)                # anything unknown is left to Qt


def main():
    args, qt_args = parse_arguments(sys.argv[1:])
    app = QApplication(sys.argv[:1] + qt_args)
    app.setStyle("Fusion")
    mw = MainWindow(record_time=args.time, record_header=args.header)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())