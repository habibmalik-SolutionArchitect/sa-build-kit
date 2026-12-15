# RVW estate — carry-forward facts after Phase 01

The facts about Ribble Vale Water (RVW) that later phases build on, taken from the P01 topic pages and the reference answers to RVW-101 to RVW-103 (p01-tickets-key.html), December 2026. Later pages should use these values, or record a decision that changes them, here and in the build log. The learner's own RVW-101 to RVW-103 in the `rvw-architecture` repository (`01-context/`) are the record of their work; where they differ from the values below, say which one a page follows.

## The organisation
- Fictional regulated water and wastewater company, north-west England. About 2,400 staff and 1.9 million customers.
- Critical national infrastructure: drinking water is an essential service under the NIS Regulations 2018, assessed against the NCSC Cyber Assessment Framework (CAF). Customer and operational data stay in the UK.
- People: office staff (head office), customer contact centre, field engineers (depots, vans), three field-work contractors (receive work orders, today by nightly file transfer), a billing partner (calls the meter-reading API system to system), OT engineers at treatment works.
- Sites: head office with the contact centre and the on-premises data centre; regional depots; water and wastewater treatment works with operational technology (OT).
- Applications: SAP S/4HANA (finance, procurement, assets); an older SAP billing system due for replacement; Salesforce Service Cloud; legacy field-work scheduling on an on-premises Oracle database at 172.19.40.12 (nightly file transfers); Workday; ServiceNow; Microsoft 365. OT telemetry on a separate network, published read-only through a data historian in a DMZ (192.168.50.0/24).
- Telemetry outstations report over a mobile operator's private network, addresses from 100.64.0.0/20.
- Field engineers replace about 900 meters a month (P02-T03's worked example; P02-T02's pull request cites the same figure). A replaced meter has a new serial and its register starts again near 0 (`rvw_data_model.md` rule 1).

## Connectivity
- Head office, depots and data centre on a provider-managed WAN.
- Data centre to Azure UK South: 500 Mbps ExpressRoute, site-to-site VPN as backup.
- Remote staff: remote-access VPN. Build agents run Docker.
- Azure is the main cloud: UK South today; UK West is the recovery region (about 7 ms from UK South).
- AWS: two accounts (production, development) from the acquisition of a metering contractor; not connected yet. Open question: what runs there and who owns it.

## Address plan (RVW-102 reference answer)
| Block | Range | Notes |
|---|---|---|
| On-premises | 10.0.0.0/12 | Head office and depots inside this (office 10.4.1.0/24, depot 10.4.20.0/24) |
| Azure UK South | 10.40.0.0/16 | prod 10.40.0.0/17, non-prod 10.40.128.0/17 |
| Azure UK West | 10.41.0.0/16 | prod 10.41.0.0/17, non-prod 10.41.128.0/17 |
| Future Azure regions | 10.42.0.0/15 | two more regions fit |
| AWS | 10.44.0.0/16 | aws-prod 10.44.0.0/20, aws-dev 10.44.16.0/20 |
| Supplier (translated) | 10.45.0.0/20 | supplier presents 10.40.64.0/20; NAT at the VPN gateway |
| Remote-access VPN pool | 10.46.0.0/20 | |
| Container hosts | 10.47.0.0/16 | Docker `default-address-pools` on every host |
| Legacy data centre segment | 172.19.0.0/16 | scheduling database 172.19.40.12 |
| OT historian DMZ | 192.168.50.0/24 | |
| Received, not owned | 100.64.0.0/20 (outstations), 172.31.0.0/16 (AWS defaults until migrated), 192.168.0.0/23 (common home ranges) | must never be allocated |

Spokes and hubs (each /22 unless stated):
- UK South: hub 10.40.0.0/22; meter data 10.40.16.0/22; billing 10.40.20.0/23; leakage analytics 10.40.24.0/22; portal 10.40.28.0/22; test 10.40.128.0/22 (non-prod).
- UK West: hub 10.41.0.0/22; meter-data DR 10.41.16.0/22; portal DR 10.41.28.0/22. Free and used by the exit test only: 10.41.20.0/22, 10.41.24.0/22 (not allocated).
- UK South hub subnets: AzureFirewallSubnet 10.40.0.0/26 (firewall 10.40.0.4); GatewaySubnet 10.40.0.64/26; AzureBastionSubnet 10.40.1.0/26; hub-shared 10.40.2.0/24; DNS Private Resolver inbound 10.40.3.0/28 (endpoint 10.40.3.4), outbound 10.40.3.16/28.
- Portal spoke subnets: web 10.40.28.0/23; gateway 10.40.30.0/24; private endpoints 10.40.31.0/26; free 10.40.31.64/26 and 10.40.31.128/25.
- Azure reserves 5 addresses per subnet. Plan rules: largest first, aligned, each level keeps free space; the register is checked by `plan_check.py`.

