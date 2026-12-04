# MDK website · page content&#32;

Nov 17, 2026 · @Alberto

All copy on the 12 pages of the MDK website design, plus the Store detail template, in page order. Source: the MDK-Landing Figma file and its code prototype, as of the date above.

- Each page starts with its route, the page title used in the prototype and its H1.
- Headings keep their level (H2, H3). Body copy follows the heading it sits under.
- Buttons and links are marked **CTA**. Logos are listed by company name.
- Product UI inside screenshots and demos (dashboards, code in terminals) is left out; it is not page copy.
- Page titles are the prototype's working titles, not final meta titles. Meta descriptions do not exist yet.

## Home

| Route | Page title | H1 |
| --- | --- | --- |
| / | MDK · The open standard for mining software | The open standard for mining software. |

**Eyebrow:** Open, AI-native, sovereign.

Stop rewriting device integrations. Start shipping the apps and agents that run your site. One protocol, one contract per device, from a single miner to gigawatt scale.

**CTA:** Read the docs · See the live demo

**Partners strip:** Manufacturers. Pools. Miners. Announced at Plan ₿ Forum, Lugano, October 2026. **CTA:** Meet the partners

Logos: ACME Swisstech, Bitdeer, Bitmain, Canaan, Elektron, EMCD, F2Pool, Foundry, Heatbit, Luxor, MicroBT, OCEAN, Proto, SpiderPool, Stratum V2.

### H2: Watch one request go from question to action.

Operations Center Lite is a small app built on MDK. It runs on the mock site that ships with every Worker, so the whole loop works without hardware.

**CTA:** Open the full demo

1. 01 · Ask: The app reads the site
2. 02 · Inspect: The agent explains it
3. 03 · Apply: One command, twelve devices
4. 04 · Verify: The site answers back

### H2: Five layers, one contract between them.

Workers translate each device's own protocol. The Kernel coordinates them. The Gateway serves your apps, dashboards and agents. Every hop in between speaks the MDK Protocol over HRPC: encrypted, key-addressed and peer to peer.

| Layer (H3) | Owner | Copy | Packages |
| --- | --- | --- | --- |
| Apps and agents | You build | Your logic: fleet views, automations, dashboards and AI agents. | mdk-app-runtime, mdk-mcp, mdk-react-adapter |
| Gateway | MDK core | Hosts app routes over HTTP. User auth and aggregation live here. | @tetherto/mdk-gateway |
| Kernel | MDK core | Discovers Workers, routes commands, pulls telemetry and health. Stores no telemetry itself. | @tetherto/mdk-kernel |
| Workers | Makers build | One per device type: a contract plus plain handlers. One process runs many devices. |  |
| Devices and services | Your site | Miners, containers, power meters, sensors, pools and price feeds. |  |

Links between layers: HTTP · MCP (requests down, answers up) · HRPC (MDK Protocol) · HRPC (MDK Protocol) · Native protocols (TCP · HTTP · MQTT · Modbus · REST).

- **H3: Peer to peer by default.** HRPC over HyperDHT is the production transport. An isolated profile runs fully air-gapped.
- **H3: Workers own the data.** The Kernel coordinates and routes. Telemetry stays with the Worker that reads it.
- **H3: Agents use the same door.** Dashboards call the Gateway over HTTP. Agents connect through the MCP server. Both read the same contract.

### H2: 18 Workers and 2 apps, ready to install.

Ten of those Workers are built and maintained by the companies that make the machines and run the pools. Every Worker ships with a mock, so you can build before the hardware arrives.

- **H3: Will it run my hardware?** Search a miner, container, power meter, sensor or pool (lookup with filters All, Miners, Containers, Power, Sensors, Pools).
- **H3: Operator agent.** Ask your site questions in plain language and approve the actions it proposes. @tetherto/mdk-app-agent
- **H3: Demo app.** The smallest complete Gateway app. Read it to learn the patterns, then fork it. @tetherto/mdk-app-demo

**CTA:** Browse the Store · Build a worker

### H2: Build it yourself, or ask your agent.

Scaffold a Worker, an app and a dashboard against a mock miner in about 15 minutes. Or install the MDK skills and hand the job to your coding agent.

Tabs: Build it yourself · Ask your agent.

