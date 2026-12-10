<a href="https://chandanverma.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Chandan Verma, Software Engineer. Two years of Java and Spring Boot at Capgemini; solo builds of a Next.js SaaS and two mobile apps." src="assets/hero-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=19&duration=2600&pause=1100&color=34D399&center=true&vCenter=true&width=720&lines=Event-driven+microservices+on+Java+21+%2B+Spring+Boot+3;Shipping+HookSend%3A+Instagram+comment-to-DM+automation;Two+apps+live+on+the+App+Store+and+Google+Play;Claude+Certified+Architect+%C2%B7+Azure+AZ-204">
    <img alt="Event-driven microservices on Java 21 and Spring Boot 3. Shipping HookSend. Two apps live on the App Store and Google Play. Claude Certified Architect." src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=19&duration=2600&pause=1100&color=047857&center=true&vCenter=true&width=720&lines=Event-driven+microservices+on+Java+21+%2B+Spring+Boot+3;Shipping+HookSend%3A+Instagram+comment-to-DM+automation;Two+apps+live+on+the+App+Store+and+Google+Play;Claude+Certified+Architect+%C2%B7+Azure+AZ-204">
  </picture>
</p>

<p align="center">
  <a href="mailto:chandan@hooksend.in"><img alt="Email chandan@hooksend.in" src="https://img.shields.io/badge/chandan%40hooksend.in-0b1220?style=for-the-badge&logo=minutemailer&logoColor=34d399"></a>
  <a href="https://www.linkedin.com/in/chandan-verma016"><img alt="LinkedIn" src="assets/badges/linkedin.svg"></a>
  <a href="https://chandanverma.vercel.app"><img alt="Portfolio" src="https://img.shields.io/badge/chandanverma.vercel.app-0b1220?style=for-the-badge&logo=vercel&logoColor=22d3ee"></a>
  <a href="https://hooksend.app"><img alt="HookSend" src="https://img.shields.io/badge/hooksend.app-0b1220?style=for-the-badge&logo=instagram&logoColor=a78bfa"></a>
</p>

<br>

```java
@RestController
@RequestMapping("/api/v1/chandan")
class Chandan {

    @GetMapping
    Profile whoami() {
        return new Profile(
            "Software Engineer · ex-Capgemini",       // Oct 2024 – Nov 2026
            "Hyderabad, India · available now",
            List.of("Java 21", "Spring Boot 3", "Kafka", "Next.js", "Flutter", "React Native"),
            List.of("HookSend", "SocialZoom", "Os Magalhaes"),  // built end to end
            "chandan@hooksend.in"
        );
    }
}
```

## Now shipping

<table>
<tr>
<td width="50%" valign="top">

<a href="https://hooksend.app"><img src="assets/hooksend.png" alt="HookSend: someone comments a keyword on Instagram and gets a DM with a product carousel" width="100%"></a>

### [HookSend](https://hooksend.app)

<sub>OWN PRODUCT · JUL 2026 – NOW</sub>

Instagram comment-to-DM automation. Someone comments your keyword, and a second later your DM is in their inbox.

- Webhook to BullMQ pipeline with signature checks, dedup, retries and a dead-letter queue: exactly one reply per comment
- Plan limits enforced at send time, with atomic usage reservations inside database transactions
- AES-256-GCM token encryption, SSRF guards and TOTP two-factor

`Next.js 16` `React 19` `TypeScript` `PostgreSQL` `Prisma` `Redis` `BullMQ` `Docker`

</td>
<td width="50%" valign="top">

<a href="https://github.com/chandanv106/socialzoom"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/socialzoom-dark.png"><img src="assets/socialzoom-light.png" alt="SocialZoom: three iPhone screens showing the chat, feed and profile" width="100%"></picture></a>

### [SocialZoom](https://github.com/chandanv106/socialzoom)

<sub>FREELANCE · JUN – SEP 2026</sub>

A full social app for iOS and Android: feed, stories, reels, direct messages, voice notes and 1:1 calls.

- Calls that ring on a locked phone: WebRTC with a self-hosted TURN relay, CallKit and PushKit on iOS, full-screen intents on Android
- Offline-first: PowerSync mirrors Postgres into on-device SQLite
- Self-hosted Supabase on two VPS, Row Level Security on every table, Codemagic CI/CD

