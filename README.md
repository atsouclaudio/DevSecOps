# Démo DevSecOps — Universitaire-Secure (≈ 8 min)

Dépôt volontairement vulnérable + pipeline CI à 5 contrôles. Chaque contrôle échoue pour une raison précise ;
on applique ensuite les correctifs (dossier `fixed/`) et le pipeline passe au vert.

| # | Contrôle | Outil | Détecte | Correctif |
|---|----------|-------|---------|-----------|
| 1 | Secrets | gitleaks | mot de passe en dur dans `app/db.py` | `os.environ["DB_PASSWORD"]` |
| 2 | SAST | Semgrep | requête SQL en f-string | requête paramétrée `?` |
| 3 | Config | Trivy | conteneur exécuté en root (Dockerfile) | `USER appuser` |
| 4 | Droits | grep | `GRANT ALL` dans une migration | `GRANT SELECT, INSERT, UPDATE` |
| 5 | Tests | pytest | injection `' OR '1'='1` renvoie toute la table | requête paramétrée |

## Déroulé
1. `git init && git add . && git commit -m "init" && git push` → le pipeline est **rouge** (montrer les 5 étapes).
2. Local, rapide : `pytest -q` → `test_injection_ne_renvoie_rien` échoue.
3. Appliquer les correctifs : `cp -r fixed/* .` puis `git commit -am "fix securite" && git push`.
4. Le pipeline est **vert**.

## Point d'attention : l'historique Git
Après le correctif, **gitleaks reste rouge** : le secret est toujours dans l'historique.
Message à faire passer : un secret commité est compromis → le **révoquer / le changer**, pas seulement le supprimer.
(Pour la démo, repartir d'un dépôt neuf avec les fichiers corrigés, ou ajouter la ligne à `.gitleaksignore` en le disant clairement.)

## Local sans CI
```
gitleaks detect --source . 
semgrep --config semgrep.yml --error app/
trivy config --severity HIGH,CRITICAL .
! grep -rniE 'GRANT ALL|SUPERUSER' migrations/
pytest -q
```
Versions des outils à vérifier avant la démo (tout est lancé via `latest`).

Copy-Item fixed\* . -Recurse -Force
git diff
git commit -am "fix securite"
git push