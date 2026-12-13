# Awesome Data Center Ops [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of resources for white-space data center technicians, remote hands, and day-to-day server hall operations.

Focused on the physical IT layer and floor operations: racking, Layer 1 copper and fiber optics, DCIM, out-of-band management and BMC simulation, Linux hardware diagnostics, bare-metal provisioning, AI/GPU cluster operations, power and cooling standards, courses, certifications, and regional site safety cards.

New to data center operations? Start with the [Junior Data Center Technician Roadmap](roadmap.md).

## Contents

- [DCIM & Source of Truth](#dcim--source-of-truth)
- [Out-of-Band Management & BMC Simulation](#out-of-band-management--bmc-simulation)
- [Linux Diagnostics & Hardware Tools](#linux-diagnostics--hardware-tools)
- [Layer 1, Cabling & Fiber Optics](#layer-1-cabling--fiber-optics)
- [Networking & Fabric Operations](#networking--fabric-operations)
- [Bare-Metal Provisioning & Telemetry](#bare-metal-provisioning--telemetry)
- [AI & GPU Infrastructure](#ai--gpu-infrastructure)
- [Power, Cooling & Facility Standards](#power-cooling--facility-standards)
- [Courses & Learning Paths](#courses--learning-paths)
- [Certifications](#certifications)
- [Regional Safety Cards](#regional-safety-cards)
- [Hands-On Labs & Practice](#hands-on-labs--practice)
- [Books & Communities](#books--communities)
- [Related Lists](#related-lists)

## DCIM & Source of Truth

- [Infrahub Docs](https://docs.infrahub.app) - Schema-driven, version-controlled infrastructure data management and automation platform from OpsMill.
- [Nautobot](https://github.com/nautobot/nautobot) - Open-source network source of truth and automation platform with extensible GraphQL APIs and data validation.
- [NetBox](https://github.com/netbox-community/netbox) - Open-source IPAM and DCIM platform for modeling sites, racks, devices, power feeds, and structured cabling.
- [NetBox Docker](https://github.com/netbox-community/netbox-docker) - Official community Docker deployment for running NetBox locally or in production.
- [openDCIM](https://www.opendcim.org) - Open-source web-based Data Center Infrastructure Management tool focused on physical assets, racks, and power.

## Out-of-Band Management & BMC Simulation

- [DMTF Redfish](https://www.dmtf.org/standards/redfish) - Modern RESTful, JSON-based open standard replacing IPMI for secure out-of-band server, power, and cooling management.
- [FreeIPMI](https://www.gnu.org/software/freeipmi/) - GNU implementation of the Intelligent Platform Management Interface (IPMI) specification for sensor and chassis control.
- [ipmitool](https://github.com/ipmitool/ipmitool) - Classic command-line utility for managing and configuring IPMI-enabled hardware and BMCs.
- [minicom](https://salsa.debian.org/minicom/minicom) - Menu-driven serial communications program used with console cables to configure switches and headless servers.
- [OpenBMC](https://github.com/openbmc/openbmc) - Linux Foundation project providing an open-source Baseboard Management Controller firmware stack supporting Redfish and IPMI.
- [picocom](https://github.com/npat-efault/picocom) - Minimal, lightweight serial terminal emulator favored for quick RJ45-to-USB console sessions on switches and BMCs.
- [Redfish Dev Server](https://github.com/microsoft/redfish-dev-server) - Stateful Redfish API simulator with CRUD support, Docker deployment, and a web control panel for BMC testing.
- [Redfish Interface Emulator](https://github.com/DMTF/Redfish-Interface-Emulator) - DMTF emulator supporting both static mockups and dynamic HTTP requests (`POST`, `PATCH`, `DELETE`).
- [Redfish Mockup Server](https://github.com/DMTF/Redfish-Mockup-Server) - Lightweight Python and Docker server for querying static DMTF Redfish hardware mockups.

## Linux Diagnostics & Hardware Tools

- [dmidecode](https://www.nongnu.org/dmidecode/) - Command-line utility for inspecting SMBIOS/DMI tables, DIMM slots, BIOS versions, and chassis serial numbers.
- [ethtool](https://www.kernel.org/pub/software/network/ethtool/) - Standard Linux utility for inspecting NIC link state, speed/duplex, and optical transceiver DOM power levels.
- [fio](https://github.com/axboe/fio) - Flexible I/O tester used to benchmark and burn-in NVMe, SSD, and enterprise storage drives.
- [iperf3](https://github.com/esnet/iperf) - Active network bandwidth measurement tool for validating TCP/UDP throughput across server uplinks.
- [lldpd](https://github.com/lldpd/lldpd) - IEEE 802.1ab (LLDP) implementation useful for tracing which physical switch port a server interface connects to.
- [lm-sensors](https://github.com/lm-sensors/lm-sensors) - Linux hardware health monitoring tools for reading CPU, motherboard, voltage, and fan thermal sensors.
- [nvme-cli](https://github.com/linux-nvme/nvme-cli) - Linux command-line utility for inspecting and managing PCIe-attached NVMe drives.
- [rasdaemon](https://github.com/mchehab/rasdaemon) - Linux Reliability, Availability, and Serviceability daemon logging ECC memory, PCIe, and MCE hardware errors.
- [smartmontools](https://github.com/smartmontools/smartmontools) - Tools (`smartctl` and `smartd`) for checking drive health and SMART telemetry before initiating RMAs.
- [stress-ng](https://github.com/ColinIanKing/stress-ng) - System stress-testing utility for validating CPU, memory, and thermal stability after hardware swaps.

## Layer 1, Cabling & Fiber Optics

- [BICSI](https://www.bicsi.org) - Standards organization publishing BICSI 002 for data center cabling, electrical, and mechanical design and operations.
- [FOA Basic Fiber Optics](https://fiberu.org/basic/index.html) - Free introductory self-study guide covering fiber optic fundamentals, connectors, and safety.
- [FOA Fiber U](https://fiberu.org) - Vendor-neutral self-study catalog from the Fiber Optic Association, including data center cabling and testing modules.
- [FOA Reference Guide](https://www.thefoa.org/tech/ref/) - Comprehensive technical reference covering fiber cleaning, inspection, loss budgets, polarity, and connector types.
- [Optical Internetworking Forum (OIF)](https://www.oiforum.com) - Standards body defining coherent optics (400ZR/800ZR), CMIS transceiver management, and electrical SerDes interfaces.
- [TIA (Telecommunications Industry Association)](https://www.tiaonline.org) - Standards body maintaining ANSI/TIA-942, TIA-568, and TIA-606 for data center cabling, labeling, and reliability.

## Networking & Fabric Operations

- [Containerlab](https://containerlab.dev) - CLI tool for orchestrating container-based networking labs (SONiC, FRR, Arista cEOS, Nokia SR Linux) for fabric testing.
- [FRRouting (FRR)](https://frrouting.org) - Full-featured open-source routing protocol suite (BGP, EVPN, OSPF, IS-IS, BFD) for Linux and white-box switches.
- [Hurricane Electric BGP Toolkit](https://bgp.he.net) - Essential lookup tool for ASN details, BGP prefixes, IXP memberships, and global routing visibility.
- [PeeringDB](https://www.peeringdb.com) - Authoritative, community-maintained database of networks, colocation facilities, and Internet Exchange Points worldwide.
- [SONiC (Software for Open Networking in the Cloud)](https://sonic-net.github.io/SONiC/) - Open-source, container-based network operating system built on SAI for cloud-scale leaf-spine fabrics.

## Bare-Metal Provisioning & Telemetry

- [Canonical MAAS](https://maas.io) - Metal as a Service platform turning physical servers into an on-demand bare-metal cloud via PXE, IPMI, and Redfish.
- [Grafana](https://grafana.com) - Open-source visualization and dashboarding platform for facility telemetry, network fabrics, and fleet health.
- [Prometheus](https://prometheus.io) - CNCF time-series monitoring and alerting toolkit widely used for server, network, and environmental metrics.
- [Telegraf](https://github.com/influxdata/telegraf) - Plugin-driven server agent supporting SNMP, IPMI, Redfish, Modbus, and gNMI streaming telemetry.
- [Tinkerbell](https://tinkerbell.org) - CNCF cloud-native bare-metal provisioning engine built around modular microservices and declarative workflows.

## AI & GPU Infrastructure

- [DCGM Exporter](https://github.com/NVIDIA/dcgm-exporter) - Prometheus exporter exposing NVIDIA GPU utilization, power draw, thermal, and XID error metrics.
- [NVIDIA Collective Communications Library (NCCL)](https://github.com/NVIDIA/nccl) - Multi-GPU and multi-node collective communication primitives optimized for NVLink, PCIe, and InfiniBand/RoCE.
- [NVIDIA DCGM](https://github.com/NVIDIA/DCGM) - Data Center GPU Manager for health monitoring, diagnostics, alerts, and Prometheus telemetry on GPU clusters.
- [OCP Advanced Cooling Solutions](https://www.opencompute.org/projects/advanced-cooling-solutions) - Open specifications for direct-to-chip cold plates, rear-door heat exchangers, and immersion cooling.
- [Open Compute Project (OCP)](https://www.opencompute.org) - Open specifications and community designs for hyperscale and AI rack, server, power, and cooling hardware.
- [Open Rack v3 (ORv3)](https://www.opencompute.org/projects/rack-and-power) - OCP specification for 48V DC distribution, blind-mate liquid cooling manifolds, and high-density 21-inch racks.
- [Slurm Workload Manager](https://slurm.schedmd.com) - Fault-tolerant, scalable cluster management and job scheduling system for large Linux and GPU clusters.
- [Ultra Ethernet Consortium (UEC)](https://ultraethernet.org) - Linux Foundation initiative building an Ethernet-based transport stack tailored for large-scale AI and HPC workloads.

## Power, Cooling & Facility Standards

- [ASHRAE TC 9.9](https://tc0909.ashraetcs.org) - Technical committee publishing the industry-standard thermal guidelines for air- and liquid-cooled data processing environments.
- [CEN-CENELEC](https://www.cencenelec.eu) - European standards organization maintaining the EN 50600 series for data center facilities, availability, and energy management.
- [ISO](https://www.iso.org) - International standards body maintaining the ISO/IEC 22237 series for data center facilities and infrastructures.
- [The Green Grid](https://www.thegreengrid.org) - Global consortium behind PUE, WUE, CUE, and practical thermal and energy efficiency guidance.
- [Uptime Institute Tier Standard](https://uptimeinstitute.com/tiers) - Globally recognized topology and operational sustainability classification framework (Tiers I–IV) for facility availability.
- [US DOE Center of Expertise for Energy Efficiency in Data Centers](https://datacenters.lbl.gov) - Lawrence Berkeley National Laboratory guides, assessment tools, and air/power management best practices.

## Courses & Learning Paths

- [Cisco Linux Essentials](https://www.netacad.com/courses/linux-essentials) - Free self-paced Linux track aligned with the LPI Linux Essentials objectives.
- [Cisco Networking Basics](https://www.netacad.com/courses/networking-basics?courseLang=en-US) - Free introductory networking course covering core Layers 1–3 concepts and troubleshooting.
- [Google IT Support Professional Certificate](https://www.coursera.org/professional-certificates/google-it-support) - Foundational hardware, Linux, and networking certificate recognized by Google's data center workforce programs.
- [Microsoft Datacenter Academy](https://careers.microsoft.com/v2/global/en/datacenteracademy.html) - Vocational training and workforce development program partnered with local schools near Microsoft regions.
- [Microsoft Learn: Introduction to Datacenter](https://learn.microsoft.com/en-us/training/paths/introduction-to-datacenter/) - Free beginner learning path covering hyperscale layout, monitoring, reliability, and sustainability.
- [NVIDIA: AI Infrastructure and Operations Fundamentals (Coursera)](https://www.coursera.org/learn/ai-infrastructure-operations-fundamentals) - Introductory NVIDIA course covering GPU architecture, AI networking, and cluster operations.
- [NVIDIA: Introduction to Networking (Coursera)](https://www.coursera.org/learn/introduction-to-networking-nvidia) - Entry-level networking course oriented toward modern data center environments.
- [Opin.fi](https://opin.fi/en) - National portal aggregating open university and AMK courses across Finland, including infrastructure and IT modules.
- [Schneider Electric University](https://www.se.com/ww/en/about-us/university/) - Free account-gated training covering racks, cabling strategies, power redundancy, and cooling fundamentals.

## Certifications

- [Cisco CCNA](https://www.cisco.com/site/us/en/learn/training-certifications/exams/ccna.html) - Widely recognized associate-level networking certification (exam 200-301).
- [CompTIA A+](https://www.comptia.org/en-us/certifications/a/) - Broad entry-level IT hardware and troubleshooting certification.
- [CompTIA Linux+](https://www.comptia.org/en-us/certifications/linux/) - Vendor-neutral Linux administration and troubleshooting certification frequently listed in data center job ads.
- [CompTIA Network+](https://www.comptia.org/en-us/certifications/network/) - Vendor-neutral networking fundamentals certification (exam N10-009).
- [CompTIA Server+](https://www.comptia.org/en-us/certifications/server/) - Vendor-neutral exam focused on server hardware, administration, and break/fix troubleshooting.
- [LPI Linux Essentials](https://www.lpi.org/our-certifications/linux-essentials-overview/) - Entry-level certificate validating basic Linux command-line fluency.
- [NVIDIA-Certified Associate: AI Infrastructure and Operations](https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/) - Foundational certification targeting AI and GPU data center operations.
- [Red Hat RHCSA](https://www.redhat.com/en/services/certification/rhcsa) - Hands-on, performance-based Linux system administration certification.

## Regional Safety Cards

- [CSCS (UK)](https://www.cscs.uk.com) - UK Construction Skills Certification Scheme verifying site health, safety, and environmental awareness.
- [OSHA Outreach Training Program (US)](https://www.osha.gov/training/outreach) - Official US Department of Labor OSHA-10 and OSHA-30 workplace safety credential program.
- [SESKO (Finland)](https://www.sesko.fi) - Finnish electrotechnical standardization body maintaining the SFS 6002 electrical work safety standard.
- [SSG Entre (Nordics)](https://www.ssgsolutions.com) - Nordic contractor safety certification widely required for industrial and data center site access.
- [Työturvallisuuskortti (Finland)](https://tyoturvallisuuskortti.fi/en/) - Finnish Occupational Safety Card information and course provider directory.

## Hands-On Labs & Practice

- [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) - Free network simulation tool for practicing Layer 1–3 switching, VLANs, subnetting, and serial console config.
- [Data Center Operations Advanced Lab](https://github.com/guivelynoel/datacenter-operations-advanced-lab) - Community documentation repo simulating routine technician networking, troubleshooting, and operations tasks.
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) - Interactive Linux command-line wargame for building practical SSH, shell, and log-inspection fluency.

## Books & Communities

- [BGP in the Data Center](https://www.oreilly.com/library/view/bgp-in-the/9781491983416/) - Dinesh Dutt's practical guide to running BGP as the underlay routing protocol in modern Clos leaf-spine fabrics.
- [Data Center Dynamics (DCD)](https://www.datacenterdynamics.com) - Industry news, technical deep dives, and analysis on hyperscale builds, power grids, cooling, and operations.
- [Infrastructure Masons (iMasons)](https://imasons.org) - Global non-profit professional association of engineers and operators building and running digital infrastructure.
- [r/datacenter](https://www.reddit.com/r/datacenter/) - Active community of data center technicians, critical facility engineers, and infrastructure architects.
- [ServeTheHome (STH)](https://www.servethehome.com) - Hands-on reviews and teardowns of enterprise servers, switches, NICs, BMCs, and liquid-cooled hardware.
- [The Datacenter as a Computer (3rd Edition)](https://link.springer.com/book/10.1007/978-3-031-01761-2) - Classic textbook by Luiz André Barroso, Urs Hölzle, and Parthasarathy Ranganathan on warehouse-scale computing.

## Related Lists

- [Awesome AI Infrastructure](https://github.com/edwardtay/awesome-ai-infrastructure) - Curated list of GPU clouds, cluster orchestration, and distributed compute resources.
- [Awesome Baremetal](https://github.com/alexellis/awesome-baremetal) - Tools and resources for running bare-metal server environments.
- [Awesome Data Center Management Suite](https://github.com/ishandutta2007/Awesome-Datacenter-Management-Suite) - Open-source DCIM, orchestration, monitoring, and bare-metal provisioning suites.
- [Awesome Data Centers](https://github.com/WattlasIO/awesome-data-centers) - Broad directory covering facility standards, utility grids, energy research, and US market trackers.
- [Awesome Datasets About Datacenter](https://github.com/bean-zhang/awesome-datasets-about-datacenter) - Public cluster traces and measurement datasets for telemetry research.
- [Awesome HPC](https://github.com/dstdev/awesome-hpc) - High-performance computing tools, container runtimes, and vendor documentation.
- [Awesome NetBox](https://github.com/netbox-community/awesome-netbox) - Official community index of NetBox plugins, scripts, courses, and integrations.
- [Awesome Network Automation](https://github.com/networktocode/awesome-network-automation) - Libraries, protocols, telemetry stacks, and diagramming tools for network automation.
- [Awesome Networking](https://github.com/nyquist/awesome-networking) - Vendor design guides, network OSes, lab simulators, and IPAM platforms.
- [Awesome Storage](https://github.com/okhosting/awesome-storage) - Open-source storage and parallel filesystems used behind enterprise and HPC clusters.
- [Awesome Sysadmin](https://github.com/awesome-foss/awesome-sysadmin) - Classic index of open-source system administration software.

## Contributing

Contributions are welcome! Please read the [contributing guidelines](contributing.md) first.
