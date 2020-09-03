We use the [Driessen workflow](https://nvie.com/posts/a-successful-git-branching-model/).

1. Create a **release** branch from **dev** branch: `git checkout -b releases/v1.2.3`
2. Update version number in:
    * all `*.omn` files
    * `catalog-v001.xml`
3. Change heading of the _unreleased_ section in `CHANGELOG.md` with version number and release date.
4. Create two pull requests:
    * from **release** branch to **dev** branch
    * from **release** branch to **master** branch
5. Draft a new release: https://github.com/OpenEnergyPlatform/ontology/releases/new