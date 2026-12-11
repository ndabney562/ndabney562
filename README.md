<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/profile-light.svg">
  <img alt="Noah Dabney — Editorial Engineering Studio" src="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/profile-dark.svg" width="100%">
</picture>

<br/><br/>

**Building native Apple apps, Rust-powered simulations, and durable multi-model AI tooling.**

[Flagship Showcase](#flagship-showcase) · [Architecture Map](#ecosystem-architecture) · [Hive Ecosystem](#hive-ecosystem) · [Games & Simulations](#games--simulations) · [Web & AI Tooling](#ai-tooling--web-properties)

</div>

<br/>

## Flagship Showcase

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h3>🌍 World Simulator</h3>
      <p>Continuous-scale Earth simulation from a Bay Ridge block to the solar system.</p>
      <p><code>Rust FFI</code> · <code>Unity 6</code> · <code>WebGL</code></p>
      <p>
        <a href="https://ndabney562.github.io/world-simulator/"><b>Play Live</b></a> ·
        <a href="https://github.com/ndabney562/world-simulator">Repository</a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>🦠 EUGENEICKS</h3>
      <p>Comedic urgent-care wave-survival arcade game for iPhone, iPad, and the web.</p>
      <p><code>TypeScript</code> · <code>Phaser 3.90</code> · <code>SwiftUI</code></p>
      <p>
        <a href="https://ndabney562.github.io/eugeneicks/"><b>Play Live</b></a> ·
        <a href="https://github.com/ndabney562/eugeneicks">Repository</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>📱 HiveMind (Phone App)</h3>
      <p>Phone-first AI assistant routing prompts to Apple Intelligence, Claude, and ChatGPT.</p>
      <p><code>iOS Safari PWA</code> · <code>Apple Shortcuts</code></p>
      <p>
        <a href="https://ndabney562.github.io/hivemind-app/"><b>Open App</b></a> ·
        <a href="https://github.com/ndabney562/hivemind-app">Repository</a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>🎨 HiveDesign</h3>
      <p>Shared SwiftUI design tokens, typography roles, icons, and menu shell for Hive apps.</p>
      <p><code>Swift 6.0</code> · <code>SwiftUI</code> · <code>iOS &amp; macOS</code></p>
      <p>
        <a href="https://github.com/ndabney562/hive-design"><b>Swift Package</b></a> ·
        <a href="https://github.com/ndabney562/hive-kit">HiveKit</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🧱 HiveKit</h3>
      <p>Shared Swift feed sync, Keychain token sharing, JSON stores, and CLI tools.</p>
      <p><code>Swift 6.0</code> · <code>CloudKit</code> · <code>SwiftPM</code></p>
      <p>
        <a href="https://github.com/ndabney562/hive-kit"><b>Swift Package</b></a> ·
        <a href="https://github.com/ndabney562/hive-design">HiveDesign</a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ Auto AI Gen</h3>
      <p>Durable control plane for autonomous multi-model AI engineering workflows.</p>
      <p><code>Python</code> · <code>OpenAI</code> · <code>Anthropic</code></p>
      <p>
        <a href="https://github.com/ndabney562/auto-ai-gen"><b>Repository</b></a>
      </p>
    </td>
  </tr>
</table>

<br/>

## Ecosystem Architecture

```mermaid
flowchart LR
  subgraph Hive["Hive Public Platform"]
    Kit["hive-kit\n(Sync · Auth · Stores)"]
    Design["hive-design\n(Tokens · SwiftUI · Menus)"]
    Phone["hivemind-app\n(iOS PWA · Shortcuts)"]
    Site["hivetempo-site\n(HiveMind AI Home)"]
    Studio["hivemind-studio\n(Social Publishing)"]
    Legal["hivemind-studio-legal\n(Terms & Privacy)"]
    Kit --> Design
    Design --> Site
    Studio --> Legal
    Phone -.->|"companion"| Site
  end

  subgraph Interactive["Games & Simulations"]
    World["world-simulator\n(Rust FFI · Unity 6 · WebGL)"]
    Eugene["eugeneicks\n(Phaser · SwiftUI · Game Center)"]
  end

  subgraph Tooling["AI & Web Properties"]
    Auto["auto-ai-gen\n(Multi-Model Control Plane)"]
    Cozy["cozy-weighted-guide\n(Editorial Gift Guide)"]
    Due["duecheck-privacy\n(On-Device Privacy)"]
  end
```

<br/>

## Public Ecosystem Directory

### Hive Ecosystem

| Project | Role | Stack | Links |
|---|---|---|---|
| **HiveDesign** | Shared SwiftUI design tokens, typography roles, icons & menu shell | Swift 6.0 · SwiftUI | [Repository](https://github.com/ndabney562/hive-design) |
| **HiveKit** | Shared Swift feed sync, Keychain token sharing & JSON stores | Swift 6.0 · SwiftPM | [Repository](https://github.com/ndabney562/hive-kit) |
| **HiveMind (Phone App)** | Phone-first AI assistant routing to Apple Intelligence, Claude & ChatGPT | JavaScript · PWA · Shortcuts | [Open App](https://ndabney562.github.io/hivemind-app/) · [Repository](https://github.com/ndabney562/hivemind-app) |
| **HiveMind AI Site** | Marketing home and privacy documentation for HiveMind AI (HiveTempo) | HTML · GitHub Pages | [Visit Site](https://ndabney562.github.io/hivetempo-site/) · [Repository](https://github.com/ndabney562/hivetempo-site) |
| **HiveMind Studio** | Public home page and privacy policy for social publishing | HTML · GitHub Pages | [Visit Site](https://ndabney562.github.io/hivemind-studio/) · [Repository](https://github.com/ndabney562/hivemind-studio) |
| **HiveMind Legal** | Legal terms, privacy policies & OAuth verification assets | HTML · GitHub Pages | [Visit Site](https://ndabney562.github.io/hivemind-studio-legal/) · [Repository](https://github.com/ndabney562/hivemind-studio-legal) |

### Games & Simulations

| Project | Role | Stack | Links |
|---|---|---|---|
| **World Simulator** | Continuous-scale Earth simulation from Bay Ridge to the solar system | Rust FFI · Unity 6 · WebGL | [Play Live](https://ndabney562.github.io/world-simulator/) · [Repository](https://github.com/ndabney562/world-simulator) |
| **EUGENEICKS** | Comedic urgent-care wave-survival game for iPhone, iPad & web | TypeScript · Phaser · SwiftUI | [Play Live](https://ndabney562.github.io/eugeneicks/) · [Repository](https://github.com/ndabney562/eugeneicks) |

### AI Tooling & Web Properties

| Project | Role | Stack | Links |
|---|---|---|---|
| **Auto AI Gen** | Durable control plane for autonomous multi-model AI workflows | Python · OpenAI · Anthropic | [Repository](https://github.com/ndabney562/auto-ai-gen) |
| **Cozy Weighted Guide** | Editorial affiliate gift guide for weighted plush toys | HTML · Cloudflare Analytics | [Visit Site](https://ndabney562.github.io/cozy-weighted-guide/) · [Repository](https://github.com/ndabney562/cozy-weighted-guide) |
| **DueCheck Privacy** | Public privacy policy confirming zero server storage & on-device data | HTML · GitHub Pages | [Visit Site](https://ndabney562.github.io/duecheck-privacy/) · [Repository](https://github.com/ndabney562/duecheck-privacy) |

<br/>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/dividers/rule-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/dividers/rule-light.svg">
  <img alt="" src="https://raw.githubusercontent.com/ndabney562/ndabney562/main/assets/dividers/rule-dark.svg" width="100%">
</picture>

<sub>Noah Dabney · Brooklyn, NY · Editorial Engineering Studio</sub>

</div>