- **H3: What you need.** Node.js 24 or later and npm 11, on macOS or Linux. No hardware: every Worker ships with a mock device.
- **H3: What you get.** A running stack on your laptop: Kernel, Gateway, a Worker reading a mock miner, your first app, and a dashboard on localhost:3030.
- **H3: Agent skills** (Ask your agent tab). The skills teach your agent MDK's conventions, the Worker contract and the UI component props, so it builds the way the docs do.

**CTA:** Follow the full tutorial

Schematic labels (what MDK brings together): Firmware, Containers, Miners, Price feeds, Apps, Pools, Sensors, Power, Native protocols.

### H2: Not another SaaS. A framework you own.

Install MDK, run it on your own infrastructure and build exactly what your site needs.

- No account, no license fee, no lock-in. Apache 2.0.
- Your data stays on your site, air-gapped if you want.
- Core packages on npm under @tetherto.

**CTA:** Read the docs · View on GitHub · Join the Discord

**H3: A release every two weeks. All of it public.** Every version is tagged on GitHub and published to npm, with its docs and changelog in the same release. Links: Changelog (v0.13.1) · Roadmap · GitHub.

Phases: Done · Foundation · May 2026 · Done · Lab testing · July 2026 · Done · On-site testing · October 2026 · Next · 1.0 · Production ready · December 2026.

## Product: Vision

| Route | Page title | H1 |
| --- | --- | --- |
| /vision | Vision · MDK | The next generation of mining software, built in the open. |

**Breadcrumb:** MDK / Vision

Mining software has been closed, rented and rebuilt site by site. MDK is the open foundation for what comes next: one standard that manufacturers, pools, miners and developers build on together, so what one team builds, every site can use.

**Label:** What we believe

### H2: Open by default. A framework, not another SaaS. One contract per device. The makers own their Workers.

MDK is Apache 2.0. The code, the roadmap and every release are public, and a new version ships every two weeks. Anyone can read how it works, run it and change it.

You install MDK, run it on your own infrastructure and own the data. There is no account to create and no service in the middle. Build the tools your site needs instead of renting someone else's.

Every device speaks the same contract, keyed on the firmware that actually controls it. Integrate a device once and every app, dashboard and agent can use it.

The companies that build the hardware build its Worker, and ten Workers already come from them. MDK owns the Kernel, the runtime and the contract, and keeps them neutral for everyone.

### H2: Autonomous operations.

Mining sites are already too large for people to watch machine by machine. The answer isn't more dashboards. It's intelligence that operates. MDK builds that intelligence into the device definition itself: the same contract that labels the UI and validates commands also carries the safety rules, operating limits and recovery steps an agent can act on.

Diagram labels: One contract · Labels the UI · Validates commands · Safety rules · Operating limits · Recovery steps · \[1\] UI · \[2\] Kernel · \[3\] Agent.

**Pull quote:** The file that tells the Kernel what a machine can do also teaches an AI how to reason about it. One contract, no drift, no per-device prompt engineering.

Agents connect like any other client: authenticated, rate-limited and permissioned. Their tools come from the contracts of whatever hardware is on the network, at runtime. When a new device family joins, the agent can already monitor it, diagnose it and act on it. Detection to remediation without a human in the loop, with every action inside the same security envelope people use.

### H2: Margin, not hashrate. Mining first, then everything physical.

Today each part of a site is tuned on its own: firmware tunes chips, cooling holds a setpoint, power follows the contract. Yet a site always has a best configuration, and it moves with power price, hashprice, temperature and machine health.

Finding it takes one live view of everything. That is what MDK gives intelligence.

Mining is the hardest test we know: thousands of machines, real power and real money, every second. The same contract can describe a data center, a battery or a robot. We start where the stakes are clearest.

### H2: What changes when you own the stack.

Hosted mining software rents you a finished dashboard. MDK gives you the parts to build your own, and every part stays in your hands.

|  | Hosted mining software | MDK |
| --- | --- | --- |
| Where it runs | The vendor's cloud | Your own servers, on site or air-gapped |
| Who holds the data | The vendor | You. It leaves your site only if you send it |
| New hardware | Waits for the vendor's roadmap | Install the maker's Worker, or write your own |
| What you pay | Usually per machine, per month | Nothing. Apache 2.0 |
| Building your own tools | Limited to what the API exposes | The full stack: Kernel, Gateway, Workers and apps |
| AI | The vendor's assistant | Any agent, through the MCP server or the Gateway |