`Flutter` `Dart` `PostgreSQL` `Supabase` `WebRTC` `Python` &nbsp;[Case study →](https://github.com/chandanv106/socialzoom)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

<a href="https://apps.apple.com/app/id6823270295"><img src="assets/osmagalhaes.png" alt="The Os Magalhaes app on three phones: the menu, a dish and a delivered order" width="100%"></a>

### [Os Magalhães](https://apps.apple.com/app/id6823270295)

<sub>FREELANCE · OCT – DEC 2026 · <a href="https://apps.apple.com/app/id6823270295">App Store</a> · <a href="https://play.google.com/store/apps/details?id=pt.osmagalhaes.app">Google Play</a></sub>

Ordering, payment and kitchen operations for a Portuguese restaurant that was taking every order by phone.

- Card payments through Firebase Cloud Functions on Stripe PaymentIntents, with a signature-verified webhook and an emailed receipt, against the restaurant's own live account
- One codebase, four surfaces: the customer app, the kitchen's reception app, a management panel and a courier view
- Staff change prices, mark dishes sold out and set Today's Special themselves; 1,972 tests across 245 files keep checkout honest

`React Native` `Expo` `TypeScript` `Firebase` `Firestore` `Stripe`

</td>
</tr>
</table>

## Earlier builds

**Fleet Operations Command Platform** &nbsp;<sub>`Java` `Spring Boot` `Kafka` `MySQL`</sub><br>
Four services behind 5,000+ units. Transactional outbox with `FOR UPDATE SKIP LOCKED`, Resilience4j around every service call, and 3.5x write throughput from Hibernate batching.

**Sleek Business CRM** &nbsp;<sub>`Next.js` `TypeScript` `Supabase`</sub><br>
Merchant acquisition and workforce CRM with a JSONB custom-fields engine, so a new business vertical needs no migration, and AES-256-GCM on employee banking data.

**Sleek Telecom Provisioning** &nbsp;<sub>`Next.js` `Prisma` `PostgreSQL`</sub><br>
UK broadband ordering: an 8-step funnel on the PXC Partner API, with partner attribution and live order tracking for admins.

## Toolbox

<table>
<tr>
<td><b>Backend</b></td>
<td><picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java,spring,kafka,hibernate,maven,nodejs,fastapi&theme=dark"><img alt="Java, Spring, Kafka, Hibernate, Maven, Node.js, FastAPI" src="https://skillicons.dev/icons?i=java,spring,kafka,hibernate,maven,nodejs,fastapi&theme=light"></picture></td>
</tr>
<tr>
<td><b>Web</b></td>
<td><picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=nextjs,react,ts,js,angular,tailwind&theme=dark"><img alt="Next.js, React, TypeScript, JavaScript, Angular, Tailwind CSS" src="https://skillicons.dev/icons?i=nextjs,react,ts,js,angular,tailwind&theme=light"></picture></td>
</tr>
<tr>
<td><b>Mobile</b></td>
<td><picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=flutter,dart,kotlin,swift&theme=dark"><img alt="Flutter, Dart, Kotlin, Swift" src="https://skillicons.dev/icons?i=flutter,dart,kotlin,swift&theme=light"></picture></td>
</tr>
<tr>
<td><b>Data</b></td>
<td><picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=postgres,mysql,redis,supabase,prisma,sqlite&theme=dark"><img alt="PostgreSQL, MySQL, Redis, Supabase, Prisma, SQLite" src="https://skillicons.dev/icons?i=postgres,mysql,redis,supabase,prisma,sqlite&theme=light"></picture></td>
</tr>
<tr>
<td><b>Infra</b></td>
<td><picture><source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=docker,nginx,linux,azure,cloudflare,git&theme=dark"><img alt="Docker, Nginx, Linux, Azure, Cloudflare, Git" src="https://skillicons.dev/icons?i=docker,nginx,linux,azure,cloudflare,git&theme=light"></picture></td>
</tr>
</table>

## Certified

<a href="https://www.credly.com/badges/cf46a46c-db29-4d9f-b208-b30028a17c39"><img alt="Anthropic: Claude Certified Architect, Professional" src="https://img.shields.io/badge/Anthropic-Claude%20Certified%20Architect-D97757?style=for-the-badge&labelColor=0b1220&logoColor=white"></a>
<a href="https://www.credly.com/badges/a76421f4-fb4d-48e8-9bc6-3f362d972092"><img alt="Anthropic: Claude Certified Developer, Foundations" src="https://img.shields.io/badge/Anthropic-Claude%20Developer-D97757?style=for-the-badge&labelColor=0b1220&logoColor=white"></a>
<a href="https://www.credly.com/badges/601c943e-5e11-4c76-b01c-f93c64b2831c"><img alt="Anthropic: Claude Certified Associate, Foundations" src="https://img.shields.io/badge/Anthropic-Claude%20Associate-D97757?style=for-the-badge&labelColor=0b1220&logoColor=white"></a>
<a href="https://www.linkedin.com/in/chandan-verma016/details/certifications/"><img alt="AZ-204: Azure Developer Associate" src="assets/badges/az-204.svg"></a>
<a href="https://www.linkedin.com/in/chandan-verma016/details/certifications/"><img alt="AZ-900: Azure Fundamentals" src="assets/badges/az-900.svg"></a>
<a href="https://www.linkedin.com/in/chandan-verma016/details/certifications/"><img alt="AI-900: Azure AI Fundamentals" src="assets/badges/ai-900.svg"></a>
<a href="https://www.linkedin.com/in/chandan-verma016/details/certifications/"><img alt="Oracle Certified Associate: Java SE 8 Programmer" src="assets/badges/oca-java.svg"></a>
<a href="https://www.linkedin.com/in/chandan-verma016/details/certifications/"><img alt="Google: Accelerate Development with Antigravity" src="https://img.shields.io/badge/Google-Antigravity-1A73E8?style=for-the-badge&labelColor=0b1220&logo=google&logoColor=white"></a>

## Path

```mermaid
timeline
    2018 – 2021 : BCA, George College, Kolkata
    2021 – 2023 : MCA, GL Bajaj, Noida
                : Oracle Certified Associate, Java SE 8
    2024 : Software Engineer at Capgemini
    2025 : Fleet Operations platform on Kafka
         : Azure AI-900 and AZ-900
    2026 : Azure AZ-204
         : SocialZoom and HookSend, shipped solo
         : Claude Certified Architect, Anthropic
         : Os Magalhaes, live on both app stores
         : Left Capgemini in November, open to work
```

<br>

<p align="center">
  <sub>Up for conversations about backend systems, product builds and new opportunities: <a href="mailto:chandan@hooksend.in">chandan@hooksend.in</a></sub>
</p>
