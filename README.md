# Engineering Calculator

A small, dependency-free Python project for learning and checking basic mechanical engineering calculations.

## Features

- Normal stress and engineering strain
- Steady one-dimensional heat conduction through a flat wall
- Rotational shaft power

## Usage

Requires Python 3. No external packages are needed.

Run the example calculations:

```sh
python calculator.py
```

Run the tests:

```sh
python -m unittest -v
```

Import a function into your own script:

```python
from calculator import stress
print(stress(1000, 0.0001))  # 10,000,000 Pa
```

Inputs use SI units unless otherwise documented. These are simplified educational formulas, not validated tools for safety-critical design.

## Project status

Initial release. Contributions, bug reports and suggestions for additional formulas are welcome.

## License

MIT