### H2: MDK is the layer intelligence uses to read a site and act on it. We're building it in the open, with the people who build the machines.

**CTA:** Read the docs · Build a worker

**Signature:** The MDK team · Tether

## Product: Partners

| Route | Page title | H1 |
| --- | --- | --- |
| /partners | Partners · MDK | Manufacturers. Pools. Miners. Together. |

**Breadcrumb:** MDK / Partners

MDK is an industry standard built by the industry, for the industry: one open way for intelligence to talk to every machine, every pool and every site. These are the companies building it with us.

**Facts:** 15 founding partners · 10 official Workers built · Oct 2026, announced at Plan ₿ Forum, Lugano

Logo wall: ACME Swisstech, Bitdeer, Bitmain, Canaan, Elektron, EMCD, F2Pool, Foundry, Heatbit, Luxor, MicroBT, OCEAN, Proto, SpiderPool, Stratum V2.

### H2: Building a Worker, in their words.

The teams behind the first official Workers, on what it took to build them.

> “What stood out most was Tether’s example code and documentation, which made it easy for us to integrate and build this very quickly.” Todd Sharpe, CTO, Foundry

> “\[W\]e were able to complete most of the development and testing without physical hardware.” Bitmain, on building antminer-mdk-worker

> “The MDK experience has been surprisingly smooth. \[…\] With the AI tools + the skill/docs around the repo, spinning up a new module is pretty fast.” Vincenzo Palazzo, OCEAN

> “Building the Proto Worker for MDK by Tether was a smooth experience. Open source is at the heart of our own mining products \[…\]” Marvin Charles, Developer, Proto Fleet and Proto Rig

### H2: Their machines, their Workers.

Partners build and maintain the Workers for their own hardware and pools, so every MDK app and agent supports them from day one.

| Worker | Maker | Type | Repository |
| --- | --- | --- | --- |
| Antminer | Bitmain | Miner Worker | bitmain-official/antminer-mdk-worker |
| Whatsminer | MicroBT | Miner Worker | whatsminer/whatsminer-mdk-worker |
| SealMiner | Bitdeer | Miner Worker | sealminer/sealminer-mdk-worker |
| LuxOS | Luxor | Miner Worker | LuxorLabs/luxos-mdk-worker |
| Proto | Proto | Miner Worker | block/proto-tether-mdk-worker |
| Foundry USA Pool | Foundry | Pool Worker | foundryservices/foundry-mdk-worker |
| Luxor | Luxor | Pool Worker | LuxorLabs/luxor-mdk-worker |
| OCEAN | OCEAN | Pool Worker | OCEAN-xyz/mdk-wrk-minerpool-ocean |
| SpiderPool | SpiderPool | Pool Worker | SpiderPool-New/spiderpool-mdk-worker |
| EMCD | EMCD | Pool Worker | emcdio/emcd-mdk-worker |

### H2: Now, the products of tomorrow.

MDK is an enabler: new mining products and new business models, beyond the big farms. Two partners already building on it.

- **H3: Heaters that mine.** Heatbit is building Bitwater on MDK: mining hardware made for everyday life, run on the same open standard as a gigawatt site.
- **H3: Open source, building on open source.** We’re bringing MDK into the Stratum V2 proxy, together with the team behind the Stratum V2 Reference Implementation. MDK manages the machines; Stratum V2 keeps carrying the work to the pool. Flow: Machines, MDK, Stratum V2, Pool.

### H2: Three steps, no exclusivity.

1. 01 · Build. **H3: Build your Worker.** Ship it from your own repo, under your own npm scope, with a mock so anyone can try it without your hardware.
2. 02 · Test. **H3: We test it with you.** The MDK team runs it against the conformance checklist and sends feedback until it validates.
3. 03 · List. **H3: It ships as official.** Your Worker appears in the Store as an official Worker, and every app and agent on MDK can use your machines.

### H2: Make your hardware speak MDK.

Open to every manufacturer, pool and miner. No exclusivity and no fees: MDK is Apache 2.0.

