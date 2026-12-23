# StreetGraph — Credits and licences

_Last updated: 24 December 2026_

StreetGraph is an independent open-source urban street-network analysis tool
(`MIT OR Apache-2.0`, source at https://github.com/leandrop0x/streetgraph). It
builds on published graph algorithms, urban morphology literature, and open
geospatial data. Errors and simplifications in the app are ours alone.

## Mathematical foundations

- **Edsger W. Dijkstra (1959)**: shortest-path search on weighted graphs — the
  foundation of StreetGraph's continuous-angle least-turn routing.
- **Ulrik Brandes (2001)**: *"A faster algorithm for betweenness centrality"*
  (*Journal of Mathematical Sociology* 25(2)) — exact reverse-DAG accumulation
  with symmetric fractional splitting over tied shortest paths.
- **Bill Hillier and Julienne Hanson (1984); Bill Hillier (1996)**: *The Social
  Logic of Space* and *Space is the Machine* — spatial configuration, natural
  movement, and urban centrality.
- **Bill Hillier and Shinichi Iida (2005); Alasdair Turner (2007)**: angular
  least-turn distance on road-centre-line street segment networks.
- **Bill Hillier, Tao Yang and Alasdair Turner (2012)**: *"Normalising least
  angle choice in Depthmap"* (*Journal of Space Syntax* 3(2), Appendix 2) — the
  NACH and NAIN normalisation formulas reported by StreetGraph.

## Network preparation

- **Ioanna Kolovou, Jorge Gil, Kayvan Karimi, Stephen Law and Lucas Versluis
  (2017)**: road-centre-line simplification principles for angular segment
  analysis (Space Syntax Symposium 11, 2017) — the basis of StreetGraph's
  automatic cleanup rules and optional curve-splitting tolerance.
- **Jorge Gil (2017)**: street network analysis "edge effects" (*Environment
  and Planning B*, 2017) — why every study in StreetGraph is computed on a
  buffered network (twice the largest radius).

## StreetGraph engine & external benchmark

- **StreetGraph Core (`MIT OR Apache-2.0`)**: an independent clean-room Rust
  engine written from scratch using continuous-angle route-bounded Dijkstra,
  Pareto metric-dominance re-opening at finite radii, and strictly-intermediate
  Brandes (2001) fractional betweenness. It contains zero code from `depthmapX`
  or `salalib`. Every cleanup action is logged in the exported bundle.
- **External validation reference — depthmapX**:
  depthmapX development team. (2020). *depthmapX* (Version 0.8.0) [Computer
  software]. Retrieved from https://github.com/SpaceGroupUCL/depthmapX/
  Referenced strictly as an independent external academic benchmark (tested
  with `depthmapXcli v0.9.1`) to cross-check directional agreement on real
  cities. StreetGraph is an independent project with no affiliation with,
  endorsement by, or code from the depthmapX maintainers or the UCL Space
  Syntax Laboratory.
- **IBM Plex typography**: IBM Plex Sans and IBM Plex Mono © IBM Corp.,
  licensed under the SIL Open Font License 1.1, bundled for consistent
  cross-platform layout and full Unicode PDF atlases.

## Open map data

- **Street networks** © **OpenStreetMap contributors**, under the Open Database
  License (ODbL): https://www.openstreetmap.org/copyright. Data exported from
  StreetGraph is ODbL open data.
- **Geofabrik**: regional OpenStreetMap extracts powering offline network
  regions.
- **Satellite imagery** © **Esri** World Imagery, with Maxar, Earthstar
  Geographics and the GIS User Community.

## Contact

Leandro Nicholas R. Poco — bydesign@consilio.ltd

Privacy: see the [privacy policy](privacy-policy.md).
