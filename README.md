# Varne

[![GitHub last commit](https://img.shields.io/github/last-commit/narevai/varne)](https://github.com/narevai/varne/commits)
[![Latest tag](https://img.shields.io/github/v/tag/narevai/varne?label=latest)](https://github.com/narevai/varne/tags)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](LICENSE)

[![Varne dashboard showing monthly hosting costs](docs/images/oss/varne/dashboard.png)](docs/images/oss/varne/dashboard.png)

[![Per-application cost comparison with hosted plans](docs/images/oss/varne/comparison.png)](docs/images/oss/varne/comparison.png)

Varne shows what each app on your Docker host costs to run. It combines your machine’s cost with container usage from Beszel and compares the monthly estimate with hosted subscriptions.

In this sample stack, Immich accounts for **$2.34/month** of the machine’s cost. The catalog lists iCloud+ 2 TB at **$9.99/month**. The **$7.65** difference becomes savings if running Immich lets you cancel that plan. [Read the dashboard](docs/oss/varne/guides/dashboard.mdx)

- [Explore the live demo](https://demo.varne.dev)
- [Getting started](#getting-started)
- [Documentation](https://www.narev.ai/docs/varne/)

## DevLog

**Varne is written by hand.** The docs are fully vibecoded. We welcome hand-written contributions and not welcome slop.

Watch the app take shape, from the first UI to the data pipeline. Each featured recording links to its pull request so you can follow along in the diff.

| <a href="https://youtu.be/QZhYUPvFr_c"><img src="https://i.ytimg.com/vi/QZhYUPvFr_c/mqdefault.jpg" width="160" alt="Watch Cassette Replay for Vercel"></a> | <a href="https://youtu.be/KRvkaM2O2ho"><img src="https://i.ytimg.com/vi/KRvkaM2O2ho/mqdefault.jpg" width="160" alt="Watch Data pipeline"></a> | <a href="https://youtube.com/live/50ahIxMfuJU?feature=share"><img src="https://i.ytimg.com/vi/50ahIxMfuJU/mqdefault.jpg" width="160" alt="Watch Basic UI 1"></a> |
| :---: | :---: | :---: |
| [Cassette Replay for Vercel](https://youtu.be/QZhYUPvFr_c)<br>[#222](https://github.com/narevai/varne/pull/222) | [Data pipeline](https://youtu.be/KRvkaM2O2ho)<br>[#212](https://github.com/narevai/varne/pull/212) | [Basic UI 1](https://youtube.com/live/50ahIxMfuJU?feature=share)<br>[#207](https://github.com/narevai/varne/pull/207) |

<details>
<summary>Five more DevLog episodes</summary>

| Watch | Episode | Pull request |
| --- | --- | --- |
| <a href="https://youtu.be/qYlT9Y-A7Lg"><img src="https://i.ytimg.com/vi/qYlT9Y-A7Lg/mqdefault.jpg" width="160" alt="Watch ConfigManager"></a> | [ConfigManager](https://youtu.be/qYlT9Y-A7Lg) | [#219](https://github.com/narevai/varne/pull/219) |
| <a href="https://youtube.com/live/uE0IJrpH270"><img src="https://i.ytimg.com/vi/uE0IJrpH270/mqdefault.jpg" width="160" alt="Watch Stronger typing part 2"></a> | [Stronger typing part 2](https://youtube.com/live/uE0IJrpH270) | [#217](https://github.com/narevai/varne/pull/217) |
| <a href="https://youtube.com/live/Zfq7MEACyYA"><img src="https://i.ytimg.com/vi/Zfq7MEACyYA/mqdefault.jpg" width="160" alt="Watch Stronger typing part 1"></a> | [Stronger typing part 1](https://youtube.com/live/Zfq7MEACyYA) | [#217](https://github.com/narevai/varne/pull/217) |
| <a href="https://www.youtube.com/watch?v=ZE-k7V4Ymk8"><img src="https://i.ytimg.com/vi/ZE-k7V4Ymk8/mqdefault.jpg" width="160" alt="Watch Basic UI 2"></a> | [Basic UI 2](https://www.youtube.com/watch?v=ZE-k7V4Ymk8) | [#208](https://github.com/narevai/varne/pull/208) |
| <a href="https://youtube.com/live/obq8IIN0epY"><img src="https://i.ytimg.com/vi/obq8IIN0epY/mqdefault.jpg" width="160" alt="Watch Intro and plans for V1"></a> | [Intro and plans for V1](https://youtube.com/live/obq8IIN0epY) | — |

</details>

## Getting started

To see costs for your own containers, start with a Beszel hub that already shows their usage. To explore a populated dashboard first, open the [demo](https://demo.varne.dev).

Save this as `compose.yaml` and start Varne with Docker Compose.


```yaml
services:
  varne:
    image: ghcr.io/narevai/varne:latest
    container_name: varne
    restart: unless-stopped
    ports:
      - "127.0.0.1:8000:8000"
    volumes:
      - ./varne/data:/app/data
      - ./varne/config:/app/config
```

```bash
docker compose up -d
```

<details>
<summary>Use docker run</summary>


```bash
docker run -d \
  --name varne \
  -p 127.0.0.1:8000:8000 \
  -v "$PWD/data:/app/data" \
  -v "$PWD/config:/app/config" \
  ghcr.io/narevai/varne:latest
```

</details>

Open [localhost:8000](http://localhost:8000). Choose **Open Integrations**, add your Docker host and its cost, connect Beszel, then click **Sync**. Open **Dashboard** to find your first application’s estimated monthly cost. [First-host walkthrough](docs/oss/varne/getting-started/quickstart.mdx#connect-your-first-docker-host)

## Screenshots

### Monthly machine costs

[![Monthly self-hosting estimate split into hardware and electricity costs](docs/images/oss/varne/machine-cost-breakdown.png)](docs/images/oss/varne/machine-cost-breakdown.png)

### Hosted plans in the estimate

[![Hosted subscriptions included in the monthly cost comparison](docs/images/oss/varne/hosted-plans.png)](docs/images/oss/varne/hosted-plans.png)

### Self-hosted and hosted costs by application

[![Per-application cost comparison with hosted plans](docs/images/oss/varne/comparison.png)](docs/images/oss/varne/comparison.png)

### Application costs by day

[![Stacked chart of daily costs broken down by application](docs/images/oss/varne/application-history.png)](docs/images/oss/varne/application-history.png)

### Idle capacity by day

[![Daily cost of unused machine capacity](docs/images/oss/varne/idle-history.png)](docs/images/oss/varne/idle-history.png)

### Hardware and electricity inputs

[![Docker source settings for machine price, amortization period, power draw, and electricity rate](docs/images/oss/varne/owned-machine.png)](docs/images/oss/varne/owned-machine.png)

## Features

- Estimate monthly costs for a rented server or your own hardware, including power and the purchase price spread over its useful life.
- See each application’s share of the bill and how much you spend on idle capacity.
- Compare apps with hosted plans. When Grafana and Prometheus both match Grafana Cloud Pro, Varne counts the subscription once. [Supported applications](docs/oss/varne/self-hosted/supported-apps.mdx)

## Architecture

- **Beszel** collects machine and container usage. An agent on your Docker host reports to your Beszel hub.
- **Varne** reads that history from the hub when you sync, applies the machine cost you enter, and stores the results in a local DuckDB database. The dashboard reads from that database. See [Architecture](docs/oss/varne/architecture.mdx) and [Cost methodology](docs/oss/varne/methodology.mdx).

## Demo mode

`DEMO_MODE=true` runs a sample stack on a database and a configuration of its own (`demo.duckdb` and `demo.yaml` next to yours), filled in with made up data once the app is up. Nothing of yours is touched, its configuration cannot be changed, and every start puts the demo back as it was.

```bash
docker run -p 127.0.0.1:8000:8000 -e DEMO_MODE=true ghcr.io/narevai/varne:latest
```

## Help and contributions

- [Report a bug or request an application](https://github.com/narevai/varne/issues/new/choose)
- [Contributor guide](CONTRIBUTING.md)

## License

GNU Affero General Public License v3.0. See [LICENSE](./LICENSE).

## Telemetry

I use telemetry to get a sense of how widely Varne is used.

When Varne starts, it sends one anonymous event to [Umami](https://umami.is): the Varne version, the environment, whether it is a demo, and a random instance id. It sends nothing about your stacks, your sources, your costs, or your keys. As with any request, Umami sees the server's IP address. It is skipped in development.

Turn it off with `ENABLE_TELEMETRY=false`.