**CTA:** Build a worker · Talk to us

## Product: Roadmap

| Route | Page title | H1 |
| --- | --- | --- |
| /roadmap | Roadmap · MDK | From first commit to 1.0, in public. |

**Breadcrumb:** MDK / Roadmap

MDK ships every two weeks. Each release bumps the minor version, patches ship when they can’t wait, and 1.0.0 is the first production-ready release.

### H2: Four phases to production.

| Status | Phase (H3) | Date | Copy |
| --- | --- | --- | --- |
| Done | Foundation | Released end of May 2026 | The stack end to end for the first time. Experimental by design. |
| Done | Lab testing | End of July 2026 | Complete enough to build against end to end in a lab. |
| Done | On-site testing | End of October 2026 | Running on real sites under close watch, with Workers from the hardware makers. |
| Next | Production ready | 1.0.0 · December 2026 | Stable core interfaces, and semantic versioning from here on. |

### H2: Small releases, often, in the open.

| Term | Copy |
| --- | --- |
| 2 weeks | A new minor version every two weeks, tagged on GitHub and published to npm. |
| 0.x to 0.x+1 | Every release bumps the minor version. Patches ship between releases when a fix can’t wait. |
| 1.0.0 | The first production-ready release, with semantic versioning from then on. |
| Scope as we go | Each release ships what’s ready instead of a scope fixed months ahead. The changelog says exactly what landed. |

### H2: Where it goes next.

Direction, not dates. Each item becomes a release when it’s ready.

- **H3: Long-term support lines.** Release lines with a fixed support window, for sites that upgrade on their own schedule.
- **H3: More Workers from the makers.** More device families covered by Workers from the companies that build them.
- **H3: Beyond mining.** The same contract for data centers, energy and other physical infrastructure.

## Product: Live demo

| Route | Page title | H1 |
| --- | --- | --- |
| /live-demo | Live demo · MDK | Operations Center Lite |

**Breadcrumb:** MDK / Live demo

A small MDK app on a mock site: two containers, 120 miners, a power meter and a pool. Ask what’s happening, apply the fix, and watch every call go through MDK.

Interactive demo with steps Ask · Inspect · Apply · Verify (app UI, not page copy).

### H2: Four steps, two MDK calls.

1. &#91;1\] Ask. **H3: The app reads the site.** The Gateway forwards the request to the app, which lists the Workers and pulls metrics from every device.
2. &#91;2\] Inspect. **H3: The agent explains it.** Twelve miners in one part of a container run hot. The pattern, not a single reading, points to airflow.
3. &#91;3\] Apply. **H3: One command, twelve devices.** The operator approves. The app sends the command as the signed-in user; each Worker validates it against its contract.
4. &#91;4\] Verify. **H3: The site answers back.** Every Worker confirms its command, and fresh telemetry shows temperatures and power coming down.

### H2: The same stack, on your laptop.

The mock environment speaks the real wire protocols, so what you build here runs on a real site.

- **Build an app. H3: Make your own Operations Center.** Scaffold an app, read telemetry, send commands, add a UI.
- **Build a worker. H3: Bring a device that isn’t covered yet.** A contract, plain handlers and a mock. Then it works everywhere.

## Developers: Docs

| Route | Page title | H1 |
| --- | --- | --- |
| /docs | Docs · MDK | Docs |

**Breadcrumb:** MDK / Developers / Docs

Run MDK, build Workers and apps, and teach your agent the conventions. The docs are versioned with every release.

Filter field placeholder: Filter: worker, gateway, rbac…

### H2: Start here

Install the CLI, then build a Worker, an app and a dashboard against a mock miner in about 15 minutes.

Links: Install the CLI · Build your first app (15 min) · Build with your agent

**Directory (H3 groups and their links)**

| Group | Links |
| --- | --- |
| Concepts | What MDK is, Architecture, Control plane, Scalability |
| Build Workers | Build a third-party Worker, Test a new Worker, Run your Worker with the CLI |
| Build apps | Gateway apps, Your first app with a UI, All guides |
| Reference | CLI commands, Supported Workers, Supported apps, All reference |
| Community | Roadmap, Repositories, Contributing and governance, Report a vulnerability |

