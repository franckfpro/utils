---
title: Stop Vibe Coding : un meilleur usage de l'IA
id: coding-with-ia-tutorial
aliases:
  - Stop Vibe Coding : un meilleur usage de l'IA
  - AI Blueprint
  - Workflow IA pour développeurs
tags:
  - stoicisme
  - productivite
type: reference
status: termine
created: 2026-08-10
updated: 2026-10-19
up: "[[README]]"
related:
  - "[[developper-esprit-critique]]"
  - "[[proactivite-stoicienne]]"
  - "[[methode-evaluation-outils-it]]"
  - "[[gestion-du-temps]]"
---

# Stop Vibe Coding : un meilleur usage de l'IA

Le "vibe coding" (prompt unique sans plan, acceptation aveugle du code généré) est contraire aux pratiques réelles de l'industrie. Les ingénieurs qui utilisent l'IA appliquent des workflows stricts où **l'humain reste l'architecte et le gatekeeper** : l'agent écrit le code, mais l'humain planifie, décide, vérifie et fusionne. L'objectif de la vidéo : démontrer un workflow concret, AI Blueprint, open source, sur un projet réel.

> "In the actual industry, it couldn't be further from the truth. Real engineers have a very specific and strict workflow that allows them to be in full control."

## AI Blueprint en bref

- Overlay (surcouche) à ajouter à un projet fraîchement scaffoldé (Next.js, Express, etc.) — installé via `npx create-ai-blueprint@latest`.
- Génère une structure `docs/` versionnée avec l'application : PRD, architecture, stack, conventions, tasks, glossaire.

## Les 5 règles d'or du workflow

1. **Planifier d'abord** : PRD + architecture avant tout code généré.
2. **L'IA comme outil, pas comme magicien** : l'humain reste architecte et gatekeeper.
3. **Contexte riche** : fournir stack, conventions, exemples pour guider l'agent.
4. **Vérifier systématiquement** : review humaine obligatoire avant merge.
5. **Itérer par petits pas** : commits atomiques, tests continus.

## Liens & Concepts

- [[AI Blueprint]] — projet open source de Brad Traversy
- [[Workflow IA]] — méthodologie de travail avec agents
- [[Vibe Coding]] — anti-pattern à éviter

---

## Voir aussi

- [[README]]
- [[developper-esprit-critique]]
- [[proactivite-stoicienne]]
- [[methode-evaluation-outils-it]]
- [[gestion-du-temps]]