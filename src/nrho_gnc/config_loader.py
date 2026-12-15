# src/config_loader.py
from dataclasses import dataclass
import numpy as np
import yaml

@dataclass(frozen=True)
class Spacecraft:
    mass_kg: float
    inertia_kg_m2: np.ndarray

def load_spacecraft(path):
    with open(path) as f:
        d = yaml.safe_load(f)
    J = np.array(d["inertia_kg_m2"], dtype=float)
    assert np.allclose(J, J.T), "Inertia matrix must be symmetric"
    return Spacecraft(
        mass_kg=d["mass_kg"],
        inertia_kg_m2=J,
    )