### H2: For your agent

Give your coding agent the whole docs in one file, plus the MDK skills for conventions and component props.

## Developers: Store

| Route | Page title | H1 |
| --- | --- | --- |
| /store | Store · MDK | Store |

**Breadcrumb:** MDK / Developers / Store

Workers and apps for any MDK stack. Every Worker’s contract validates against the schema, and every one ships with a mock.

Search placeholder: Search 18 Workers and 2 apps. Source filter: All · Official · Built by Tether. Count: 20 listings. Device type filter: All 20, Miners 6, Containers 2, Power meters 3, Sensors 1, Pools 6, Apps 2.

**H2: Official workers (10). H3: Built by the companies that make the machines.** 10 Workers maintained by their makers and pools, tested against the MDK contract. Install one and every app and agent on your stack supports that hardware. **CTA:** Browse official workers

**Listings (each card links to its detail page; group headings are H2)**

| Group | Listing | Models or coin | Source |
| --- | --- | --- | --- |
| Miners | Antminer | All models | Official worker |
| Miners | Whatsminer | All models | Official worker |
| Miners | SealMiner | A2, A3, A4 | Official worker |
| Miners | LuxOS | LuxOS firmware | Official worker |
| Miners | Proto | R2 | Official worker |
| Miners | Avalon | A1346 | Built by Tether |
| Containers | Antspace | HK3, IMM | Built by Tether |
| Containers | Bitdeer D40 | D40-A1346, D40-M30, D40-M56, D40-S19XP | Built by Tether |
| Power meters | ABB | B23, B24, M1M20, M4M20, REU615 | Built by Tether |
| Power meters | Schneider Electric | P3U30, PM5340 | Built by Tether |
| Power meters | SATEC | PM180 | Built by Tether |
| Sensors | Seneca | Z-4RTD-2 | Built by Tether |
| Pools | Foundry USA Pool | FOUNDRY-BTC | Official worker |
| Pools | Luxor | LUXOR-BTC | Official worker |
| Pools | OCEAN | OCEAN-BTC | Official worker |
| Pools | SpiderPool | SPIDERPOOL-BTC | Official worker |
| Pools | EMCD | EMCD-BTC | Official worker |
| Pools | F2Pool | F2POOL-BTC | Built by Tether |
| Apps | Operator agent: Ask your site questions in plain language and approve the actions it proposes. | @tetherto/mdk-app-agent | Built by Tether |
| Apps | Demo app: The smallest complete worked example of a Gateway app, mounted at /apps/demo. Read it to learn the patterns, then fork it. | @tetherto/mdk-app-demo | Built by Tether |

**Label:** Featured app

### H2: Operator agent

Ask your site questions in plain language and approve the actions it proposes. **CTA:** Get the app · Built by Tether

### H2: List your Worker or app

Ship it from your own repo under your own npm scope. To list it here, open an issue or add a row to external-workers.json in the MDK repo. Run mdk validate worker --smoke first. Workers maintained by their makers are listed as official.

**CTA:** Open the listing file

## Developers: Store detail (template, 20 pages)

| Route | Page title | H1 |
| --- | --- | --- |
| /store/{listing}, e.g. /store/antminer | {Listing} · Store · MDK | {Listing name}, e.g. Antminer |

**Breadcrumb:** MDK / Developers / Store / {Listing}

Maker line: by {maker} · maintained by {maker or Tether} (apps: {package} · maintained by Tether). Badges: Official worker or Built by Tether · Mock included (apps: Gateway app) · Contract validated (apps: UI included). **CTA:** Copy install command · View source

### H2: About

One sentence per listing type:

- **Miner:** Connects {maker} {name} miners to MDK through the vendor's own API. Telemetry, health and commands are declared in its contract, and it ships with a mock miner.
- **Container:** Connects {name} containers to MDK. What it reads and controls is declared in its contract, and a mock container is included.
- **Power meter:** Reads {name} power meters over their native Modbus interface, so apps see site power next to every miner.
- **Sensor (Seneca):** Reads Seneca RTD temperature modules over Modbus, for intake and ambient temperatures across the site.
- **Pool:** Brings pool-side data from {name} into MDK over its REST API, next to what the site itself reports.
- **Operator agent:** An operator agent for your site: ask questions in plain language and approve the actions it proposes. Its UI calls the agent sessions API at the Gateway root.
- **Demo app:** The smallest complete worked example of a Gateway app, mounted at /apps/demo. Read it to learn the patterns, then fork it.

