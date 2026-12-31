# LuIsabel

Plotting tool based on the arduino plotter using python and Qt, with extended functionality.

Here a little Demo:
![Luisabel small Demo](https://github.com/raquenaengineering/arduino_plotter_pyqt/blob/main/docu/readme_images/luisabel_demo.gif)


The application is also available as a Python package on PyPI and can be installed directly using pip:

pip install luisabel-serial-plotter

After installation, you can run the application from the command line without cloning the repository. 
This is the recommended method for most users in case the executable file releases are detected as virus, 
as it automatically handles dependencies and provides a stable, 
versioned release of the application.

## Recording

The record button saves the incoming data as CSV files in the folder `logs`, inside the folder LuIsabel was started from. 
By default, each file starts with the column names, and each row starts with the time at which it was received:

```
time,Temp,CO2
2026-12-31 15:42:10.125,21.5,800.0
```

Both can be switched off separately:

```
luisabel --no-time      # no time column
luisabel --no-header    # no line with the column names
```

## Dependencies

+ Python 3.14
+ Pyserial
+ PySide6
+ numpy
+ pyqtgraph
+ To simplify (in the project folder):
  pip install -r requirements.txt
+ submodules:
(git submodule update --init --recursive)
+ [re_pyqt_widgets](https://github.com/raquenaengineering/re_pyqt_widgets/)
+ [pyqt_common_resources](https://github.com/raquenaengineering/pyqt_common_resources)

## Tests

```
pip install -e ".[test]"
pytest
```

## Many thanks to:

+ Qt Development team:
  Is such a great tool!
+ Developers who ported QT to python :
  Even better when it's so easy to develop!
+ [PyqtGraph Developers](https://github.com/pyqtgraph/pyqtgraph):
  This tool wouldn't have been possible without his fantastic pyqtgraph library.
+ [Martin Fitzpatrick](https://github.com/mfitzp):
  For writing qtwidgets, and also for his book about PyQt.
+ [Yusuke Kamiyamane](https://p.yusukekamiyamane.com/):
  For the icons.
