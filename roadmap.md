# Junior Data Center Technician Roadmap

> A `roadmap.sh`-style learning and job-readiness roadmap for landing a Junior Data Center Technician role — built from cross-market job-ad analysis across **Hyperscalers** (AWS DCO, Google DCT / Hamina, Microsoft CO+I, Meta), **Colocation** (Equinix, Digital Realty), **AI Clouds** (CoreWeave), and **Nordic / EU Operators** (CSC LUMI, atNorth, Verne).

Looking for tools, courses, certifications, and safety cards? See the curated list in [readme.md](readme.md).

> [!TIP]
> **Legend:** `★ Core` = required in 80%+ of junior job ads · `◆ Differentiator` = moves you ahead of other junior applicants · `○ Track-Specific` = depends on Hyperscale vs. Colocation vs. AI/HPC.

---

## Visual Roadmap

```mermaid
flowchart TD
    S0["Stage 0: Safety, EHS & Floor Readiness ★"]
    S1["Stage 1: Server Hardware & Break/Fix ★"]
    S2["Stage 2: Layer 1 Cabling & Fiber Optics ★"]
    S3["Stage 3: Linux CLI & Hardware Diagnostics ★"]
    S4["Stage 4: Networking (L1–L3) & OOB/BMC ★"]
    S5["Stage 5: DCIM, Ticketing & MOP/SOP/EOP ★"]
    S6["Stage 6: Power, Cooling & AI/GPU Floor Ops ◆"]
    S7["Stage 7: Practical Tests, Certs & Applications ★"]

    S0 --> S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7

    S0_a["ESD Grounding & PPE ★"]
    S0_b["LOTO, Ladder & 23 kg Lift Safety ★"]
    S0_c["Regional Safety Cards: Työturvallisuuskortti / SFS 6002 / OSHA-10 ◆"]
    S0 --- S0_a
    S0 --- S0_b
    S0 --- S0_c

    S1_a["Rack & Stack: 1U/2U/4U, Rails, Cage Nuts ★"]
    S1_b["Component Swaps: DIMM, CPU, PSU, NVMe, NIC ★"]
    S1_c["POST, BIOS/UEFI, RAID & Fault Isolation ★"]
    S1 --- S1_a
    S1 --- S1_b
    S1 --- S1_c

    S2_a["Copper: Cat6/6A, T568B, Patch Panels ★"]
    S2_b["Fiber: SMF Yellow vs MMF Aqua, LC/MPO ★"]
    S2_c["Inspect-Clean-Inspect, VFL, Power Meter, SFP/QSFP ★"]
    S2 --- S2_a
    S2 --- S2_b
    S2 --- S2_c

    S3_a["Navigation, Logs: dmesg, journalctl, systemd ★"]
    S3_b["Hardware CLI: lsblk, lspci, dmidecode, smartctl, nvme ★"]
    S3_c["Net & Stress CLI: ip, ethtool, lldpctl, iperf3, fio ◆"]
    S3 --- S3_a
    S3 --- S3_b
    S3 --- S3_c

    S4_a["TCP/IP, Subnetting, VLANs, Access vs Trunk ★"]
    S4_b["OOB: IPMI, Redfish, iDRAC/iLO, Serial Console ★"]
    S4_c["Leaf-Spine, BGP/EVPN & Containerlab Basics ◆"]
    S4 --- S4_a
    S4 --- S4_b
    S4 --- S4_c

    S5_a["NetBox / DCIM: Racks, Cabling, Power Feeds ★"]
    S5_b["Ticketing & SLAs: ServiceNow / Jira, RMA Lifecycle ★"]
    S5_c["Change Control: SOP, MOP, EOP Execution ★"]
    S5 --- S5_a
    S5 --- S5_b
    S5 --- S5_c

    S6_a["A+B Redundant Power, PDUs, Breakers & Load Balancing ◆"]
    S6_b["Hot/Cold Aisle Containment, Blanking Panels, ASHRAE ◆"]
    S6_c["GPU Nodes, DCGM, InfiniBand/RoCE & Liquid Cooling ○"]
    S6 --- S6_a
    S6 --- S6_b
    S6 --- S6_c

    T1["Track A: Hyperscale DCO (AWS / Google / Microsoft)"]
    T2["Track B: Colocation & Remote Hands (Equinix / Digital Realty)"]
    T3["Track C: AI & HPC Floor Ops (CoreWeave / CSC / atNorth)"]

    S7 --> T1
    S7 --> T2
    S7 --> T3
```

