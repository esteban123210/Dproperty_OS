---
project: B_RealEstate
title: "Tokenization Program: Regulatory Watch and Trigger Map"
type: legal_watch
status: Draft v1.0 (refresh monthly)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, panama, regulation, smv, watch]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]
> Local-market variable: everything in this note is **Panama-specific** and must not be reused for another jurisdiction.

# Regulatory Watch and Trigger Map

## 1. Where Panama actually stands (as of 2026-12-07)

| Fact | Label | Source |
|---|---|---|
| Panama has **no specific legal regime for tokenized real-world assets**. | `[F]` | Chambers, *Blockchain & Crypto-Assets 2026: Panama*; Pacífica Legal, *State of Crypto 2026* |
| The securities law (Texto Único, Decreto Ley 1 de 1999) **does not mention crypto-assets or tokens**. | `[F]` | Nexo.la; Infobae 2026-10-26 |
| The SMV has said at least twice (2018, 2025) that crypto schemes do not need its licence, and in 2026 that "valor" does not include virtual currencies. | `[F]` press; text unverified `[R]` | Nexo.la; Infobae 2026-10-26; Legal 500 cites SMV Opinion 01-2026 |
| **But** a tokenized interest that behaves like a security (investment, expectation of return from others' efforts) can fall under SMV supervision. | `[A]` strong | Unknown Gravity; Chambers |
| Tokens over non-financial assets such as real estate are structured under **private law**, without DLT-specific rules. | `[F]` | Chambers |
| Token transfer **does not** transfer title where a public deed or registration is required. | `[F]` | Chambers |
| Bill **697** (2022) passed, was vetoed, and the Supreme Court declared it unconstitutional (published July 2023). It is dead. | `[F]` | Nexo.la; Observatorio Blockchain |
| Bill **247** (March 2025) stalled in subcommittee. Two further virtual-asset bills were filed Aug and Oct 2025. None had a first-debate date. | `[F]` press `[R]` verify | Nexo.la; La Estrella |
| **Anteproyecto 314**, "Ley Marco Integral de Tecnologías Financieras", filed 2026-01-13, includes crypto-assets. | `[F]` press | La Estrella |
| SMV is working with the IDB to update the 1999 securities law; the market is asking for tokenization. **No date to send it to the Assembly**; it must first go through consultation and then the MEF, which holds legislative initiative. | `[F]` | Infobae 2026-12-04 |
| GAFILAT warned that delaying a virtual-asset law complicates Panama's FATF evaluation. | `[F]` | La Estrella |

## 2. What this means (the uncomfortable part)

1. **"It is about to become legal" is not supported by the record.** `[A]` The tokenization piece sits in an SMV reform that has not been filed. The fastest-moving pressure (FATF/GAFILAT) produces an **AML and VASP law first**: rules for exchanges and custodians, not an enabling framework for real-estate offerings.
2. **"It is illegal today" is also not accurate.** `[A]` Nothing prohibits it. The real constraint is that a fractional real-estate token sold to the public is probably a **security under the existing law**, which brings registration or an exemption, and a licensed intermediary for distribution.
3. Therefore the realistic routes are: (a) a **counsel-approved pilot under the current securities law** (private placement or registered offering), or (b) wait for one of the scenarios below. Route (a) does not depend on any new law. `[R]` counsel opinion.

## 3. Scenario map: what each outcome unlocks

| Scenario | What passes | What it unlocks for us | What it does NOT unlock | Our readiness move |
|---|---|---|---|---|
| **S0: Nothing passes** | Status quo | Private-law structures; securities-law route via SMV | Public, platform-wide retail sales | Run pilot under existing securities law if counsel signs off |
| **S1: VASP / AML law** (FATF-driven, MEF line, bills 247 et al.) | Licensing of exchanges, custodians, wallet providers | Licensed local custodians and on/off ramps; clarity on stablecoin flows | Rules for issuing real-estate tokens | Switch custody vendor to a licensed local VASP if better; update AML manual |
| **S2: Fintech framework (Anteproyecto 314 or similar)** | Sandbox and fintech licences | Possible sandbox entry for a tokenized offering | Full securities treatment certainty | Have the sandbox application pack ready (from this folder) |
| **S3: Securities-law reform with tokenization (SMV + IDB)** | Tokenized securities recognised; DLT registers; maybe tokenization platform licence | The full program at scale, potentially including secondary trading | Nothing major | Map final text to every `LAW-DEPENDENT` clause in [[04 - Contract and Document Pack]] |

> [!NOTE] Even on "day one" of S3 you will not sell that second
> If the law creates a licence (platform, issuer or intermediary), the licence application itself takes time after the law and its regulations (acuerdos) are published. Preparation cuts weeks of drafting, not the regulator's review. Plan for "first sale = law + regulations + licence or licensed partner". `[A]`

## 4. Signals to watch (owner: compliance role, monthly)

| Signal | Where | Why it matters |
|---|---|---|
| First-debate scheduling for bill 247, the Aug/Oct 2025 bills, Anteproyecto 314 | Asamblea Nacional legislative tracker | Starts the clock on S1/S2 |
| SMV + IDB reform text published for consultation | SMV website, MEF | Earliest look at S3 drafting; submit comments |
| New SMV opinions or acuerdos on tokens | SMV opinions page | May open or close the private-placement route |
| FATF / GAFILAT evaluation calendar | GAFILAT | Drives urgency of S1 |
| Superintendencia de Bancos guidance on trusts holding tokenized participations | SBP | Determines trust route viability |
| Gaceta Oficial publication | gacetaoficial.gob.pa | The actual legal "go" moment |

## 5. Sources

- Infobae, 2026-12-04: https://www.infobae.com/panama/2026/12/04/la-tokenizacion-de-activos-figura-entre-los-principales-cambios-que-solicita-el-mercado-de-valores-de-panama/
- Infobae, 2026-10-26: https://www.infobae.com/panama/2026/10/26/la-superintendencia-del-mercado-de-valores-de-panama-excluye-a-las-criptomonedas-de-su-supervision/
- Nexo.la: https://nexo.la/criptomonedas-fuera-mercado-valores/
- Chambers Practice Guides 2026, Panama: https://practiceguides.chambers.com/practice-guides/blockchain-crypto-assets-2026/panama/trends-and-developments
- Legal 500 Panama Blockchain & Crypto Assets 2026: https://legal500.com/guides/chapter/panama-blockchain-crypto-assets/
- Pacífica Legal, State of Crypto 2026 Panama (PDF)
- La Estrella de Panamá on GAFILAT and Anteproyecto 314: https://www.laestrella.com.pa/economia/gafilat-advierte-a-panama-retrasar-ley-de-activos-digitales-complicara-examen-del-gafi-en-2027-FN27808850
- Unknown Gravity, tokenization in Panama: https://www.unknowngravity.com/en/articulos/asset-tokenization-in-panama

Source quality: press and law-firm guides, collected via search summaries 2026-12-07; full texts not read. `[R]` Counsel to confirm each row before reliance.
