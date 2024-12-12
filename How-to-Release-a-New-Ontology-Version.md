
We use the [Driessen workflow](https://nvie.com/posts/a-successful-git-branching-model/).

# Prior to the Release  


* About two weeks before release day, review open issues in the corresponding [release milestone](https://github.com/OpenEnergyPlatform/ontology/milestones) and check their status, if necessary, by commenting on the issue. From experience, this notice length is reasonable to check on the issue status, allow for implementation, or assess whether to postpone the issue to the next release milestone (the latter should be avoided if possible).

* About a week before release day, start a new [discussion](https://github.com/OpenEnergyPlatform/ontology/discussions) to ensure three members from the oeo-release-team have the capacity to complete the release on release day. This includes two team members performing the release and _reviewing the merge from release branch to dev branch_ and another member _reviewing the merge from release branch to master branch._

* About 2-3 days before release day, repeat the issue review to avoid unresolved issues on release day and reconcile in oeo-release-team [discussion](https://github.com/orgs/OpenEnergyPlatform/teams/oeo-release-team) if the release should proceed as planned or postponed.

* On release day, start the release early to ensure sufficient time for reviews and follow the checklist for a 'Normal (scheduled) release' below.

* The scheduled releases are always in the first week of months March, May, July, October, December.

# Normal (Scheduled) Release


1. Make sure that all issues and pull requests that should go into the issue are closed and merged. These issues are usually collected in a [release milestone](https://github.com/OpenEnergyPlatform/ontology/milestones). Also have a look at [stale and merged branches](https://github.com/OpenEnergyPlatform/ontology/branches/stale), to ensure a tidy repository. (Note that we want to keep the two specific branches feature/geo and feature/sector-and-sector-concepts because they contain conceptual work we don't want to lose. [Reasoning](https://raw.githubusercontent.com/wiki/OpenEnergyPlatform/ontology/oeo-dev-docs/2021-03-10_OEO-dev-15.pdf))

1. Create a **release** branch from **dev** branch
    * run `git pull` on **dev** branch before branching off on your local computer, so that the latest changes are included in the release branch
    * run `git checkout -b releases-v1.2.3` to create and switch to the release branch
    * run `git push --set-upstream origin releases-v1.2.3` to push branch to GitHub
1. Update version information in
    * VERSION file (version number)
    * CITATION.cff (version number and release date)
1. Change heading of the _unreleased_ section in `CHANGELOG.md` with version number and release date.
    * If any of the _added_/_changed_/_removed_ sections is empty, remove that section.
1. As part of the review process:
    * check changelog, e.g. for typos, unnecessary spaces, if PR numbers are in order
    * in protege check manually, if you notice any odd occurences in class tree or object properties (asserted and inferred)
    * reason the ontology in Protégé
    * carefully check all oeo-modules check if there are "runaway" classes or object properties (see also step 4 of the [review workflow](https://github.com/OpenEnergyPlatform/ontology/wiki/Pull-request-workflow#reviewer-guide-check-changes-introduced-by-a-pull-request))
    * validate that all the new labels an definitions have their respective language labels. i.e. @en for english. Regular expressions can be used to find all cases where this should be checked. Example: replace `rdfs:label\s*"(.*)"` with `rdfs:label "($1)@en`.
1. Create two pull requests:
    * from **release** branch to **dev** branch, named: "Release v1.2.3 to dev branch"
    * from **release** branch to **master** branch, named: "Release v1.2.3 to master branch"
1. Make sure that all automated tests are successful
1. Merge both pull requests at _the same time_. Do not delete release branch for documentation purposes.
1. Close the release milestone.
1. Open new release milestone. 
1. Draft a new release: https://github.com/OpenEnergyPlatform/ontology/releases/new. Ideally use a draft or set as a pre-release for now. <br>④ Summarize key changes <br>⑤ Link to heading of current release in `CHANGELOG.md` <br>
1. After saving the draft or publishing the pre-release wait for the workflow to complete. 
* The status of the run can always be found here: https://github.com/OpenEnergyPlatform/ontology/actions/workflows/PostReleaseScripts.yml
* This should take around 10 minutes
13. Review the workflow files and check whether they have the correct file structure
14. Update the release status: This should be the box `Set as the latest release`
15. Press the green `Publish release` button

![release_final](https://user-images.githubusercontent.com/54852694/199493951-82827c30-5efc-4687-900f-f9b20db0ec36.png)

16. After the release - on the `dev` branch -, create new _unreleased section_ in the CHANGELOG.md. This should be done with first contextual PR on dev and not a designated PR to just add _unreleased section_.


```
## [2.X.X] - 20XX-XX-XX

### Added
### Changed
### Removed

```
17. Add the build files to the release. Go to Actions and click on the OEO CI pipeline of this release tag (you need to wait for the pipelines to finish):
![grafik](https://github.com/OpenEnergyPlatform/ontology/assets/86229326/1a70864b-6752-4741-b878-1cd764dec79d)

And download the "build files":

![grafik](https://github.com/OpenEnergyPlatform/ontology/assets/86229326/e8e83e39-9038-4f7b-b014-6195743f19d6)

Now go to the Actions but instead to the "Post Release Scipts" and download the file "existing-terms-and-definitions" :

![grafik](https://github.com/OpenEnergyPlatform/ontology/assets/86229326/7f0fca12-b9b9-45cb-adb1-3eac6efdae50)

Now edit the release you just made and attach both files "existing-terms-and-definitions.zip" and "build-files.zip" to the release artifacts

![grafik](https://github.com/OpenEnergyPlatform/ontology/assets/86229326/b123d46a-1b0d-47a8-bb11-cbcf17a4ea02)


18. Inform @adelmemariani and @jh-rli that a new OEO version is released and that the OEO viewer needs to be compiled

_**End of release process**_

## Checklist Template
This is a checklist for the release that can be used e.g. in the thread of the release oeo-release-team.
```
1. [ ] All issues closed and all pull requests merged that are part of the release milestone.
2. [ ] Branch `releases-v1.2.3` from `dev`.
3. [ ] Update version information and release date in VERSION file and CITATION.cff.
4. [ ] Change *unreleased* heading in CHANGELOG.md.
5. [ ] Create two pull requests.
6. [ ] Automated tests are successful.
7. [ ] PR reviews.
8. [ ] Merge both PRs.
9. [ ] Close release milestone.
10. [ ] Draft release.
11. [ ] *Set as the latest release*.
12. [ ] Press *Publish release* button.
13. [ ] Create new *unreleased* section in CHANGELOG.md.
14. [ ] Add build files to the release page.
15. [ ] Inform @adelmemariani and @jh-rli.

[Detailled release workflow](https://github.com/OpenEnergyPlatform/ontology/wiki/How-to-release-a-new-ontology-version)
```

# Hotfix Release

Same workflow as above, but branch from **master** branch instead of **dev** branch.
