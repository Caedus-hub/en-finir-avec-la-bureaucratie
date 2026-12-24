---
entite: UPJV
bloc: identite
nom_officiel: Université de Picardie Jules Verne
sigle: UPJV
siren: 198013443
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1968
siege: Amiens
site_officiel: https://www.u-picardie.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 2°, « Amiens ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/8175735b-393a-4bea-b633-1087f9af8fb4
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%228175735b-393a-4bea-b633-1087f9af8fb4%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/198013443
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=198013443
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19801344300017
  - nom_officiel, sigle: https://www.u-picardie.fr/mentions-legales
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000853165
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - annee_creation: https://www.u-picardie.fr/lupjv/notre-histoire
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D198013443
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 68-922 du 24 octobre 1968 « constituant une université à Amiens à compter du 01-10-1968 » (JORFTEXT000000853165, JO du 26 octobre 1968) ; les données ouvertes n'en donnent que l'intitulé. Le décret n° 70-1174 du 17 décembre 1970 « portant érection en établissements publics à caractère scientifique et culturel d'universités et centres universitaires », article 1 (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025), érige à compter du 1er janvier 1971 l'université « Amiens » en établissement public. Le code de l'éducation, article D. 711-1, I, 2° (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), cite « Amiens » parmi les établissements auxquels s'applique le statut d'université.
- **annee_creation** : 1968, année du décret qui constitue l'université ; le site de l'université date du 24 octobre 1968 la « naissance officielle de l'université d'Amiens ». Autres dates : le même site indique que l'université de Picardie est « constituée » par un arrêté ministériel du 27 mars 1969, et le décret n° 70-1174 l'érige en établissement public au 1er janvier 1971.
- **nom_officiel** : nom donné par les mentions légales du site. L'annuaire ajoute la ville (« Université de Picardie Jules Verne - Amiens ») ; le décret de 1970 et le code de l'éducation emploient « Amiens ».
- **statut_juridique** : l'article D. 711-1 du code de l'éducation applique « le statut d'université » aux « établissements publics à caractère scientifique, culturel et professionnel » qu'il énumère ; les mentions légales du site parlent d'« établissement public national à caractère scientifique, culturel et professionnel ».
- **tutelle : introuvable.** Aucun des textes lus (décret n° 70-1174 ; code de l'éducation, art. D. 711-1) ne nomme d'autorité de tutelle de l'université, et la page de l'université qui renvoie à ses statuts mène à un espace de fichiers illisible sans JavaScript : ils n'ont pas été lus. L'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siege** : l'annuaire, les mentions légales et Sirene donnent la même adresse, chemin du Thil à Amiens.
- **siren, categorie_juridique** : unité active dans Sirene sous la dénomination « UNIVERSITE AMIENS PICARDIE JULES VERNE », catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne une entreprise active depuis le 10 juin 1970 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE AMIENS PICARDIE JULES VERNE », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
