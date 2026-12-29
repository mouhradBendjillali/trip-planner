# trip-planner

[English](README.md) · **Français** · [Español](README.es.md) · [日本語](README.ja.md) · [中文](README.zh-CN.md)

Des skills d'agent pour **planifier un voyage de bout en bout**, regroupés en plugin pour [Claude Code](https://claude.com/claude-code) et [Codex](https://developers.openai.com/codex) : un court questionnaire, le bon logement à chaque étape, des vols au départ de votre ville adaptés à votre façon de voyager et à vos horaires de travail, et une page de voyage avec le budget et le calendrier des paiements.

| Skill | Ce qu'il fait |
|---|---|
| [`trip-brief`](skills/trip-brief/) | Le point de départ. Questionnaire (ville de départ, dates, budget, horaires de travail, préférences de logement et de vol, trésorerie), proposition d'itinéraire, puis lance les deux skills ci-dessous et assemble la page de voyage. |
| [`stay-search`](skills/stay-search/) | Logements sur Airbnb et Booking.com. Demande d'abord le type de logement (appartement, hôtel, maison d'hôtes ou ryokan), connaît les règles locales de durée de séjour, compare avec les hôtels, et indique l'annulation et le paiement (maintenant, plus tard ou sur place). |
| [`flight-search`](skills/flight-search/) | Vols depuis votre ville : suggestions d'itinéraire (sens du parcours, billet multi-destinations ou allers simples), escales et vols de nuit selon vos préférences, vérification du fuseau horaire de travail, Kiwi et Google Flights, conseil sur le moment de réserver, et suivi des prix avec alerte en cas de baisse. |
| [`monthly-mansion`](skills/monthly-mansion/) | Locations meublées au mois au Japon (マンスリーマンション) : lit les grilles tarifaires en japonais et ramène chaque devis à un prix total. |
| [`pet-travel`](skills/pet-travel/) | Voyager avec un animal : règles d'entrée lues sur les sources officielles, calendrier de préparation daté, politiques des compagnies, logements qui acceptent les animaux et coût total. |

## Installation

**Claude Code** (plugin) :

```
/plugin marketplace add mouhradBendjillali/trip-planner
/plugin install trip-planner@trip-planner
```

**Codex** (plugin) :

```bash
codex plugin marketplace add mouhradBendjillali/trip-planner
```

Lancez ensuite `codex`, ouvrez `/plugins` et installez `trip-planner`. Ouvrez une nouvelle session pour utiliser les skills.

**Tout agent qui lit des dossiers `SKILL.md`** (copie manuelle) :

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/* ~/.claude/skills/   # Claude Code
cp -r trip-planner/skills/* ~/.agents/skills/   # Codex
```

Nécessite le serveur MCP Playwright ; `flight-search` utilise aussi le serveur MCP de Kiwi.com (`https://mcp.kiwi.com`, sans clé). Le serveur MCP Airbnb ([`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)) est facultatif. Les skills se font référence entre eux : installez-les ensemble.

Ensuite, demandez simplement, par exemple *« aide-moi à planifier 6 semaines au Japon en mars au départ de Paris, budget moyen, je travaille aux horaires de Londres »*, ou une seule partie : *« trouve-moi un condo à Ari, Bangkok, en février, ~1 500 €/mois, avec un bureau »*. Pour appeler un skill directement : `/trip-planner:trip-brief` dans Claude Code, `$trip-brief` dans Codex.

## Langues

Les skills répondent dans la langue dans laquelle vous écrivez. Leurs phrases de déclenchement couvrent l'anglais, le français, l'espagnol, le japonais et le chinois ; les autres langues fonctionnent aussi, l'agent se fie au sens. Les contributions de traductions et de phrases de déclenchement sont les bienvenues.

## Scraping

Ces skills lisent des pages publiques d'Airbnb et de Booking.com via un navigateur, à une échelle personnelle. Le `robots.txt` d'Airbnb interdit son chemin de recherche, et les skills vous demandent avant de passer outre. Ils ne réservent jamais, n'écrivent à aucun hôte et ne soumettent aucun formulaire.

## Contribuer

Les issues et les pull requests sont bienvenues. Lisez d'abord [CONTRIBUTING.md](CONTRIBUTING.md) (en anglais) ; les problèmes de sécurité passent par [SECURITY.md](SECURITY.md).

## Licence

MIT
