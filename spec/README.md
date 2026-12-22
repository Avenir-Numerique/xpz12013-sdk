# `/spec` — Contrats OpenAPI AFNOR XP Z12-013

Contrats **OpenAPI 3.0.3 v1.4.0** officiels de la norme, source de génération des clients
multi-langues ([`/clients`](../clients)) :

| Fichier | Service | Source AFNOR |
|---------|---------|--------------|
| `flow-service.json` | Flow Service (Annexe A) | `ANNEXE A - XP Z12-013 - Flow_Service-1.4.0-swagger.json` |
| `directory-service.json` | Directory Service (Annexe B) | `ANNEXE B - XP Z12-013 - Directory_Service-1.4.0_et_1.3.0-swagger.json` |

Ce sont les versions `-resolved` (références `$ref` aplaties), directement consommables par
OpenAPI Generator.

Les fichiers restent identiques à ceux de l'AFNOR. Quelques écarts sont compensés à la génération, dans
des copies jetables (voir `scripts/generate-clients.*`) :

- `ProcessingRule` : ajout de `BInt2G`, défini par la norme mais absent de l'énumération du swagger ;
- `FlowType` : maintien de `StateTransactionReport` et `StateTransactionReportLC`, supprimés en v1.4.0,
  pour lire les flux des plateformes en v1.3.0 ;
- `Version.buildVersion` : ajouté comme champ facultatif, car le swagger le dit requis sans le décrire ;
- `ReasonCode` : aplati en chaîne.

> AFNOR® est une marque de l'Association française de normalisation. Ces contrats sont
> redistribués dans le cadre de ce projet open source ; le texte normatif officiel de l'AFNOR
> reste la source faisant foi.