---

## Job-Ad Demand Matrix

| Skill / Requirement | Hyperscalers (AWS, Google, MSFT) | Colocation (Equinix, Digital Realty) | AI / HPC (CoreWeave, CSC, atNorth) | Priority |
| :--- | :---: | :---: | :---: | :--- |
| Server hardware break/fix (RAM, PSU, NVMe, NIC, CPU) | Required | Required | Required | **★ Core** |
| Rack & stack, cable dressing, airflow / blanking panels | Required | Required | Required | **★ Core** |
| Layer 1 fiber (SMF/MMF, LC/MPO, cleaning, SFP/QSFP) | Required | Heavy (cross-connects) | Heavy (400G/800G optics) | **★ Core** |
| Linux CLI diagnostics (`ip`, `ethtool`, `dmesg`, `smartctl`) | Required | Preferred | Required (deep) | **★ Core** |
| Out-of-Band / BMC (IPMI, Redfish, serial console) | Required | Required | Required | **★ Core** |
| Networking L1–L3 (TCP/IP, VLANs, LLDP, switch ports) | Required | Required | Required | **★ Core** |
| Ticketing, SLAs & SOP/MOP/EOP compliance | Required | Required (customer-facing) | Required | **★ Core** |
| DCIM & inventory hygiene (NetBox / internal DCIM) | Required | Required | Required | **★ Core** |
| Safety, ESD, 23 kg (50 lb) lift, 24/7 shift work | Required | Required | Required | **★ Core** |
| Regional safety cards (Työturvallisuuskortti, SFS 6002, OSHA-10) | Region-dependent | Region-dependent | Region-dependent | **◆ Differentiator** |
| GPU diagnostics (`DCGM`, XIDs), liquid cooling, Bash/Python | Growing fast | Emerging | High demand | **◆ Differentiator** |

> [!NOTE]
> Four-year CS degrees are rarely required for entry-level DCT roles. Hiring managers evaluate **methodical fault isolation**, **Linux CLI comfort**, **Layer 1 fiber discipline**, **safety/SOP adherence**, and **reliability on 24/7 shifts**. In Finland/Nordics (Google Hamina, Microsoft Espoo/Kirkkonummi, CSC, atNorth, Verne), **English is the primary working language**.

---

## Stage-by-Stage Checklist

### Stage 0: Safety, EHS & Physical Floor Readiness (Week 1)
- [ ] **ESD Protection ★:** Wrist straps, rack grounding points, anti-static bags, never touching gold fingers/pins.
- [ ] **Physical & Electrical Safety ★:** Lockout/Tagout (LOTO) awareness, server lifts vs. two-person lifts (23 kg / 50 lbs), ladder safety, hearing protection, optical laser safety (never look into a live fiber ferrule).
- [ ] **Regional Credentials ◆:** *Työturvallisuuskortti*, *SFS 6002*, *SSG Entre* (Finland/Nordics); *CSCS* (UK); *OSHA-10* (US).

### Stage 1: Server Hardware & Break/Fix (Weeks 2–3)
- [ ] **Form Factors & Racking ★:** 1U/2U/4U chassis, 19-inch vs. 21-inch (OCP ORv3), cage nuts, sliding rails, front-to-back airflow, blanking panels.
- [ ] **Components & Faults ★:** ECC RDIMM/LRDIMM population rules, dual-socket CPUs & torque, redundant 2N PSUs, RAID/HBA cards, PCIe risers, NVMe/SAS/SATA hot-swap bays.
- [ ] **Boot & Isolation ★:** POST codes, beep codes, BIOS/UEFI, PXE boot, isolating hardware vs. firmware vs. OS faults.

### Stage 2: Layer 1, Cabling & Fiber Optics (Weeks 4–5)
- [ ] **Copper ★:** Cat6/Cat6A, T568A vs. T568B pinouts, RJ45 crimping, punch-down blocks, cable testers, bend radius, Velcro (never zip ties on fiber).
- [ ] **Fiber Optics ★:** SMF (OS2 yellow, 9 µm) vs. MMF (OM3/OM4 aqua, OM5 lime, 50 µm); LC duplex, SC, MPO/MTP; UPC (blue) vs. APC (green — never cross-mate); Type A/B/C polarity.
- [ ] **Inspection & Testing ★:** *Inspect → Clean → Inspect* (IEC 61300-3-35), One-Click cleaners, VFL, Optical Power Meter (dBm), insertion loss vs. return loss, transceivers (SFP+, SFP28, QSFP28, QSFP-DD, OSFP).
- [ ] **Standards ◆:** ANSI/TIA-568, ANSI/TIA-606, ANSI/TIA-942, BICSI 002.