### H2: Install · H2: Check it

Install and validate commands for the listing.

**Details panel:** Type · Models (Coin for pools) · Listing · Maintainer (MDK core team, Tether for Tether-built listings) · Source (repository).

## Developers: Build a worker

| Route | Page title | H1 |
| --- | --- | --- |
| /build-a-worker | Build a worker · MDK | Build a Worker |

**Breadcrumb:** MDK / Developers / Build a worker

A Worker makes a device speak MDK. It’s a small package: a contract that declares what the device can do, and plain handlers that talk to the device’s own API. Ship it, and every app, dashboard and agent on MDK can use your hardware.

**CTA:** Read the full guide · See existing Workers

On this page: At a glance · Before you start · Seven steps · Conformance checklist · Ask your agent

### H2: At a glance

- &#91;1\] A contract: mdk-contract.json declares the device’s telemetry, commands, health and errors.
- &#91;2\] Plain handlers: Small async functions that call the vendor API. No base classes, no MDK concepts inside.
- &#91;3\] A mock: A tiny server that mimics the device, so anyone can run your Worker without hardware.

### H2: Before you start

- Node.js 24 or later and npm 11.
- The MDK CLI: npm install -g @tetherto/mdk-cli
- Your device’s native API documentation, whatever it speaks: HTTP, TCP, Modbus or MQTT.

### H2: Seven steps

1. **H3: Scaffold the package.** The CLI creates the Worker in workers/my-miner with a mock device and adds it to spec.workers in your mdk.yaml.
2. **H3: Write the device client.** src/client.js is plain I/O against your vendor’s native API: no MDK concepts, no base classes. Handlers read each device’s config from @tetherto/mdk-worker/device, and every device gets its own module registry, so you never write a per-device factory. Note, **Physical safety.** Give every device call a finite timeout, and never auto-retry a physical command.
3. **H3: Declare the contract.** Contract version 1 has two parts. metadata names the provider, device family, brand and supported models. capabilities lists telemetry, commands, health and errors; each entry has a name, a handler path, a description and optional params, unit, constraints and verify.
4. **H3: Write the handlers.** A handler is async (params) => value. A command’s return value becomes its result; a thrown error becomes { status: ’FAILED’, error } with a stable ERR\_\* code from capabilities.errors. Every Worker also answers health with reachable, lastSuccessAt, lastError and lastErrorAt. The runtime checks required, type, enum, min and max before your handler runs. constraints is metadata only, so enforce cooldowns inside the handler.
5. **H3: Build a mock device.** mock/server.js is a standalone server that mimics the vendor API, with no MDK code in it. It lets anyone run, test and demo your Worker without the hardware.
6. **H3: Test and validate.** Unit tests run your handlers against the mock. Then the CLI checks the package statically and, with --smoke, calls every handler against the bundled mock. Both exit 1 on any problem, so the same commands work as a CI gate.
7. **H3: Ship it and list it.** Publish from your own repo, under your own npm scope. Operators add it to their stack with one command, or declare it in mdk.yaml. To appear in the Store, open an issue or add a row to external-workers.json.

### H2: Conformance checklist

What reviewers look for before a Worker goes into the Store.

- The contract validates against the MDK JSON Schema.
- Descriptions state the real boundary of each reading and command, units included.
- Every device call has a timeout, and no physical command retries on its own.
- Handlers validate what the schema can’t, such as cooldowns between commands.
- Commands emit audit events, so every change on a site can be traced.
- The mock runs with no hardware, so anyone can try the Worker.

### H2: Or hand it to your agent

MDK is designed so that a device spec handed to a coding agent comes back as a working Worker, with no framework internals to learn.

**Then ask:** Build an MDK Worker for the device in ./specs/vendor-api.pdf. Declare power, hashrate and temperature telemetry and a setPowerMode command, include a mock, and make mdk validate worker --smoke pass.

## Developers: Build an app

| Route | Page title | H1 |
| --- | --- | --- |
| /build-an-app | Build an app · MDK | Build an app |

