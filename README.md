# 🛰️ Sunniva — Road Resilience from Space

> **ISRO Bharatiya Antariksh Hackathon 2026 · Problem Statement 4 · Route Resilience**

**Team Lead:** Harsheet Dwivedi  
**Team:** Avi Shukla · Chittransh Sharma

---

## 🧒 What does this do? (Like you're 10)

Imagine you're looking at Google Maps. But instead of Google drawing the roads, **a satellite took a photo from space** and our computer figured out where all the roads are — even when **trees, clouds, or building shadows are hiding them**.

Then we asked: **"What happens to these roads during a flood or earthquake?"**

And we built a whole system that:
1. 📸 Looks at the satellite photo
2. 🤖 Finds all the roads (even the hidden ones under trees)
3. 🩹 Fixes broken road pieces back together
4. 🎯 Finds which roads are the most important (if these break, the whole city is cut off)
5. 💧 Simulates what happens during a flood, earthquake, or road blockage
6. 🗺️ Lets you draw a route and watch it **automatically reroute around the disaster in real time**

---

## 🤔 Why does this matter?

When a flood hits a city, **emergency services need to know which roads are still safe**.

Standard satellite road maps have a big problem: **trees and clouds block the view**, so roads look broken and disconnected. You can't route through a broken map.

Sunniva solves this. We look **through** the trees, fix the gaps, and produce a continuous road network that emergency planners can actually use.

---

## 🏗️ How it works (step by step)

```
📸 Satellite Photo
      ↓
🤖 AI Model (SegFormer) finds the roads
      ↓
🩹 Gap Healer fixes broken pieces (MST algorithm)
      ↓
🕸️ Road Graph is built (dots = intersections, lines = roads)
      ↓
🎯 Criticality Engine finds the most important intersections
      ↓
💧 Disaster Simulator (flood / earthquake / blockage)
      ↓
📊 Dashboard shows damage live + reroutes your path
```

---

## 🗂️ Project Structure (for teammates)

```
Sunniva/
│
├── 📁 src/                     ← All the AI and graph code
│   ├── model/                  ← The road-finding AI (SegFormer)
│   │   ├── train.py            ← How we trained the AI
│   │   └── predict.py          ← How the AI reads a satellite photo
│   │
│   ├── graph/                  ← The road network logic
│   │   ├── skeleton.py         ← Turns road mask → lines
│   │   ├── heal.py             ← Fixes broken/disconnected roads
│   │   ├── criticality.py      ← Finds the most important intersections
│   │   └── dem.py              ← Reads elevation data (how high each road is)
│   │
│   └── pipeline.py             ← Runs everything start to finish
│
├── 📁 api/                     ← The web server
│   ├── main.py                 ← FastAPI server (runs on port 8011)
│   ├── graph_api.py            ← Road graph API (routing, scenarios)
│   └── pipeline_runner.py      ← Runs the AI pipeline and streams progress
│
├── 📁 dashboard/resilience/    ← The interactive web dashboard
│   └── index.html              ← The entire dashboard (map + panels + UI)
│
├── 📁 scripts/                 ← Helper scripts
│   └── build_resilience_demo_all.py  ← Downloads city data from OSM + SRTM
│
├── 📁 outputs/                 ← Results get saved here
│   └── bengaluru/
│       ├── satellite.jpg       ← Input satellite tile
│       ├── road_mask.png       ← What the AI sees (before healing)
│       ├── healed_graph.gpickle← The fixed road network
│       └── summary.json        ← All the metrics
│
└── 📁 dashboard/resilience/
    ├── bengaluru_resilience.json  ← Precomputed city data
    ├── delhi_resilience.json
    ├── mumbai_resilience.json
    └── chennai_resilience.json
```

---

## 🚀 How to run it (for teammates)

### Step 1 — Install Python requirements
```bash
pip install -r requirements.txt
```

### Step 2 — Start the server
```bash
python -m uvicorn api.main:app --port 8011
```

### Step 3 — Open the dashboard
Open your browser and go to:
```
http://localhost:8011
```

That's it. The dashboard loads with all 4 cities ready.

---

## 🎮 How to use the dashboard

| Feature | How to use |
|---|---|
| **Switch City** | Dropdown at the top — pick Bengaluru, Delhi, Mumbai, or Chennai |
| **Map Style** | Bottom-left: Dark / Satellite / Network (Net) |
| **Run Disaster** | Right panel → pick Flood/Quake/Gatekeeper/Blockage → press ▶ |
| **Draw a Route** | Right panel → Set Start → click map → Set End → click map |
| **AI Pipeline** | Click "Run AI Pipeline" button in the header |

