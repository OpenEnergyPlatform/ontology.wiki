We use the [Driessen workflow](https://nvie.com/posts/a-successful-git-branching-model/).

# Normal (scheduled) release

1. Create a **release** branch from **dev** branch: `git checkout -b releases/v1.2.3`
2. Update version number in:
    * all `*.omn` files (oeo.omn, the edit modules and the imported modules)
    * _both_ `catalog-v001.xml` files. Attention: there are two catalog files with identical names `src/ontology/catalog-v001.xml` and `src/ontology/edits/catalog-v001.xml`
3. Change heading of the _unreleased_ section in `CHANGELOG.md` with version number and release date.
4. Create two pull requests:
    * from **release** branch to **dev** branch
    * from **release** branch to **master** branch
5. Draft a new release: https://github.com/OpenEnergyPlatform/ontology/releases/new
6. Inform @mglauer before actually pressing the release button.

# Hotfix release

Same workflow as above, but branch from **master** branch instead of **dev** branch.