**Breadcrumb:** MDK / Developers / Build an app

Apps are where your logic lives: dashboards, automations and agents. An app runs in its own process, reads telemetry and sends commands through the MDK client, and the Gateway serves its routes.

**CTA:** Read the full guide · See an app running

On this page: At a glance · How an app fits · Six steps · Reference apps · Ask your agent

### H2: How an app fits

The Gateway reads only your app’s route table and forwards each request to it over HRPC. A Gateway serves exactly the apps your stack declares in spec.apps, and nothing else.

- **H3: Its own process.** Each app runs under @tetherto/mdk-app-runtime. No app code runs inside the Gateway.
- **H3: Reads and acts through MDK.** The MDK client pulls telemetry and sends commands that Workers declared in their contracts.
- **H3: Ships its own UI.** The dashboard picks your app up automatically. Installing an app needs no dashboard change.

Request flow: Browser or agent → HTTP → Gateway /apps/ops → HRPC → Your app → mdk-client → Kernel → HRPC → Workers.

### H2: Six steps

1. **H3: Scaffold the app.** The CLI writes apps/ops, links it into package.json, adds it under spec.apps and grants its Kernel access in spec.rbac. Use --flat for a standalone app repo.
2. **H3: Read the site.** A controller is an async function (req). Pull a device’s metrics with pullTelemetry(deviceId, ’metrics’); for fleet totals, list the Workers, pull each device and sum. Ask for { type: ’logs’ } when you need history.
3. **H3: Send commands.** Commands go to the device’s Worker, which validates them against its contract. Through req.mdk the command runs as the signed-in user; through the app’s own client it runs as the app’s service account, app:ops.
4. **H3: Run it.** Routes are served under /apps/ops unless you set mount. Start just the app, or the whole stack, then call it.
5. **H3: Add a UI.** ui/index.js default-exports defineMdkApp from @tetherto/mdk-react-adapter. The dashboard lists apps from /app-ui.json, so a restart is enough to show yours. Start by editing ui-src/pages/overview-page.tsx.
6. **H3: Ship it.** Validate, then publish to npm or GitHub. Anyone can add your app to their stack, and you can list it in the Store.

### H2: Reference apps

Two public apps show the patterns end to end. Read them before you start yours.

- **H3: Demo app.** The smallest complete worked example of a Gateway app, mounted at /apps/demo. tetherto/mdk-app-demo
- **H3: Operator agent.** An agent app with its own sessions API, mounted at the Gateway root. tetherto/mdk-app-agent

### H2: Or ask your agent

The app creation skill teaches your agent the scaffolding, the controller shape and the UI component props.

**Try:** Create an MDK app called heat that lists every miner above 85 °C, groups them by container, and adds a button that switches the selected miners to low power. Add an overview page to the dashboard.

## Resources: Blog

| Route | Page title | H1 |
| --- | --- | --- |
| /blog | Blog · MDK | Blog |

**Breadcrumb:** MDK / Resources / Blog

Release notes, engineering deep dives and news from the people building MDK.

**Featured post (H2): Ten Workers, built by the people who build the machines.** Ecosystem · October 2026 · 6 min read. Bitmain, MicroBT, Bitdeer, Luxor, Proto, Foundry, Ocean, SpiderPool and EMCD now maintain MDK Workers for their own hardware and pools. Here’s what that changes for operators. **CTA:** Read the post

**Post index (newest first; titles are H3)**

| Date | Category | Read time | Title | Summary |
| --- | --- | --- | --- | --- |
| Nov 2026 | Community | 4 min read | MDK at btc++ Seoul | Hackathon challenges, workshops and what builders shipped on MDK in a weekend. |
| Oct 2026 | Engineering | 5 min read | Why Workers are keyed on firmware, not hardware | The real control surface of a miner is its firmware. The Worker model follows it. |
| Oct 2026 | Tutorial | 8 min read | Build a Worker with your coding agent | Hand your agent a device spec and the MDK skills, and get back a Worker that passes validation. |
| Oct 2026 | Release | 3 min read | Release notes: v0.13 | What landed in the latest two-week release, and what’s next on the way to 1.0. |
| Sep 2026 | Engineering | 7 min read | HRPC: why MDK doesn’t speak HTTP inside the site | Encrypted, key-addressed and peer to peer: a tour of the transport between Gateway, Kernel and Workers. |
| Apr 2026 | Announcement | 4 min read | Introducing MDK | An open standard for mining infrastructure: one protocol, one contract per device, one modular stack. |

