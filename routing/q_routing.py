"""
Q-Routing Algorithm for Intelligent Mesh Network
Research: Ampliação do Acesso à Internet em Áreas Rurais do Ceará
Author: Vitória Lima Albuquerque — IFCE
Advisor: Prof. Ajalmar Rêgo da Rocha Neto
"""

import numpy as np
import random
from collections import defaultdict


class QRoutingAgent:
    """
    Q-Routing based on Q-Learning for adaptive packet routing.

    Reward function:
      +1  if latency < 50ms  (successful delivery)
       0  if 50ms <= latency < 100ms
      -1  if latency >= 100ms or routing failure

    Hyperparameters (tuned via preliminary simulations):
      alpha (learning rate)  = 0.2
      gamma (discount factor) = 0.9
      epsilon (exploration)   = 0.1
    """

    def __init__(self, node_id, neighbors, alpha=0.2, gamma=0.9, epsilon=0.1):
        self.node_id = node_id
        self.neighbors = neighbors
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        # Q[destination][next_hop] = estimated delivery latency
        self.q_table = defaultdict(lambda: defaultdict(lambda: 0.0))

    def choose_next_hop(self, destination):
        """Epsilon-greedy policy for next hop selection."""
        if destination not in self.q_table or random.random() < self.epsilon:
            return random.choice(self.neighbors)
        return min(self.q_table[destination], key=self.q_table[destination].get)

    def update(self, destination, next_hop, latency, next_best_latency):
        """
        Q-Learning update:
        Q(d, nh) <- Q(d, nh) + alpha * (latency + gamma * next_best - Q(d, nh))
        """
        current = self.q_table[destination][next_hop]
        target = latency + self.gamma * next_best_latency
        self.q_table[destination][next_hop] = current + self.alpha * (target - current)

    def get_reward(self, latency, success):
        if not success or latency >= 100:
            return -1
        elif latency < 50:
            return 1
        return 0


class MeshNetwork:
    """
    Simulates a mesh network with Q-Routing agents.
    Topology inspired by the prototype deployed at IFCE — Campus Itapipoca.
    Node 0 = gateway (internet-connected)
    Nodes 1-4 = community nodes
    """

    def __init__(self, num_nodes=5):
        self.num_nodes = num_nodes
        self.topology = self._build_topology()
        self.agents = {
            i: QRoutingAgent(i, self.topology[i])
            for i in range(num_nodes)
        }

    def _build_topology(self):
        return {
            0: [1, 2],
            1: [0, 2, 3],
            2: [0, 1, 4],
            3: [1, 4],
            4: [2, 3],
        }

    def simulate_latency(self, load="low"):
        """Simulate latency (ms) based on load scenario."""
        params = {"low": (20, 15), "medium": (40, 20), "high": (60, 25)}
        mean, std = params.get(load, (40, 20))
        return max(5.0, np.random.normal(mean, std))

    def route_packet(self, source, destination, load="low"):
        path = [source]
        current = source
        total_latency = 0.0
        max_hops = self.num_nodes * 2

        while current != destination and len(path) <= max_hops:
            agent = self.agents[current]
            next_hop = agent.choose_next_hop(destination)

            if next_hop not in self.topology[current]:
                return False, float("inf"), path

            latency = self.simulate_latency(load)
            total_latency += latency

            best_next = min(
                self.agents[next_hop].q_table[destination].values(),
                default=0.0,
            )
            agent.update(destination, next_hop, latency, best_next)

            path.append(next_hop)
            current = next_hop

        return current == destination, total_latency, path

    def run_simulation(self, num_packets=30, load="low"):
        """30 cycles per scenario — matches paper's statistical analysis."""
        results = []
        for _ in range(num_packets):
            src = random.randint(1, self.num_nodes - 1)
            success, latency, path = self.route_packet(src, 0, load)
            results.append({"success": success, "latency": latency, "hops": len(path) - 1})

        delivered = [r for r in results if r["success"]]
        latencies = [r["latency"] for r in delivered]

        return {
            "load": load,
            "packets": num_packets,
            "delivery_rate": round(len(delivered) / num_packets * 100, 1),
            "avg_latency": round(np.mean(latencies), 1) if latencies else 0,
            "std_latency": round(np.std(latencies), 1) if latencies else 0,
        }


if __name__ == "__main__":
    print("=== Q-Routing Simulation — Rede Mesh Inteligente (Ceará) ===\n")
    random.seed(42)
    np.random.seed(42)

    network = MeshNetwork(num_nodes=5)
    for load in ["low", "medium", "high"]:
        r = network.run_simulation(num_packets=30, load=load)
        print(f"Load: {load}")
        print(f"  Delivery rate : {r['delivery_rate']}%")
        print(f"  Avg latency   : {r['avg_latency']} ms (±{r['std_latency']} ms)\n")