---

## 🧠 The AI Model

We use **SegFormer** with a **MiT-B4** encoder — a state of the art image segmentation model.

What makes ours special:
- **clDice loss** — punishes the model if it breaks a road connection (most models don't care)
- **Occlusion Augmentation** — during training we painted fake trees and shadows on roads so the model learns to see through them
- **MST Gap Healing** — after the model outputs, we auto-connect road stubs that are close, aligned, and under shadow (no fake connections)

---

## 📊 Key Results

| Metric | Value |
|---|---|
| Network Connectivity (Bengaluru) | 97.8% |
| APLS Score | 0.612 |
| Resilience Index (top 3 gatekeepers removed) | 0.832 |
| Resilience Index (top 5 gatekeepers removed) | 0.772 |
| Cities Supported | Bengaluru, Delhi, Mumbai, Chennai |

---

## 🗺️ Cities Covered

| City | Intersections | Road Segments |
|---|---|---|
| Bengaluru | 9,590 | 13,686 |
| Delhi | 3,621 | 5,314 |
| Mumbai | 4,182 | 5,551 |
| Chennai | 6,103 | 8,535 |

All data is real — sourced from **OpenStreetMap** (road network) and **SRTM satellite elevation data** (height above sea level per node).

---

## 🎯 Disaster Scenarios

### 💧 Monsoon Flood
Water rises based on real elevation data. Low-lying roads flood first. Watch the network fragment from the bottom up.

### 🌍 Seismic Event
Click anywhere on the map to place the earthquake epicenter. The damage radius expands outward. All nodes within the radius are disabled.

### 🎯 Gatekeeper Collapse
Disables intersections from most critical to least critical (by betweenness centrality). This is a "targeted attack" simulation.

### 🚧 Arterial Blockage
Simulates a major road blockage (construction / accident) starting at the most critical intersection and spreading along the main corridor.

---

## 🔬 What is Betweenness Centrality?

Imagine every person in the city needs to travel somewhere. They all take the shortest route.

**Betweenness centrality** measures: *"How many of those routes pass through this intersection?"*

An intersection with **high betweenness** = a bottleneck. If it breaks, **a huge fraction of all city routes are cut off**.

These are your **Gatekeeper Nodes** (shown in red on the map).

---

## 🛣️ Interactive Route Planner

1. Click **Set Start** → click an intersection on the map (green dot appears)
2. Click **Set End** → click another intersection (red dot appears)
3. A **cyan line** appears showing the shortest path
4. Run a disaster simulation → **the route automatically reroutes** around damage
5. If the destination is completely cut off → **"ROUTE BLOCKED!"** warning appears

---

## 📡 API Endpoints

The backend server exposes these endpoints:

```
GET  /cities                          → list all cities
GET  /cities/{city}/metrics           → get city network metrics
GET  /cities/{city}/run?mock=true     → stream AI pipeline progress (SSE)
POST /cities/{city}/reroute           → compute shortest path avoiding disabled nodes
POST /cities/{city}/disable           → disable a node and get impact stats
POST /cities/{city}/scenario          → run flood/earthquake/collapse scenario
```

---

## 🔧 Tech Stack

| Layer | Technology |
|---|---|
| AI Model | PyTorch · HuggingFace Transformers · SegFormer MiT-B4 |
| Road Graph | NetworkX · OSMnx · Shapely |
| Elevation | SRTM via AWS Terrarium tiles |
| Backend | FastAPI · Uvicorn |
| Frontend | MapLibre GL JS · Vanilla JS · CSS |
| Data Source | OpenStreetMap · Esri World Imagery |

---

## 👥 Team

| Name | Role |
|---|---|
| **Harsheet Dwivedi** | Team Lead · AI Pipeline · Graph Engine · Dashboard |
| **Avi Shukla** | Segmentation Model · Training · Evaluation |
| **Chittransh Sharma** | Data Pipeline · City Datasets · API |

---

## 📄 References

- [clDice — Topology-Preserving Loss (CVPR 2021)](refs/cldice-cvpr2021.md)
- [APLS — Average Path Length Similarity (SpaceNet 5)](refs/apls-spacenet5.md)
- [Betweenness Centrality in Urban Vulnerability](refs/betweenness-urban-vulnerability.md)
- [Flood Resilience in Road Networks (2023)](refs/flood-resilience-2023.md)
- [SAM Road Graph (2024)](refs/sam-road-graph-2024.md)

---

*Built with ❤️ for ISRO BAH 2026 · Problem Statement 4*
