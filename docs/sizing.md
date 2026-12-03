# Application and factory sizing

| Metric | S | M | L | XL |
|---|---:|---:|---:|---:|
| LOC indicative | ≤10K | 10–50K | 50–250K | 250K–1M+ |
| Components | 1–3 | 3–10 | 10–40 | 40–150+ |
| Integrations | 0–3 | 3–10 | 10–30 | 30+ |
| Active agents | 3–5 | 6–12 | 12–25 | 25–60 |
| Enabled profiles | 12 | 25 | 40 | 60 |
| Context per request | 32–64K | 64–128K | 128–256K | 128–256K |
| Input tokens/app | 8M | 40M | 200M | 800M |
| Output tokens/app | 2M | 10M | 50M | 200M |
| Total range | 5–20M | 20–100M | 100–500M | 500M–2B |

Classify by risk, domains, interfaces, criticality and NFRs; LOC alone is insufficient. Factory scale is independent of application size.

| Factory resource | S | M | L | XL |
|---|---|---|---|---|
| GPU | 1–2 | 2–4 | 4–8 | 16–32 |
| VRAM/GPU | 24–48 GB | 48–96 GB | 80–192 GB | 141–288 GB |
| Examples to evaluate | RTX 5090 | RTX PRO 6000 | H200 | B200 class |
| GPU servers | 1 | 1–2 | 2–4 | 4–8 |
| Control plane | 1 lab | 3 | 3 | 3–5 |
| CPU workers | 1–2 | 3 | 6–10 | 12–24 |
| CPU cores | 32–64 | 128–256 | 384–768 | 1024–2048 |
| RAM | 128–256 GB | 512 GB–1 TB | 2–4 TB | 8–16 TB |
| Usable storage | 4–8 TB | 15–30 TB | 50–100 TB | 200–500 TB |
| Network | 10 GbE | 25 GbE | 25–100 GbE | 100 GbE+ |
| GPU fabric | PCIe | PCIe/local | NVLink/RDMA | NVLink/RDMA |
| Output tok/s target | 20–100 | 100–500 | 500–2000 | 2000–10000 |
| Input tok/s target | 200–1000 | 1000–5000 | 5000–20000 | 20000–100000 |
| CAPEX USD | 5–15K | 25–80K | 150–500K | 750K–2.5M |
| IT power | 0.8–2 kW | 3–8 kW | 15–40 kW | 50–200 kW |

Initial professional candidate: 2×96 GB GPU, 64 CPU cores, 512 GB RAM, 8 TB NVMe; $25–50K illustrative. Start with API or rented GPU pilot before purchasing.

## Equations
Monthly tokens = sum(app count × tokens/app). API cost = input millions × input price + output millions × output price. Required throughput = tokens / (hours × 3600 × utilization). Weights GiB = parameters × bits / 8 / 2^30. Conventional GQA KV cache GiB = 2 × layers × KV heads × head dimension × bytes × active tokens × concurrent sequences / 2^30. Add runtime overhead; memory-only GPU lower bound is ceiling(total/GPU memory). Benchmark actual prefill/decode, quantization, batching, context, tensor parallelism and latency. No guaranteed hardware fit. CAPEX excludes licenses and operating costs; energy = IT kW × hours × PUE × electricity rate.