## Resources: Changelog

| Route | Page title | H1 |
| --- | --- | --- |
| /changelog | Changelog · MDK | Changelog |

**Breadcrumb:** MDK / Resources / Changelog

A new minor release every two weeks. Here’s what landed in each one.

**CTA:** All tags on GitHub · Roadmap

**Releases (version is H2, release title is H3; each ends with the CTA Release on GitHub)**

| Version | Date | Title | Changes |
| --- | --- | --- | --- |
| v0.13.1 (Latest) | November 2026 | Patch release | Fixed: Fixes on the 0.13 line. See the tag for the full list. |
| v0.13.0 | October 2026 | Live demo on the mock environment | Added: Operations Center Lite runs on the mock site that ships with every Worker. Docs: Live demo embedded in the docs and on the website. |
| v0.12.0 | October 2026 | A fifteen-minute quickstart | Added: Build your first app: a Worker, an app and a dashboard against a mock miner. Added: Evaluation harness for coding agents building on MDK. |
| v0.11.0 | October 2026 | The CLI on npm | Added: @tetherto/mdk-cli published to npm. Added: Skill for creating apps with your coding agent. |
| v0.10.0 | 5 October 2026 | App development standard | Added: One standard for app scaffolding, structure and reading polled data. Docs: Validation suite published in the docs. |
| v0.9.0 | 23 September 2026 | Site security blueprint | Added: Security blueprint: threat model and responsibility matrix. Added: Sizing skill for planning a deployment. Changed: Repository clean-up. |

## Resources: Discord

| Route | Page title | H1 |
| --- | --- | --- |
| /discord | Discord · MDK | Build with the people building MDK. |

**Breadcrumb:** MDK / Resources / Discord

The MDK community meets on the Tether developers Discord: core maintainers, the teams behind partner Workers, and builders shipping apps on MDK.

- **H3: Get unstuck.** Questions about Workers, apps, the Gateway or the CLI, answered by the people who wrote them.
- **H3: Show your work.** Share the Worker or app you built and get feedback before you list it in the Store.
- **H3: Hear it first.** Release notes every two weeks, breaking-change notices and roadmap updates.

**Join card (H2): Ask, share, ship.** Get help when a Worker won’t validate, show what you built, and hear about every release first. Invite: discord.gg/tetherdev. **CTA:** Copy · Join the Discord

### H2: More ways in

| Link | Title (H3) | Copy |
| --- | --- | --- |
| GitHub | Issues | Report a bug or ask for a doc that’s missing. |
| Docs | Contributing | How to propose changes, plus governance and the code of conduct. |
| Security | Report a vulnerability | Private reporting through GitHub security advisories. |
| X | @MDK\_tether | Releases, demos and news. |

## Shared: navigation and footer

The header and footer appear on every page.

**Header:** MDK logo · Product · Developers · Resources · GitHub · **CTA:** Get started

| Menu | Item | Description |
| --- | --- | --- |
| Product | Vision | Why MDK exists and where it goes next |
| Product | Partners | The founding partners behind the standard |
| Product | Roadmap | Four phases to 1.0, shipped in the open |
| Product | Live demo | Operations Center Lite on a mock site |
| Developers | Docs | Guides, tutorials and reference |
| Developers | Store | 18 Workers and 2 apps to install |
| Developers | Build a worker | Make any device speak MDK |
| Developers | Build an app | Dashboards, automations and agents |
| Resources | Blog | Releases, engineering and news |
| Resources | Changelog | What landed in every release |
| Resources | Discord | Talk to the people building MDK |

**Footer:** The open standard for mining software. Open source, Apache 2.0, a release every two weeks.

- Product: Vision, Partners, Roadmap, Live demo
- Developers: Docs, Store, Build a worker, Build an app, GitHub
- Resources: Blog, Changelog, Discord, X
- © 2026 MDK by Tether. Apache 2.0. · Privacy · Legal and regulatory