### Stage 3: Linux CLI & Hardware Diagnostics (Weeks 6–8)
- [ ] **Navigation & Logs ★:** `ssh`, `tmux`/`screen`, `systemctl`, `journalctl`, `dmesg -T`, `grep`, `awk`, `less`, `vim`/`nano`.
- [ ] **Hardware CLI ★:** `lsblk`, `smartctl -a /dev/sdX`, `nvme list`, `nvme smart-log`, `free -h`, `dmidecode -t memory`, `lscpu`, `lspci -vv`, `sensors`, `rasdaemon`.
- [ ] **Network & Burn-In ◆:** `ip a`, `ip r`, `ethtool <nic>`, `ethtool -m <nic>` (optical DOM Rx/Tx dBm), `lldpctl`, `ping`, `mtr`, `ss -tulpn`, `iperf3`, `fio`, `stress-ng`.

### Stage 4: Networking (L1–L3) & Out-of-Band Management (Weeks 9–11)
- [ ] **Networking Fundamentals ★:** OSI Layers 1–3, IPv4/CIDR subnetting, ARP, DHCP, DNS, VLANs (802.1Q), Access vs. Trunk ports, LACP bonding, serial console cables (RJ45-to-USB, 9600/115200 baud).
- [ ] **OOB / BMC ★:** `ipmitool` (`sel list`, `power status/cycle`, `sol activate`), DMTF Redfish REST APIs, Dell iDRAC, HPE iLO, OpenBMC.
- [ ] **Hands-On Lab ◆:** Run Microsoft's `redfish-dev-server` or DMTF's `Redfish-Interface-Emulator` in Docker; spin up a 2-leaf/1-spine lab in `Containerlab`.

### Stage 5: DCIM, Ticketing & Operational Discipline (Weeks 12–13)
- [ ] **DCIM ★:** Model a 42U rack in **NetBox Docker** (site → rack → U-positions → servers/switches → A/B power feeds → patch panels → fiber cables).
- [ ] **Ticketing & SLAs ★:** Triage queues (ServiceNow / Jira), P1–P4 priorities, escalation paths, RMA tracking, drive destruction chain-of-custody.
- [ ] **Procedures ★:** Know the difference between **SOP** (routine), **MOP** (planned change + rollback), and **EOP** (emergency response).

### Stage 6: Power, Cooling & AI/GPU Floor Operations (Weeks 14–16)
- [ ] **Power Basics ◆:** Utility → Generator → UPS → STS → PDU → Rack Whip → A+B Redundant PDUs; Watts = Volts × Amps, 3-phase balancing, 80% breaker derating.
- [ ] **Cooling Basics ◆:** Hot/cold aisle containment, blanking panels, PUE/WUE, ASHRAE TC 9.9 recommended thermal envelopes (18–27 °C).
- [ ] **AI / GPU Floor Ops ○:** High-density racks (40–120+ kW), NVIDIA GPU nodes & NVLink, `nvidia-smi` / `DCGM` health checks & XID errors, InfiniBand/RoCE 400G/800G optics, direct-to-chip liquid cooling (CDUs, quick-disconnects, leak detection).

### Stage 7: Certifications & Practical Interview Drills (Ongoing)
- [ ] **High-ROI Entry Certs:** CompTIA A+ or Server+, CompTIA Network+ or Cisco CCNA, LPI Linux Essentials or CompTIA Linux+, NVIDIA-Certified Associate: AI Infrastructure & Operations.
- [ ] **5 Practical Interview Drills to Rehearse:**
  1. Unreachable server over IPMI/serial console (`ip a` → `ethtool` → `ip r` → `dmesg`).
  2. Dead fiber link (`no carrier` → reseat → scope/clean → swap patch cord → check `ethtool -m` DOM power → swap SFP).
  3. Hot-swap failed PSU in a 2N server (ESD → confirm amber LED → disconnect failed feed only → swap → verify green in BMC/DCIM).
  4. T568B copper termination & continuity check.
  5. Behavioral / SLA triage (following SOPs under pressure, escalating safely rather than guessing).
