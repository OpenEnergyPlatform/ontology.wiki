We use the [Driessen workflow](https://nvie.com/posts/a-successful-git-branching-model/).

# Normal (scheduled) release

1. Make sure that all issues and pull requests that should go into the issue are closed and merged. These issues are usually collected in a [release milestone](https://github.com/OpenEnergyPlatform/ontology/milestones).
1. Create a **release** branch from **dev** branch: `git checkout -b releases/v1.2.3`
1. Update version number in:
    * all `*.omn` and `*.owl` files (oeo.omn, the edit modules and the imported modules)
    * _both_ `catalog-v001.xml` files. Attention: there are two catalog files with identical names `src/ontology/catalog-v001.xml` and `src/ontology/edits/catalog-v001.xml`
1. Change heading of the _unreleased_ section in `CHANGELOG.md` with version number and release date. Add a new _unreleased_ section according to the template as well.
1. Create two pull requests:
    * from **release** branch to **dev** branch
    * from **release** branch to **master** branch
1. Draft a new release: https://github.com/OpenEnergyPlatform/ontology/releases/new
1. Inform @mglauer before actually pressing the release button.
1. Close the release milestone.
1. After the release, create new _unreleased section_ in the CONTRIBUTING.md.

# Hotfix release

Same workflow as above, but branch from **master** branch instead of **dev** branch.