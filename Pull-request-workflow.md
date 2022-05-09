## Overview

This page describes ...

- how to **create a PR** (developer-guide)
- how to **review a PR** (reviewer-guide)

| This workflow is ... |     |
| -------------------- | --- |
| ... successor of       |  **implementation-workflow**  🏷TODO/_ADD_LINK_ |
| ... predecessor of       |  **merging-workflow** 🏷TODO/_ADD_LINK_   |


## Workflow

### Roles
A pull request requires action from multiple people:
* Developer: One person implementing changes from an issue
* Reviewer: One or more persons reviewing the changes

### Developer-Guide: Create a pull request for your changes

For quick reference, see [condensed checklist ⚗](https://github.com/OpenEnergyPlatform/ontology/wiki/Supplementary-Checklists/#pr-from-developer-perspective)

⚠: In case you're not familiar with the pull request (PR) functionality on GitHub, read through the [PR-Guide](https://help.github.com/en/articles/creating-a-pull-request) <br>
It's also a perfect refresher for your existing knowledge ;) 

**The OEO-PR-workflow differs from the standard PR-workflow you might know from other projects!** <br>
In the middle of the process an additional commit has to be done in order to add the `term-tracker`. <br>

1. 🐙 Create a **draft pull request**
  
    - select **your branch** as `compare`
    
    - select `dev` as `base`
    
2. 🐙 Provide a **meaningful title** (short and imperative)
  
3. 🐙 **Summarize changes shortly** <br>
   A summary of the discussions and conclusions from associated issues, makes reviewing easier.

4. 🐙 **Reference related issues** <br>
   Use `closes #IssueNumber` in the title or description to link and **automatically close related issues on merging**. This keeps the issue-section tidy. <br>
  **Quick-Tip 🔎:** You might also use other [special keywords](https://help.github.com/en/github/managing-your-work-on-github/closing-issues-using-keywords) which suit your style of writing.

5. 🐙 Add appropriate labels (See [wiki](https://github.com/OpenEnergyPlatform/ontology/wiki/Usage-of-github-labels) for more information.) <br>
   🏷TODO/_ADD_CONTENT_ : Which labels are added automatically? <br>
🏷TODO/_ADD_CONTENT_ : Save as a draft <br>
🏷TODO/_ADD_CONTENT_ : You obtained your pr number, add term-tracker
  
6. 📝 **Update** `CHANGELOG.md` <br>
   Make sure to always reference your PR-number and pay attention to the conventions describe in the `CHANGELOG.md`.

7. 📙 **Include `term-tracker items`** <br>
    For details concerning the term-tracker, see [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

    - for new classes: add the `term tracker item`
    
    - for updated classes: append your new information as described in [term tracker items](https://github.com/OpenEnergyPlatform/ontology/wiki/term-tracker-item)

8. 🔶 **Stage, commit and push the new changes** originating from including the `term tracker` information.

9. 🐙 **[Ask](https://help.github.com/en/github/managing-your-work-on-github/assigning-issues-and-pull-requests-to-other-github-users) for review** of your PR <br>
Reviews ensure that implementations reflect the aspects agreed on during discusssion. <br>
Depending of the kind of change different reviewers have to be adressed.

| For changes in ...                                                    | ... there shall be a review by ...               |
| --------------------------------------------------------------------- | ------------------------------------------------ |
| ontology **content** <br>( `[A__]` / `[__C]`)                         | a **domain expert**                              |
| ontology **structure**<br/>(`[_B_]` )                                 | an **ontology expert**                           |
| both, ontology **content** and **structure** <br/>(`[AB_]` / `[_BC]`) | **both, a domain expert and an ontology expert** |

For **contacting a dedicated team-members**, see the [team-tag section in `README.md`](https://github.com/OpenEnergyPlatform/ontology/blob/dev/README.md#teams) which contains more information about the expertise of different team members.

10. 🐙 **Press "Ready for review"-button 🎉** <br>
Once the you are happy with all your changes in your branch, press the "Ready for review" button and assign one or more reviewers.

### Reviewer-Guide: Check changes introduced by a pull-request

For quick reference, see [condensed checklist ⚗ 🏷TODO/_ADD_LINK_]()

1. 🐙 **Check that all CI-tests passed** <br>
⚠: Only proceed, if the CI-test have been successful and there are no inconsistencies! <br> In case of inconsistencies, try to find the core problem e.g. ****via Protégé's "Explain"-functionality****. (Otherwise, you might do some things twice)
<br><br>
**Make sure that a potential fix, neither is hiding symptoms only nor is breaking the functionality which shall be implemented.** <br>
New features sometimes trigger unrelated, hidden bugs which have been sleeping in the code-base for a long time! 🐛💤

2. 📙 or 📝 **Verify the correctness of content** <br> 
Check for right classification and axioms (**including spelling and grammar in definitions!**) <br> Pay special attention to the key questions:

| domain expert | ontology expert                                                                                                            |
| ------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 🏷TODO/_ADD_CONTENT_ 
Sorted correctly concerning to BFO ❓           | Are class definitions also reflected in their axioms? <br> Do the implementations have hidden interactions in the ontology? |


3. 📙 or 📝 **Verify the complettness of content** <br>
Make sure that nothing is missing (e.g. update of class definition when moving below another parent class). <br>
There are [implementation specific checklists 📋](https://github.com/OpenEnergyPlatform/ontology/wiki/supplementary-checklists#-for-changing-the-ontology) for guidance.

4. 📙 or 📝 **Verify the localisation of changes** <br>
Check that ...
    - changes are placed in the right `oeo`-module
    - 🚧 `import`-modules are not edited (⁉: This policy is currently not enforced, the process is WIP )

5. _opt_ 🔶 or 🐙 or 🤖 **_Check rearrangements_** <br>
Protégé sometimes rearranges things within a file. If that's the case check that nothing was lost unintentionally. <br>
(Compare diffs via git or ROBOT 🤖 🏷TODO/_ADD_MARKDOWN_LINK_ to workflow) 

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

9. 🎉 **You finished the review, merge changes now** <br>
Congratulations the review is finished, proceed with the merging-workflow now. 🏷TODO/_ADD_MARKDOWN_LINK_ to workflow


---

This page is based on issue [#1104](https://github.com/OpenEnergyPlatform/ontology/issues/1104)
