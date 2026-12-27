# OpenMech

A free, open-source collection of mechanical engineering calculators for students, educators, and developers. No accounts, dependencies, or cloud calculations are required for the web application.

## Getting started

Open [the web application](https://titanixx.github.io/engineering-calculator/) when GitHub Pages is enabled, or download the repository and open `index.html` locally in a modern browser.

To use the Python toolkit, import `openmech` or `calculator` directly from this repository. Install locally with `python -m pip install .` if you have setuptools available.

```python
from openmech import brayton, cantilever, convert

print(brayton(8))  # Efficiency as a fraction
print(cantilever(1000, 1, 200e9, 1e-6))  # Deflection in meters
print(convert(1, "in", "mm"))  # 25.4
```

## Available tools

| Subject | Calculators |
| --- | --- |
| Thermodynamics | Ideal Brayton, Otto and Carnot efficiency; simple Rankine cycle using known enthalpies |
| Heat transfer | Plane wall conduction, convection, insulated-tip rectangular fin efficiency |
| Solid mechanics | Normal stress, strain, cantilever tip deflection, circular shaft torsion, plane-stress principal stresses and shaft power |
| Data analysis | Mean, sample standard deviation, least-squares linear regression |
| Unit conversion | Compatible pressure, length, force, power and temperature units |

Interactive plots include ideal cycle efficiency curves, Mohr's circle, sample histograms and linear regression.

## Verification

```sh
python -m unittest -v
node test_app.js
```

Python functions use SI units unless their docstrings specify otherwise. Browser input labels include units and use common engineering scales such as MPa and mm. The calculators assume idealized models and are intended for education and preliminary checks, not safety-critical design. The Rankine calculation requires user-supplied property-table enthalpies; it is not a steam-property solver.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports and reproducible validation examples are welcome.

## Status

This is an early-stage project. The Python and browser implementations have automated tests for representative inputs, but they have not been independently validated. The project does not yet have established external adoption metrics.

## License

MIT — see [LICENSE](LICENSE).
