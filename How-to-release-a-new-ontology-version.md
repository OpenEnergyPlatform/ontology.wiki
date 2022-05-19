We use the [Driessen workflow](https://nvie.com/posts/a-successful-git-branching-model/).

# Normal (scheduled) release

1. Make sure that all issues and pull requests that should go into the issue are closed and merged. These issues are usually collected in a [release milestone](https://github.com/OpenEnergyPlatform/ontology/milestones). Also have a look at [stale and merged branches](https://github.com/OpenEnergyPlatform/ontology/branches/stale), to ensure a tidy repository. (Note that we want to keep the two specific branches feature/geo and feature/sector-and-sector-concepts because they contain conceptual work we don't want to lose. [Reasoning](https://raw.githubusercontent.com/wiki/OpenEnergyPlatform/ontology/oeo-dev-docs/2021-03-10_OEO-dev-15.pdf))
1. Make sure that all automated tests are successful
1. Create a **release** branch from **dev** branch: `git checkout -b releases-v1.2.3`
1. Update version number in VERSION file
1. Change heading of the _unreleased_ section in `CHANGELOG.md` with version number and release date.
1. Create two pull requests:
    * from **release** branch to **dev** branch
    * from **release** branch to **master** branch
1. Merge both pull requests at _the same time_.
1. Draft a new release: https://github.com/OpenEnergyPlatform/ontology/releases/new
1. Inform @mglauer before actually pressing the release button.
1. Close the release milestone.
1. After the release, create new _unreleased section_ in the CHANGELOG.md.

# Hotfix release

Same workflow as above, but branch from **master** branch instead of **dev** branch.