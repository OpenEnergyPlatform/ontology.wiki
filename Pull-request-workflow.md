## Overview

This page describes ...

- how to **create a PR** (developer-guide)
- how to **review a PR** (reviewer-guide)

| This workflow is ... |     |
| -------------------- | --- |
| ... successor of       |  **implementation-workflow**  🏷TODO/_ADD_LINK_ |
| ... predecessor of       |  **merging-workflow** 🏷TODO/_ADD_LINK_   |



## Important Remarks

⚠: In case you're not familiar with the pull request (PR) functionality on GitHub, read through the general [PR-Guide](https://help.github.com/en/articles/creating-a-pull-request). It's also a perfect refresher for your existing knowledge.

**The OEO-PR-workflow differs from the standard PR-workflow you might know from other projects!**

Be aware that these are the general rules, but exception might apply. 
In doubt, ask for help from the @oeo-release-team what to do. They're most familar with the process.

## Workflow

### Roles

A pull request requires action from multiple people:

- Developer: One person implementing changes from an issue
- Reviewer: One or more persons reviewing the changes

### Developer-Guide: Create a pull request for your changes

For quick reference, see [condensed checklist](https://github.com/OpenEnergyPlatform/ontology/wiki/Supplementary-Checklists/#pr-from-developer-perspective)

#### Create draft pull-request

**Start condition:** You've completed your content edits of the ontology.

1. 🐙 **Push your local git-branch** to the OEO-repository.
  
2. 🐙 Create a **draft pull request**
  
  - select **your branch** as `compare`
    
  - select `dev` as `base`
    
3. 🐙 Fill **pull-request template**
  
  - **Provide a meaningful title** (short and imperative)
    
  - **Summarize changes in a self explanatory way**  
    A summary of the discussions and conclusions from associated issues, makes reviewing easier. Ideally, the description provides all necessary information, so that reviewers do not need to read the hole discussion(s) of the associated issue(s).
    
4. 🐙 **Reference related issues**  
  Use `closes #IssueNumber` in the title or description to link and **automatically close related issues on merging**. This keeps the issue-section tidy.  
  **Quick-Tip:** You might also use other [special keywords](https://help.github.com/en/github/managing-your-work-on-github/closing-issues-using-keywords) which suit your style of writing.
  
5. 🐙 **Assign yourself** as assignee for the PR
  

#### Document your content changes

**Start condition:** You've created a draft pull request, so that you can obtain a PR-number.

In the following you'll need the PR-number which is shown next to your PR's title:

![image](https://user-images.githubusercontent.com/101630316/175609066-4a5cdbea-9fe4-472e-89ab-eec07ef19040.png)

1. 📝 **Update** `CHANGELOG.md` <br>
   Make sure to always reference your **PR-number** and pay attention to the conventions describe in the `CHANGELOG.md`.

2. 📙 **Include `term-tracker items` in ontology** <br>
    For details concerning the term-tracker, see [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - **for new classes**: add the `term tracker item`-annotation to class definition
    
    - **for updated classes**: append your new information as described in [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - **for individual axioms**: Normally attaching annotation directly to axioms is possible, BUT there's a bug currently.<br>Please update the `term tracker item` to the class definition in the mean time. 

3. 🔶 **Stage, commit and push the new changes** originating from including the `term tracker` information.

#### Publish your PR

**Start condition:** All changes originating from documentation are pushed to 🐙

1. 🐙 Make sure that **all CI-unit-tests passed** <br> The CI-tests ensure that there are no fundamental errors within the changes.<br>In case they fail and the error message is cryptic, don't hesitate to ask for help! <br><br>
⚠: Only proceed, if the CI-test have been successful and there are no inconsistencies! <br> In case of inconsistencies, try to find the core problem e.g. ****via Protégé's "Explain"-functionality****. (Otherwise, you might do some things twice)<br>**Make sure that a potential fix, neither is hiding symptoms only nor is breaking the functionality which shall be implemented.** <br>
New features sometimes trigger unrelated, hidden bugs which have been sleeping in the code-base for a long time!

2. 🐙 **[Ask](https://help.github.com/en/github/managing-your-work-on-github/assigning-issues-and-pull-requests-to-other-github-users) for review** of your PR by assigning reviewers<br>
Assign **1-2 participants of the issue-discussion** as reviewers.<br><br>
Reviews ensure that implementations reflect the aspects agreed on during discusssion. <br>
If the review requires **special expertise, contact a dedicated team-members**.<br>See the [team-tag section in `README.md`](https://github.com/OpenEnergyPlatform/ontology/blob/dev/README.md#teams) which contains more information about the expertise of different team members.

3. 🐙 **Press "Ready for review"-button** <br>
This will publish your PR 🎉<br>Make sure to read the rest of this workflow.<br>**After the review you take responsability for merging your proposed changes.**

### Reviewer-Guide: Check changes introduced by a pull-request

For quick reference, see [condensed checklist 🏷TODO/_ADD_LINK_]()

1. 🐙 **Check that all CI-tests passed** <br>

2. 📙 or 📝 **Verify the correctness of content** <br> 
Check for right classification and axioms (**including spelling and grammar in definitions!**) <br> Pay special attention to the key questions:

| domain expert | ontology expert                                                                                                            |
| ------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 🏷TODO/_ADD_CONTENT_ 
Sorted correctly concerning to BFO ❓           | Are class definitions also reflected in their axioms? <br> Do the implementations have hidden interactions in the ontology? |


3. 📙 or 📝 **Verify the complettness of content** <br>
Make sure that nothing is missing (e.g. update of class definition when moving below another parent class). <br>
There are [implementation specific checklists](https://github.com/OpenEnergyPlatform/ontology/wiki/supplementary-checklists#-for-changing-the-ontology) for guidance.

4. 📙 or 📝 **Verify the localisation of changes** <br>
Check that ...
    - changes are placed in the right `oeo`-module
    - 🚧 `import`-modules are not edited (⁉: This policy is currently not enforced, the process is WIP )

5. _opt_ 🔶 or 🐙 or 🤖 **_Check rearrangements_** <br>
Protégé sometimes rearranges things within a file. If that's the case check that nothing was lost unintentionally. <br>
(Compare diffs via git or ROBOT 🏷TODO/_ADD_MARKDOWN_LINK_ to workflow) 

6. 📙 or 📝 **Check for `term tracker item`** <br>
There shall be an annotation
    - for each changed class in the class description
    - for each axiom at its definitions

    ⚠: Make sure that the additions don't overwrite older information.

7. 🐙 **Check `CHANGELOG.md`**<br>
Make sure that changes are noted down 
    - in the **right section** ("added"|"changed"|"deleted")
    - include the **PR-number** <br>
    **AND**
    - have an **spelling identical to their `rdfs:label`** in the ontology

8. 🐙 **Approve, comment or request changes** <br>
Depending on the previous steps provide your feedback, propose changes and work together with the pull-request author on fixing potential problems.
<br><br>
On larger pull-requests a table might come in handy for providing feedback: <br>
(**Legend:** ✔=sucessfull/existent | ❓=status unclear | ❗=error | ❌=failure/non-existent)

| planned implementation | implementation successful? | term-tracker? | spell-check? | change-log? | comment                        |
| ---------------------- |:--------------------------:|:-------------:|:------------:|:-----------:| ------------------------------ |
| add `axiom` to `class` | ❗                          | ✔             | ✔            | ❌           | wrong use of `Object Property` |

9. **You finished the review, merge changes now** <br>
Congratulations the review is finished, proceed with the merging-workflow now. 🏷TODO/_ADD_MARKDOWN_LINK_ to workflow


---

This page is based on issue [#1104](https://github.com/OpenEnergyPlatform/ontology/issues/1104)