Inherited-register decisions:
- azure-analytics 10.8.0.0/16 (inside on-premises): not built there; analytics becomes a spoke in 10.40.0.0/17.
- Two AWS accounts on 172.31.0.0/16: new VPCs in 10.44.0.0/16, migrate, delete defaults (ADR-P01-002); any interim connection uses NAT, recorded as temporary.
- Supplier inside 10.40.0.0/16: translated to 10.45.0.0/20; ask for a non-overlapping range at contract renewal.
- Docker defaults (172.17–172.20/16 would capture 172.19.40.12): 10.47.0.0/16 enforced by the build image.

## Public web estate and edge (RVW-103 reference answer, P01-T14 option A)
- Domain ribblevalewater.example in Azure DNS, changed only through the pipeline. Names: apex and `www` = website; `account` = customer portal; `status` = provider-run status page; mail via Microsoft 365; `campaign` = left over, removed (dangling risk). The billing partner uses a meter-reading API. (Labs use `portal.` and `api.` as lab names; production names are the ones here.)
- DNS: apex alias to the Front Door endpoint; `www` and `account` CNAME to it. TTL 3,600 s normally, lowered to 300 s at least one hour before a planned change. CAA `0 issue "digicert.com"`.
- Certificates: Front Door managed certificates (apex, www, account), minimum TLS 1.2; rotated within 45 days of expiry only while each CNAME points directly at the endpoint. Probe of the served certificate alerts below 30 days. Origin certificate from Key Vault, renewed at 60% of lifetime.
- Edge: Azure Front Door Premium with WAF (Microsoft_DefaultRuleSet 2.1, paranoia level 1); detection mode for 14 days, then prevention; rate limit `/api/*` 300 requests a minute per client address; exclusions only by named rule and field, with owner and review date.
- Origin: Private Link to an internal Standard Load Balancer in UK South; no public address on the origin.
- Health and timeouts: Front Door probes HEAD /ready over HTTPS every 30 s; the load balancer probes HTTP /ready every 5 s and marks a server down on its first non-200 answer; /ready tests the server itself, not the shared database. API timeout 20 s, Front Door origin timeout 30 s.
- Caching: /assets/* 1 year with versioned names; /tariffs public, max-age=300; /status max-age=30, serve stale on origin error; /account/* and /api/* private, no-store, never cached.
- Cost: about £489.39 a month at 30 million requests and 3,000 GB (Front Door Premium base £251.63 + usage + internal LB £13.94; Dec 2026, illustrative, excl. VAT). Alternatives: Application Gateway WAF v2 only ≈ £484.69 (option C); Front Door Standard + Application Gateway ≈ £528 (option B).

## Performance reference (P01-T15)
- First visit, phone on 4G, account page: DNS 30 + TCP 30 + TLS 30 + HTML 32 + CSS/JS 31 + API 44 + browser 100 = 297 ms; 6 round trips = 180 ms (61%); edge and server work 12 ms. Returning visitor 207 ms.
- Assumptions: 30 ms round trip to the nearest edge, 5 ms edge to UK South, 100 ms browser work.
- Target: Largest Contentful Paint 2.5 s at the 75th percentile.

## Conventions carried forward
- Prices in GBP; US-dollar prices converted at £1 = US$1.30, dated and marked illustrative; volatile values live in volatile_facts.html.
- Tools as captured in P01: curl 8.18.0 (certificate errors read `curl: (60) SSL certificate OpenSSL verify result: … (code)`), OpenSSL 3.5.5, nginx 1.28.3, BIND 9.20.24, Docker Engine 29.9.3, ubuntu:26.04.1.
- Lab networks that route between Docker bridges need `com.docker.network.bridge.gateway_mode_ipv4=nat-unprotected` and masquerading off, with each container's default route replaced.

## Still open after P01
- What runs in the two AWS accounts, and who owns it.
- The supplier's own range at contract renewal.
- Whether UK West's non-production block is needed at all.
