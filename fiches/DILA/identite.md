---
entite: DILA
bloc: identite
nom_officiel: Direction de l'information légale et administrative
sigle: DILA
siren: aucun
categorie_juridique: aucun
statut_juridique: Direction d’administration centrale des services du Premier ministre
tutelle:
  - Premier ministre
texte_fondateur: Décret n° 2010-31 du 11 janvier 2010 relatif à la direction de l'information légale et administrative
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000021658499
annee_creation: 2010
siege: Paris
site_officiel: https://dila.gouv.fr/
perimetre: inclus
perimetre_motif: Direction de l’État chargée notamment de diffuser les textes normatifs et de gérer Légifrance.
rattachement: SGG
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/0001945a-3c57-4271-b3cd-38ce8ff2c696
  - sigle, siege, annee_creation: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000918600011
  - statut_juridique, sigle, perimetre, rattachement: https://www.dila.gouv.fr/institution/presentation/qui-sommes-nous
  - texte_fondateur, tutelle, annee_creation, rattachement: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000021658499
---

## Notes

- Les champs siren et categorie_juridique valent aucun. La direction relève de l’État par les services du Premier ministre, sans personnalité morale distincte. L’avis Sirene (p. 1) identifie le service sous le numéro 130009186 et le code 7120.
- Le décret distingue l’autorité du Premier ministre et le rattachement au secrétaire général du Gouvernement, représenté ici par l’identifiant SGG du Secrétariat général du Gouvernement.
