#generate_data.py
from collections.abc import Callable
import numpy as np


def simulate_sensor(
        x_exact_fn: Callable[[np.ndarray], np.ndarray],
) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Simulate 5 seconds of noisy position sensor readings sampled at 200 Hz."""
    rng = np.random.default_rng(7)
    fs = 200.0
    t = np.arange(0, 5.0, 1.0 / fs)

    clean_signal = x_exact_fn(t)
    electrical_buzz = 0.8 * np.sin(2 * np.pi * 60.0 * t)
    sensor_noise = rng.normal(0, 0.25, size=t.shape)

    raw_signal = clean_signal + electrical_buzz + sensor_noise
    return t, raw_signal, clean_signal, fs
