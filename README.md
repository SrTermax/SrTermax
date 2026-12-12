<a href="https://flye.win">
  <img src="assets/hero.svg" width="100%" alt="SrTermax. Founder of flye.win. One key, every API. A terminal calls the flye.win UUID API while a neon rubber duck floats beside it.">
</a>

<p align="center">
  <a href="https://flye.win"><img src="https://img.shields.io/badge/flye.win-One_key._Every_API.-cdf349?style=for-the-badge&labelColor=0b0c0e" alt="flye.win"></a>
  <a href="https://flye.win/status"><img src="https://img.shields.io/website?url=https%3A%2F%2Fflye.win%2Fhealthz&label=status&up_message=online&down_message=offline&style=for-the-badge&labelColor=0b0c0e" alt="flye.win status"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/srtermax/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://x.com/SrTermax"><img src="https://img.shields.io/badge/X-000000?style=flat&logo=x&logoColor=white" alt="X"></a>
  <a href="https://www.youtube.com/@Sr.Termax"><img src="https://img.shields.io/badge/YouTube-FF0000?style=flat&logo=youtube&logoColor=white" alt="YouTube"></a>
  <a href="https://www.npmjs.com/~trmxv9"><img src="https://img.shields.io/badge/npm-packages-CB3837?style=flat&logo=npm&logoColor=white" alt="npm"></a>
  <a href="https://github.com/SrTermax"><img src="https://komarev.com/ghpvc/?username=SrTermax&style=flat&color=cdf349&label=profile+views" alt="Profile views"></a>
</p>

## flye.win

**One key. Every API.** flye.win is an API marketplace: you create one key and use it across every API in the catalog, with clear limits, predictable pricing, and docs generated straight from the code.

| API | What it does |
| --- | --- |
| [**Stickers**](https://flye.win/apis/stickers) | Search stickers and animated GIFs, with ready-to-use links |
| [**CDN**](https://flye.win/apis/cdn) | Image hosting with public links, organized in projects and folders |
| [**Utils**](https://flye.win/apis/utils) | UUIDs, hashes, Base64, IP lookup. The small things every app needs |

```bash
curl https://flye.win/v1/utils/uuid -H "Authorization: Bearer $FLYE_KEY"
```

**Why developers pick it**

- **One key for everything.** Subscribe only to the APIs you use and authenticate them all the same way.
- **Free plan on every API.** No credit card to start.
- **Test keys** (`flye_test_…`). Integrate and run CI against documented examples without spending quota.
- **Official SDKs** for JavaScript/TypeScript and Python, plus a public **OpenAPI 3.1** spec.
- **Try it in the browser.** Every endpoint has a playground and examples in curl, JS, Python, Go and PHP.
- **Full visibility.** Per-request logs, usage and limits in real time on the dashboard.
- **Pay your way.** Card in BRL or USD, Pix and Pix Automático.
- **Security first.** Two-factor authentication, scoped keys, IP allowlists and per-end-user rate limits.

<p>
  <a href="https://flye.win/register"><img src="https://img.shields.io/badge/Create_a_free_account-cdf349?style=flat-square&labelColor=0b0c0e" alt="Create a free account"></a>
  <a href="https://flye.win/docs"><img src="https://img.shields.io/badge/Documentation-0b0c0e?style=flat-square" alt="Documentation"></a>
  <a href="https://flye.win/docs/sdk"><img src="https://img.shields.io/badge/SDKs-0b0c0e?style=flat-square" alt="SDKs"></a>
  <a href="https://flye.win/openapi.json"><img src="https://img.shields.io/badge/OpenAPI-0b0c0e?style=flat-square&logo=openapiinitiative&logoColor=white" alt="OpenAPI"></a>
  <a href="https://flye.win/status"><img src="https://img.shields.io/badge/Status-0b0c0e?style=flat-square" alt="Status"></a>
</p>

## How I build

I lead flye.win end to end: product, architecture, infrastructure and the developer experience. A few principles I hold the team and the code to:

- **Developer experience is the product.** If the docs need a support ticket to be understood, the docs are wrong.
- **Fast by default.** Every page and every request has a budget, and we measure it.
- **No surprises on the bill.** Limits and prices are public, and quotas are visible before they run out.
- **Secure without friction.** Strong defaults that don't get in the way of shipping.

## Also building

<a href="https://github.com/SrTermax/oxibar">
  <img src="assets/oxibar.svg" width="100%" alt="Oxibar: a Windows 10 taskbar whose icons slide to the center, like Windows 11, and re-center when a new app opens.">
</a>

**[Oxibar](https://github.com/SrTermax/oxibar)** centers the Windows 10 taskbar icons like Windows 11, with transparent, blur and acrylic looks. It's a single native Rust app that uses about 3 MB of RAM and updates itself.

**[HadaGest](https://hadagest.com)** is a business management platform that simplifies operations, orders and customer relationships.

### Open source

**[SrFiberGo](https://www.npmjs.com/package/srfibergo)** scaffolds REST APIs with Go and Fiber.

```bash
npx srfibergo create my-project
```

[![npm](https://img.shields.io/npm/v/srfibergo?style=flat-square&color=555555)](https://www.npmjs.com/package/srfibergo) [![GitHub stars](https://img.shields.io/github/stars/SrTermax/srfibergo?style=flat-square&color=555555)](https://github.com/SrTermax/srfibergo)

**[SrNodeTS](https://www.npmjs.com/package/srnodets)** generates structured Node.js + TypeScript projects.

```bash
npx srnodets my-project
```

[![npm](https://img.shields.io/npm/v/srnodets?style=flat-square&color=555555)](https://www.npmjs.com/package/srnodets)

**[Figma → Lua (MTA)](https://github.com/SrTermax/Conversor-de-Figma-para-Lua-MTA)** is a Figma plugin that turns UI designs into Lua code for Multi Theft Auto: San Andreas.

## Stack

```toml
# stack.toml

[languages]
daily = ["Go", "TypeScript", "Rust"]
also  = ["C++", "Python", "JavaScript", "C#", "PHP"]

[backend]
servers = ["Node.js", "Fiber", "Express"]
data    = ["PostgreSQL", "MongoDB", "MySQL", "SQLite"]

[frontend]
web     = ["React", "Next.js", "Tailwind CSS"]
desktop = ["Electron", "Wails", "Win32"]

[infra]
ship     = ["Docker", "Nginx", "Cloudflare"]
payments = ["Stripe", "Pix"]
tools    = ["Git", "Figma", "Postman"]
```

## Contributions

<img src="https://raw.githubusercontent.com/SrTermax/SrTermax/output/pond.svg" width="100%" alt="SrTermax's contributions in the last year, with current and longest streak. A rubber duck swims across the calendar.">

<br>

<p align="center">
  <img src="assets/duck-footer.svg" width="80%" alt="The SrTermax rubber duck. Stuck on a bug? Explain it to the duck.">
</p>

<p align="center">
  <a href="https://flye.win"><b>flye.win</b></a>
  &nbsp;&nbsp;
  <a href="https://flye.win/docs">Docs</a>
  &nbsp;&nbsp;
  <a href="https://www.buymeacoffee.com/SrTermax">Buy me a coffee</a>
  &nbsp;&nbsp;
  <a href="https://x.com/SrTermax">X</a>
</p>
