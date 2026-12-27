"""OpenMech: educational mechanical engineering formulas in SI units."""
import math
import statistics


def positive(*values):
    if not all(math.isfinite(x) and x > 0 for x in values):
        raise ValueError("Inputs must be finite and positive.")


def ratio(r, gamma):
    if not math.isfinite(r) or not math.isfinite(gamma) or r <= 1 or gamma <= 1:
        raise ValueError("Ratio and specific heat ratio must exceed one.")


def brayton(pressure_ratio, gamma=1.4):
    """Ideal Brayton thermal efficiency (fraction)."""
    ratio(pressure_ratio, gamma)
    return 1 - pressure_ratio ** (-(gamma - 1) / gamma)


def otto(compression_ratio, gamma=1.4):
    """Ideal Otto thermal efficiency (fraction)."""
    ratio(compression_ratio, gamma)
    return 1 - compression_ratio ** (1 - gamma)


def rankine(h1, h2, h3, h4):
    """Simple Rankine net work / boiler heat (all enthalpies in kJ/kg)."""
    if not h2 >= h1 or not h3 > h2 or not h3 > h4 or not h4 >= h1:
        raise ValueError("Check the enthalpy ordering.")
    return ((h3 - h4) - (h2 - h1)) / (h3 - h2)


def carnot(hot, cold):
    """Maximum heat-engine efficiency, absolute temperatures in K."""
    positive(hot, cold)
    if cold >= hot:
        raise ValueError("Hot temperature must exceed cold temperature.")
    return 1 - cold / hot


def convection(h, area, delta_t):
    """Convective heat flow in W."""
    positive(h, area)
    return h * area * delta_t


def wall_resistance(thickness, conductivity, area):
    """Plane-wall resistance in K/W."""
    positive(thickness, conductivity, area)
    return thickness / (conductivity * area)


def cantilever(force, length, youngs_modulus, moment_of_inertia):
    """Tip deflection of a uniform cantilever with transverse tip load (m)."""
    positive(length, youngs_modulus, moment_of_inertia)
    return force * length ** 3 / (3 * youngs_modulus * moment_of_inertia)


def shaft_shear(torque, diameter):
    """Maximum torsional shear stress in a solid circular shaft (Pa)."""
    positive(diameter)
    return 16 * torque / (math.pi * diameter ** 3)


def principal_stress(sx, sy, tau):
    """Return maximum principal stress, minimum principal stress, in-plane maximum shear."""
    mid = (sx + sy) / 2
    radius = math.hypot((sx - sy) / 2, tau)
    return mid + radius, mid - radius, radius


def rectangular_fin_efficiency(h, k, width, thickness, length):
    """Uniform rectangular fin with insulated tip (fraction)."""
    positive(h, k, width, thickness, length)
    mL = math.sqrt(h * 2 * (width + thickness) / (k * width * thickness)) * length
    return math.tanh(mL) / mL


def summarize(values):
    """Mean and sample standard deviation."""
    return statistics.mean(values), statistics.stdev(values)


def linear_fit(x, y):
    """Least squares line, returning slope, intercept and R²."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Provide equal-length series with at least two points.")
    mx, my = statistics.mean(x), statistics.mean(y)
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if not sxx or not syy:
        raise ValueError("Both series must vary.")
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    slope = sxy / sxx
    return slope, my - slope * mx, sxy ** 2 / (sxx * syy)


def convert(value, source, target):
    """Convert supported unit pairs. Temperature offsets are handled separately."""
    groups = ({"Pa": 1, "kPa": 1e3, "MPa": 1e6, "psi": 6894.757293168},
              {"m": 1, "mm": .001, "in": .0254, "ft": .3048},
              {"N": 1, "kN": 1000, "lbf": 4.44822161526},
              {"W": 1, "kW": 1000, "hp": 745.699871582})
    for group in groups:
        if source in group and target in group:
            return value * group[source] / group[target]
    if source in ("C", "F", "K") and target in ("C", "F", "K"):
        kelvin = {"C": lambda v: v + 273.15, "F": lambda v: (v-32)*5/9+273.15, "K": lambda v: v}[source](value)
        if kelvin < 0:
            raise ValueError("Temperature cannot be below absolute zero.")
        return {"C": lambda v: v-273.15, "F": lambda v: (v-273.15)*9/5+32, "K": lambda v: v}[target](kelvin)
    raise ValueError("Unsupported or incompatible units.")
