# 🌐 Rede Mesh Inteligente para Áreas Rurais do Ceará

> **Research project** — Instituto Federal do Ceará (IFCE) — Campus Itapipoca  
> **Author:** Vitória Lima Albuquerque  
> **Advisor:** Prof. Ajalmar Rêgo da Rocha Neto  
> **Period:** August 2024 – January 2025  
> **Funding:** Instituto Iracema  

---

## 📌 About

This project develops and evaluates an **AI-powered intelligent mesh network** as a low-cost, scalable solution to bring stable internet connectivity to rural communities in Ceará, Brazil.

The research was conducted in partnership with IFCE – Campus Itapipoca, with field tests targeting the **Comunidade Indígena Tremembé** in Itarema-CE — a region with fewer than 10 fixed internet connections per 100 households (ANATEL, 2023).

---

## 🔬 Key results

| Metric | Conventional | AI-Powered Mesh | Improvement |
|---|---|---|---|
| Average latency | 87.6 ms | 61.2 ms | **−30%** |
| Packet delivery rate | 73.5% | 92.3% | **+25%** |
| p-value (t-test) | — | — | **< 0.001** |

---

## 🧠 Algorithms implemented

### Q-Routing (Q-Learning based)
- Reward: +1 if latency < 50ms, −1 if latency ≥ 100ms or failure
- Learning rate α = 0.2, discount factor γ = 0.9
- Best overall performance, especially under high load

### Fuzzy Logic Routing
- Inputs: RSSI (signal strength), packet loss rate, average latency
- Mamdani inference + centroid defuzzification
- 15 empirically calibrated rules
- Strong alternative, lighter computational footprint

### Evaluated but discarded
- Neural Networks and Genetic Algorithms — too computationally expensive for Raspberry Pi 3B+

---

## 🛠️ Hardware (prototype)

| Component | Cost (BRL) |
|---|---|
| Raspberry Pi 3B+ | R$ 300 |
| External Wi-Fi antenna | R$ 100 |
| Solar panel + battery | R$ 120 |
| Enclosure & mounting | R$ 30 |
| **Total per node** | **R$ 550** |

Annual maintenance per node: ~R$ 100

---

## 📁 Repository structure

```
rede-mesh-ia/
├── routing/
│   ├── q_routing.py          # Q-Learning based routing agent + simulation
│   └── fuzzy_routing.py      # Fuzzy logic routing (Mamdani, 15 rules)
├── simulation/
│   └── mininet_topology.py   # 5-node mesh topology in Mininet
├── data/
│   └── statistical_analysis.py  # t-Student tests, Tables 1 & 2
└── docs/
    └── paper.pdf             # Full research paper (Portuguese)
```

---

## 🚀 How to run

```bash
# Install dependencies
pip install numpy scipy

# Run Q-Routing simulation
python routing/q_routing.py

# Run Fuzzy Logic demo
python routing/fuzzy_routing.py

# Run statistical analysis (reproduces paper results)
python data/statistical_analysis.py

# Run Mininet topology (requires Linux + Mininet installed)
sudo python simulation/mininet_topology.py low_load
```

---

## 🌱 SDG alignment

This research contributes to:
- **SDG 4** — Quality Education (remote learning access)
- **SDG 9** — Industry, Innovation and Infrastructure
- **SDG 10** — Reduced Inequalities

---

## 📄 License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — Free to use, modify and redistribute with attribution.

---

## 📚 Citation

```
Albuquerque, V. L. (2024). Ampliação do Acesso à Internet em Áreas Rurais do Ceará
Usando Redes Mesh Inteligentes Baseadas em IA. IFCE – Campus Itapipoca.
```
