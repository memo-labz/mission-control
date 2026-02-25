# UPSTREAM

Upstream remote is configured as:

```bash
git remote -v
# upstream https://github.com/abhi1693/openclaw-mission-control.git
```

## One-time import tag

Initial import tag format:

```bash
import/upstream-YYYY-MM-DD
```

## Safe update workflow

```bash
cd /home/memo/dev/mission-control
git fetch upstream
git checkout main
git pull --ff-only origin main

git checkout -b chore/upstream-sync-$(date +%F)
git merge --no-ff upstream/master

# resolve conflicts
# run validation (compose smoke/tests)

git push -u origin HEAD
# open PR into main and merge after review
```

## Notes

- Keep local customizations documented and minimal.
- Prefer env/config toggles over hard forks where possible.
