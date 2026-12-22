<div align="center">

# D I G I T A L &nbsp; S Y S T E M &nbsp; M O D E L

### Verify the architecture before it runs.

An architectural digital twin that turns a distributed system into a living graph,<br>
and lets you prove it sound before a single unit is deployed.

<br>

![Python](https://img.shields.io/badge/python-3.9%2B-0b1f3a?style=for-the-badge&logo=python&logoColor=4fd1c5)
![License](https://img.shields.io/badge/license-Apache_2.0-0b1f3a?style=for-the-badge&logoColor=4fd1c5)
![Architecture](https://img.shields.io/badge/architecture-hexagonal-0b1f3a?style=for-the-badge)
![Status](https://img.shields.io/badge/status-active_development-4fd1c5?style=for-the-badge&labelColor=0b1f3a)

![Flask](https://img.shields.io/badge/Flask-102a4c?style=flat-square&logo=flask&logoColor=4fd1c5)
![MySQL](https://img.shields.io/badge/MySQL-102a4c?style=flat-square&logo=mysql&logoColor=4fd1c5)
![Git](https://img.shields.io/badge/Git-102a4c?style=flat-square&logo=git&logoColor=4fd1c5)
![Docker](https://img.shields.io/badge/Docker-102a4c?style=flat-square&logo=docker&logoColor=4fd1c5)
![Three.js](https://img.shields.io/badge/Three.js-102a4c?style=flat-square&logo=threedotjs&logoColor=4fd1c5)
![AntV G6](https://img.shields.io/badge/AntV_G6-102a4c?style=flat-square&logo=antv&logoColor=4fd1c5)
![pytest](https://img.shields.io/badge/pytest-102a4c?style=flat-square&logo=pytest&logoColor=4fd1c5)

[**Idea**](#-the-idea) &nbsp;·&nbsp; [**Architecture**](#-architecture) &nbsp;·&nbsp; [**Components**](#-components) &nbsp;·&nbsp; [**Quick start**](#-quick-start)

</div>

<br>

## ◈ The idea

Every software unit, middleware service, processor, topic and message becomes a **node**.
Every dependency, publication and subscription becomes a **relationship**.
Behaviour is not observed by running anything; it is **overlaid** from field records or synthetic scenarios.

The result is a repeatable verification environment that shows the consequences of a design decision **before** it reaches the target.

<p align="center"><b><i>Nothing runs. Everything is verified.</i></b></p>

<br>

## ◈ Architecture

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'background':'#050b18', 'primaryColor':'#0b1f3a', 'primaryBorderColor':'#4fd1c5', 'primaryTextColor':'#e6fffb', 'lineColor':'#4fd1c5', 'clusterBkg':'#07142a', 'clusterBorder':'#1e3a5f', 'edgeLabelBackground':'#050b18'}, 'flowchart': {'curve':'basis', 'nodeSpacing':40, 'rankSpacing':60, 'padding':20}}}%%
flowchart LR
    subgraph L0["⟨ 01 · INGEST ⟩"]
        direction TB
        CM[("◉ Configuration<br>management")]
        SC[("◉ Source code &<br>install scripts")]
        PK[("◉ Package<br>repository")]
        NT[("◉ Network<br>topology")]
    end

    subgraph L1["⟨ 02 · BEHAVIOUR ⟩"]
        direction TB
        FDM["⬡ Field Data<br>Manager"]
        SCG["⬡ Scenario<br>Generator"]
        ADM["⬡ Analytical Data<br>Manager"]
        FDM --> ADM
        SCG --> ADM
    end

    subgraph L2["⟨ 03 · MODEL ⟩"]
        direction LR
        MDG["⬡ Model Data<br>Generator"]
        SMM["◈ System Model Manager<br><b>CORE SYSTEM MODEL</b>"]
    end

    subgraph L3["⟨ 04 · VERIFY ⟩"]
        DVE[["◆ Design Verification<br>Engine"]]
    end

    L0 --> MDG
    MDG e1@==>|Model Setup Data| SMM
    ADM e2@==>|Analytical Evaluation Data| SMM
    SMM e3@<==> DVE

    e1@{ animate: true }
    e2@{ animate: true }
    e3@{ animate: true }

    classDef src  fill:#0b1f3a,stroke:#4fd1c5,stroke-width:1px,color:#e6fffb
    classDef comp fill:#102a4c,stroke:#4fd1c5,stroke-width:2px,color:#e6fffb
    classDef core fill:#4fd1c5,stroke:#a7fff6,stroke-width:3px,color:#050b18,font-weight:bold
    classDef ui   fill:#7c3aed,stroke:#c4b5fd,stroke-width:2px,color:#ffffff
    class CM,SC,PK,NT src
    class MDG,FDM,SCG,ADM comp
    class SMM core
    class DVE ui

    style L0 fill:#07142a,stroke:#1e3a5f,stroke-dasharray:4 3,color:#4fd1c5
    style L1 fill:#07142a,stroke:#1e3a5f,stroke-dasharray:4 3,color:#4fd1c5
    style L2 fill:#07142a,stroke:#1e3a5f,stroke-dasharray:4 3,color:#4fd1c5
    style L3 fill:#07142a,stroke:#1e3a5f,stroke-dasharray:4 3,color:#c4b5fd
```

<br>

## ◈ Components

| | Component | Role |
|:-:|---|---|
| **MDG** | Model Data Generator | Collects configuration, code and topology into traceable, validated Model Setup Data |
| **SCG** | Scenario Generator | Synthesises schema-true data for scenarios without field records |
| **FDM** | Field Data Manager | Stores and indexes telemetry and records from deployed platforms |
| **ADM** | Analytical Data Manager | Fuses field and synthetic data into Analytical Evaluation Data |
| **SMM** | System Model Manager | Builds the node-relationship Core System Model and maps behaviour onto it |
| **DVE** | Design Verification Engine | The cockpit: verification, analysis, scenarios and visualisation |

**Today:** MDG and DVE exist and are in active development; SCG, FDM, ADM and SMM are planned. See the [requirement status](docs/requirements/STATUS.md).

Every artefact is tied to a **project**, **platform** and **system version**, so every result can be traced back to its sources.

<br>

## ◈ Quick start

### Run locally

Settings live in `mdg/src/mdg/mdg.ini` and `dve/src/dve/dve.ini`.

**1. Mock data sources** (MySQL and Gitea)

```bash
cd dev
docker compose up
```

**2. Install**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e "./mdg[dev]" -e "./dve[dev]"
```

**3. Launch** (Ctrl+C stops the API and its runs)

```bash
dsm
```

**4. Open** <http://127.0.0.1:8080>, sign in as `admin` / `admin`, then connect both data sources as `dsm` / `dsm`.

### Offline install

Run `dev/bundle.sh` on a machine with internet access to build an offline bundle. Copy it to the target, unpack it, and install:

```bash
pip install --no-index --find-links mdg/wheelhouse --find-links dve/wheelhouse -e ./mdg -e ./dve
```

### Test

Run the tests from a component directory (`mdg`, `dve`):

```bash
cd <component>
python3 -m pytest
```

<br>

---

<div align="center">

**[Requirements](docs/requirements/SRS.md)** &nbsp;·&nbsp; **[Development Plan](docs/plan/SDP.md)** &nbsp;·&nbsp; **[Gereksinimler (TR)](docs/requirements/SRS.tr.md)** &nbsp;·&nbsp; **[Geliştirme Planı (TR)](docs/plan/SDP.tr.md)** &nbsp;·&nbsp; **[Issues](https://github.com/onuralpyigit/dsm/issues)** &nbsp;·&nbsp; **[License](LICENSE)**

<sub>Model the system. Question the design. Ship with confidence.</sub>

</div>
