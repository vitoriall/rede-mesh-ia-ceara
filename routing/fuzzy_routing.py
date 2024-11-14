"""
Fuzzy Logic Routing System for Intelligent Mesh Network
Research: Ampliação do Acesso à Internet em Áreas Rurais do Ceará
Author: Vitória Lima Albuquerque — IFCE

Parameters (from paper, Section 4.3):
  Inputs : RSSI (signal strength), packet loss rate, average latency
  Method : Mamdani inference with centroid defuzzification
  Rules  : 15 rules (empirically tuned for Raspberry Pi efficiency)
"""

import numpy as np


# ── Membership functions ──────────────────────────────────────────────────────

def trimf(x, a, b, c):
    """Triangular membership function."""
    if x <= a or x >= c:
        return 0.0
    elif x <= b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


def trapmf(x, a, b, c, d):
    """Trapezoidal membership function."""
    if x <= a or x >= d:
        return 0.0
    elif b <= x <= c:
        return 1.0
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (d - x) / (d - c)


# ── Input fuzzification ────────────────────────────────────────────────────────

def fuzzify_rssi(rssi_dbm):
    """
    RSSI (dBm): -90 (weak) to -40 (strong)
    Linguistic values: weak, medium, strong
    """
    return {
        "weak":   trapmf(rssi_dbm, -100, -90, -75, -65),
        "medium": trimf(rssi_dbm, -75, -62, -50),
        "strong": trapmf(rssi_dbm, -60, -50, -40, -30),
    }


def fuzzify_packet_loss(loss_pct):
    """
    Packet loss (%): 0 to 30
    Linguistic values: low, medium, high
    """
    return {
        "low":    trapmf(loss_pct, 0, 0, 5, 15),
        "medium": trimf(loss_pct, 5, 15, 25),
        "high":   trapmf(loss_pct, 15, 25, 30, 30),
    }


def fuzzify_latency(latency_ms):
    """
    Latency (ms): 0 to 150
    Linguistic values: low, medium, high
    """
    return {
        "low":    trapmf(latency_ms, 0, 0, 30, 60),
        "medium": trimf(latency_ms, 40, 70, 100),
        "high":   trapmf(latency_ms, 80, 110, 150, 150),
    }


# ── Output membership functions (route quality) ────────────────────────────────

def output_mf(quality_level, x):
    """
    Route quality output: 0 (worst) to 100 (best)
    Linguistic values: poor, fair, good, excellent
    """
    mfs = {
        "poor":      (0, 0, 25),
        "fair":      (15, 35, 55),
        "good":      (45, 65, 80),
        "excellent": (70, 90, 100),
    }
    a, b, c = mfs[quality_level]
    return trimf(x, a, b, c)


# ── Rule base (15 rules — Mamdani) ────────────────────────────────────────────

def apply_rules(rssi_f, loss_f, lat_f):
    """
    15 Mamdani rules empirically calibrated (paper Section 4.3).
    Returns dict: {output_label: activation_strength}
    """
    rules = [
        # (rssi,    loss,     latency,  output)
        ("strong", "low",    "low",    "excellent"),
        ("strong", "low",    "medium", "good"),
        ("strong", "low",    "high",   "fair"),
        ("strong", "medium", "low",    "good"),
        ("strong", "medium", "medium", "fair"),
        ("strong", "high",   "low",    "fair"),
        ("strong", "high",   "high",   "poor"),
        ("medium", "low",    "low",    "good"),
        ("medium", "low",    "medium", "fair"),
        ("medium", "medium", "medium", "fair"),
        ("medium", "high",   "high",   "poor"),
        ("weak",   "low",    "low",    "fair"),
        ("weak",   "low",    "high",   "poor"),
        ("weak",   "medium", "medium", "poor"),
        ("weak",   "high",   "high",   "poor"),
    ]

    output_activations = {"poor": 0.0, "fair": 0.0, "good": 0.0, "excellent": 0.0}

    for rssi_l, loss_l, lat_l, out_l in rules:
        activation = min(rssi_f[rssi_l], loss_f[loss_l], lat_f[lat_l])
        output_activations[out_l] = max(output_activations[out_l], activation)

    return output_activations


# ── Defuzzification (centroid method) ─────────────────────────────────────────

def defuzzify(activations, resolution=100):
    """Centroid defuzzification over [0, 100]."""
    x_range = np.linspace(0, 100, resolution)
    numerator = 0.0
    denominator = 0.0

    for x in x_range:
        membership = max(
            min(activations[label], output_mf(label, x))
            for label in activations
        )
        numerator += x * membership
        denominator += membership

    return numerator / denominator if denominator > 0 else 50.0


# ── Main interface ─────────────────────────────────────────────────────────────

def evaluate_route(rssi_dbm, packet_loss_pct, latency_ms):
    """
    Evaluate route quality score [0-100] given network metrics.
    Higher = better route candidate.
    """
    rssi_f = fuzzify_rssi(rssi_dbm)
    loss_f = fuzzify_packet_loss(packet_loss_pct)
    lat_f  = fuzzify_latency(latency_ms)

    activations = apply_rules(rssi_f, loss_f, lat_f)
    score = defuzzify(activations)
    return round(score, 2)


def select_best_route(candidates):
    """
    Select best next-hop from a list of candidate routes.
    candidates: list of dicts with keys: node_id, rssi, packet_loss, latency
    """
    scored = [
        {
            **c,
            "score": evaluate_route(c["rssi"], c["packet_loss"], c["latency"]),
        }
        for c in candidates
    ]
    return max(scored, key=lambda x: x["score"])


if __name__ == "__main__":
    print("=== Fuzzy Logic Routing — Rede Mesh Inteligente (Ceará) ===\n")

    # Scenario examples from paper's test scenarios
    test_candidates = [
        {"node_id": 1, "rssi": -55, "packet_loss": 3,  "latency": 25},   # good signal
        {"node_id": 2, "rssi": -72, "packet_loss": 10, "latency": 65},   # medium
        {"node_id": 3, "rssi": -85, "packet_loss": 20, "latency": 110},  # poor
    ]

    print("Candidate routes:")
    for c in test_candidates:
        score = evaluate_route(c["rssi"], c["packet_loss"], c["latency"])
        print(f"  Node {c['node_id']}: RSSI={c['rssi']}dBm, "
              f"Loss={c['packet_loss']}%, Latency={c['latency']}ms → score={score}")

    best = select_best_route(test_candidates)
    print(f"\nSelected route: Node {best['node_id']} (score={best['score']})")
